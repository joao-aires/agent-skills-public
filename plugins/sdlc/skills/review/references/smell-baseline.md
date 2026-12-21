# Smell baseline for the standards axis

Use this list on the standards axis of a review when the repository documents little or nothing about code design. It applies to the diff, not to the whole codebase. Two rules bind it:

- **The repository overrides.** A documented project standard always wins. Where the project endorses something the baseline would flag, drop the smell.
- **Always a judgement call.** Report a smell as "possible", with the hunk quoted, never as a hard violation. Skip anything tooling already enforces.

| Smell | What it looks like in a diff | Usual fix |
| --- | --- | --- |
| Mysterious name | A function, variable or type whose name does not say what it does or holds | Rename it; if no honest name comes, the design is unclear |
| Duplicated code | The same logic shape in more than one hunk or file of the change | Extract the shared shape and call it from both places |
| Feature envy | A method that uses another object's data more than its own | Move the method to the data it uses |
| Data clumps | The same few fields or parameters travelling together | Bundle them into one type and pass that |
| Primitive obsession | A string or number standing in for a domain concept | Give the concept its own small type |
| Repeated switches | The same branch on the same type in several places | One shared map or polymorphism |
| Shotgun surgery | One logical change forces scattered edits across many files | Gather what changes together into one module |
| Divergent change | One file edited for several unrelated reasons | Split it so each module changes for one reason |
| Speculative generality | Abstractions, parameters or hooks the spec does not need | Delete them; inline until a real need appears |
| Message chains | Long `a.b().c().d()` navigation the caller should not depend on | Hide the walk behind one method on the first object |
| Middle man | A class or function that mostly delegates onward | Remove it and call the real target |
| Refused bequest | A subclass or implementer that ignores most of what it inherits | Replace inheritance with composition |

Speculative generality also connects to [minimal change](../../system/references/proportion.md#add-the-least-solution): code the requirements do not need is a finding even when it is well written.

## Attribution

The two-axis review and this baseline are adapted from the code review skill in Matt Pocock's [skills repository](https://github.com/mattpocock/skills/tree/4588b32ecab9ecc9fc8cc6b6c5e7d675b6004b0d/skills/engineering/code-review) at commit `4588b32ecab9ecc9fc8cc6b6c5e7d675b6004b0d` (MIT License, copyright 2026 Matt Pocock). The smells come from Martin Fowler, *Refactoring*, chapter 3. This text is rewritten for this collection.
