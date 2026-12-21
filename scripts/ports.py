#!/usr/bin/env python3
"""Validate the factory port schemas and render their field tables.

The JSON Schemas in the system skill's ports folder are the source of truth
for the work order, return record, evidence block, decision request, outcome
vocabularies and risk tiers. Each schema carries its examples inline, in a JSON
Schema `examples` array. This script checks each schema and its examples,
and writes the readable field tables into the ports README between generated
markers. Prose elsewhere links to those tables instead of repeating fields.
"""
import argparse
import json
import re
import sys
from pathlib import Path

from jsonschema import Draft202012Validator
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parents[1]
PORTS = ROOT / 'plugins/sdlc/skills/system/references/ports'
README = PORTS / 'README.md'
# The order a reader meets the ports: the order goes out, the record comes back.
ORDER = ('work-order', 'return-record', 'evidence-block', 'decision-request', 'outcomes', 'risk-tier')
BEGIN, END = '<!-- BEGIN GENERATED: ports -->', '<!-- END GENERATED: ports -->'
EXTRA_COLUMNS = (('x-review', 'Review'), ('x-evidence', 'Evidence'), ('x-merge', 'Merge'))


def load():
    """Return {stem: schema} for every port schema, in reading order."""
    found = {p.name[:-len('.schema.json')]: json.loads(p.read_text()) for p in PORTS.glob('*.schema.json')}
    ordered = {name: found[name] for name in ORDER if name in found}
    ordered.update({name: found[name] for name in sorted(found) if name not in ordered})
    return ordered


def registry(schemas):
    return Registry().with_resources(
        (f'{name}.schema.json', Resource.from_contents(schema)) for name, schema in schemas.items())


def examples(name, schemas=None):
    """Return the examples a port schema carries inline."""
    return list((schemas or load())[name].get('examples', ()))


def validator(name, schemas):
    return Draft202012Validator(schemas[name], registry=registry(schemas))


def slug(text):
    return re.sub(r'[^a-z0-9 -]', '', text.lower()).replace(' ', '-')


def cell(text):
    return ' '.join(str(text).split()).replace('|', '\\|')


class Renderer:
    def __init__(self, schemas):
        self.schemas = schemas
        self.errors = []

    def resolve(self, ref, current):
        """Return (schema, owning file stem, json pointer) for a $ref."""
        target, _, pointer = ref.partition('#')
        stem = target[:-len('.schema.json')] if target else current
        node = self.schemas[stem]
        for part in [p for p in pointer.split('/') if p]:
            node = node[part]
        return node, stem, pointer

    def title(self, ref, current):
        node, stem, pointer = self.resolve(ref, current)
        return node.get('title') or self.schemas[stem]['title']

    def link(self, ref, current):
        name = self.title(ref, current)
        return f'[{name}](#{slug(name)})'

    def value(self, prop, current):
        if prop.get('$ref'):
            return self.link(prop['$ref'], current)
        if 'const' in prop:
            return f'`{prop["const"]}`'
        if prop.get('oneOf') and all('const' in o for o in prop['oneOf']):
            return ' · '.join(f'`{o["const"]}`' for o in prop['oneOf'])
        kind = prop.get('type')
        if kind == 'array':
            text = 'list of ' + self.value(prop.get('items', {}), current)
            return text + (f' ({prop["minItems"]}+)' if prop.get('minItems') else '')
        return {'string': 'text', 'integer': 'integer', 'boolean': 'yes or no', 'object': 'object'}.get(kind, 'any')

    def meaning(self, prop, current, path):
        text = prop.get('description')
        if not text and prop.get('$ref'):
            node, _, _ = self.resolve(prop['$ref'], current)
            text = node.get('description') or node.get('title')
        if not text and prop.get('type') == 'array' and prop.get('items', {}).get('$ref'):
            node, _, _ = self.resolve(prop['items']['$ref'], current)
            text = node.get('description') or node.get('title')
        if not text:
            self.errors.append(f'{current}: {path} has no description')
        return text or ''

    def properties(self, schema, current):
        """Own properties plus those of any allOf $ref, with required names."""
        props = {key: (value, current) for key, value in schema.get('properties', {}).items()}
        required = set(schema.get('required', ()))
        for part in schema.get('allOf', ()):
            if '$ref' in part:
                node, owner, _ = self.resolve(part['$ref'], current)
                for key, value in node.get('properties', {}).items():
                    props.setdefault(key, (value, owner))
                required |= set(node.get('required', ()))
        return props, required

    def rows(self, schema, current, prefix=''):
        props, required = self.properties(schema, current)
        for key, (prop, owner) in props.items():
            path = f'{prefix}{key}'
            yield (f'`{path}`', 'yes' if key in required else '',
                   self.value(prop, owner), cell(self.meaning(prop, owner, path)))
            nested = prop.get('items', {}) if prop.get('type') == 'array' else prop
            if nested.get('type') == 'object' and nested.get('properties') and '$ref' not in nested:
                yield from self.rows(nested, owner, f'{path}[].' if nested is not prop else f'{path}.')

    def table(self, schema, current):
        lines = ['| Field | Required | Value | Meaning |', '| --- | --- | --- | --- |']
        lines += ['| ' + ' | '.join(row) + ' |' for row in self.rows(schema, current)]
        return lines

    def values(self, schema):
        columns = [(key, label) for key, label in EXTRA_COLUMNS if any(key in o for o in schema['oneOf'])]
        lines = ['| Value | ' + ' | '.join(['Meaning'] + [label for _, label in columns]) + ' |',
                 '| --- | ' + ' | '.join(['---'] * (1 + len(columns))) + ' |']
        for option in schema['oneOf']:
            meaning = ': '.join(p for p in (option.get('title'), option.get('description')) if p)
            lines.append('| ' + ' | '.join([f'`{option["const"]}`', cell(meaning)]
                                            + [cell(option.get(key, '')) for key, _ in columns]) + ' |')
        return lines

    def section(self, name, schema, level='####'):
        lines = []
        if schema.get('description') and level != '###':
            lines += [cell(schema['description']), '']
        if schema.get('type') == 'object':
            lines += self.table(schema, name)
        elif schema.get('oneOf') and all('const' in o for o in schema['oneOf']):
            lines += self.values(schema)
        elif schema.get('oneOf'):
            lines.append('One of: ' + ' or '.join(self.link(o['$ref'], name) for o in schema['oneOf']) + '.')
        return lines

    def port(self, name):
        schema = self.schemas[name]
        count = len(schema.get('examples', ()))
        lines = [f'### {schema["title"]}', '', cell(schema['description']), '',
                 f'Schema: [`{name}.schema.json`]({name}.schema.json), with '
                 + {1: 'one example', 2: 'two examples', 3: 'three examples'}.get(count, f'{count} examples') + ' in its `examples` array.', '']
        lines += self.section(name, schema, '###')
        for definition in schema.get('$defs', {}).values():
            lines += ['', f'#### {definition["title"]}', ''] + self.section(name, definition)
        return '\n'.join(lines)

    def render(self):
        return '\n\n'.join(self.port(name) for name in self.schemas)


def validate(schemas=None):
    schemas = schemas or load()
    errors = []
    for name in ORDER:
        if name not in schemas:
            errors.append(f'missing port schema {name}.schema.json')
    for name, schema in schemas.items():
        try:
            Draft202012Validator.check_schema(schema)
        except Exception as error:  # noqa: BLE001 - report every schema error
            errors.append(f'{name}: invalid schema: {error.message if hasattr(error, "message") else error}')
            continue
        if schema.get('$id') != f'{name}.schema.json':
            errors.append(f'{name}: $id must be {name}.schema.json')
        for key in ('title', 'description'):
            if not schema.get(key):
                errors.append(f'{name}: missing {key}')
        for definition, value in schema.get('$defs', {}).items():
            if not value.get('title'):
                errors.append(f'{name}: $defs/{definition} needs a title for its heading')
        if not examples(name, schemas):
            errors.append(f'{name}: no example in its examples array')
        for number, example in enumerate(examples(name, schemas)):
            for error in validator(name, schemas).iter_errors(example):
                errors.append(f'{name}.schema.json examples[{number}]: '
                              f'{"/".join(map(str, error.path)) or "(root)"}: {error.message}')
    renderer = Renderer(schemas)
    renderer.render()
    errors += renderer.errors
    return errors


def generate():
    text = README.read_text()
    if text.count(BEGIN) != 1 or text.count(END) != 1:
        raise SystemExit(f'{README}: needs one pair of generated block markers')
    head, rest = text.split(BEGIN, 1)
    _, tail = rest.split(END, 1)
    body = Renderer(load()).render()
    return (f'{head}{BEGIN}\n<!-- Generated by python scripts/ports.py --write; do not edit by hand. -->\n\n'
            f'{body}\n\n{END}{tail}')


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--write', action='store_true', help='rewrite the generated field tables')
    parser.add_argument('--check', action='store_true', help='fail if the generated field tables are stale')
    args = parser.parse_args()
    errors = validate()
    if errors:
        raise SystemExit('\n'.join(errors))
    if args.write:
        README.write_text(generate())
        print(f'Wrote {README.relative_to(ROOT)}')
    if args.check and README.read_text() != generate():
        raise SystemExit(f'{README.relative_to(ROOT)} is stale; run python scripts/ports.py --write')
    count = sum(len(examples(name)) for name in load())
    print(f'Port schemas valid: {len(load())} schemas, {count} examples')


if __name__ == '__main__':
    sys.exit(main())
