# Minimal change

Use this when the solution is open and you are about to add surface: a feature, abstraction, dependency, configuration or layer. It is a decision aid, not a veto: when the user asks for a spike, exploration, rewrite or a deliberately larger change, name the tradeoff and proceed.

Start at the first rung that could hold:

1. Does this need to exist?
2. Can you reuse existing code, the standard library, a platform feature or an installed dependency?
3. Can you delete the stale path instead?
4. Can you simplify to one line, value, interface or branch?
5. Only then add the smallest correct change.

In planning and requirements the first rungs decide whether the work should exist; in design they constrain the option set; in implementation and repair they constrain the diff.

The smallest correct change still includes trust-boundary validation, error paths, accessibility, compatibility and the evidence for the claim. Record the rung only when the choice is consequential. Be lazy about the solution, never about the reading.

Adapted from Ponytail's ladder ([repository](https://github.com/dietrichgebert/ponytail), commit `ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10`).
