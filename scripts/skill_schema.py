"""Single vocabulary for skill metadata and artifact routing."""

KINDS = {'system', 'activity', 'method', 'workflow', 'reference'}
PACKS = {'sdlc', 'technical', 'craft', 'product'}
# Phases are tuples in reading order; every script and diagram reads them from here.
# Delivery phases (ISO/IEC/IEEE 12207 processes; maintenance types follow ISO/IEC 14764).
SDLC_PHASES = ('planning', 'requirements', 'design', 'implementation',
               'testing', 'deployment', 'maintenance')
# The strategy cycle: understand -> choose -> commit -> review, and review reopens earlier phases.
STRATEGY_PHASES = ('understand', 'choose', 'commit', 'review')
STRATEGY_PLUGIN = 'strategy'
PHASES = {*SDLC_PHASES, *STRATEGY_PHASES, 'cross-phase'}
DOMAINS = {
    'development', 'delivery', 'operations', 'security', 'governance',
    'product', 'saas', 'frontend', 'backend', 'database', 'ai', 'tooling',
    'platform', 'documentation', 'visualization', 'browser-extension',
    'native', 'go', 'typescript', 'design',
}
SCOPES = {'generic', 'stack-specific'}
INVOCATIONS = {'user', 'agent', 'both'}
ROLES = {'task', 'support'}
ORIGINS = {'local', 'upstream'}
SOFTWARE_TYPES = {'frontend', 'backend', 'ai', 'library-cli'}


def phase_error(phase, plugin):
    """Explain why `phase` does not fit a skill in `plugin`, or return None when it does.

    Strategy cycle phases belong only to the strategy plugin, and that plugin uses only
    strategy phases or `cross-phase`.
    """
    if phase not in PHASES:
        return f'unknown phase {phase!r}'
    if phase in STRATEGY_PHASES and plugin != STRATEGY_PLUGIN:
        return f'strategy phase {phase!r} is only for the {STRATEGY_PLUGIN} plugin'
    if phase in SDLC_PHASES and plugin == STRATEGY_PLUGIN:
        return f'SDLC phase {phase!r} is not for the {STRATEGY_PLUGIN} plugin; use a strategy phase or cross-phase'
    return None
