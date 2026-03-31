# Design Decisions

This project is small on purpose. The design goal is not “clone everything”, but “preserve the interesting architecture and remove the noise”.

## 1. Keep the Runtime Small

Decision:

- Preserve the runtime spine.
- Remove most product surface area.

Why:

- Claude Code is interesting because of its runtime shape: registries, session control, query loop, and tool execution.
- Reproducing the entire product would bury those ideas under unrelated code.

Tradeoff:

- You get a clearer learning artifact.
- You do not get feature parity.

## 2. Favor Honest Scope Over Impressive Scope

Decision:

- Present the repo like a polished CLI project.
- Explicitly state that it is a learning-oriented reimplementation.

Why:

- A strong README should improve clarity, not exaggerate capability.
- “100k+ stars style” should mean confidence and usability, not inflated claims.

Tradeoff:

- The repo looks more mature.
- It still refuses to pretend to be a drop-in Claude Code replacement.

## 3. Keep the Core Package Flat

Decision:

- Retain a compact package layout inside `claude_code_python/`.

Why:

- The current package is already small enough to read in one sitting.
- Splitting into many nested packages would create ceremony without improving understanding.

Tradeoff:

- Fewer folders.
- Slightly less “enterprise-looking”, but much more readable.

## 4. Provide Three Real Entry Paths

Decision:

- Support `./claude`
- Support `python -m claude_code_python`
- Support `claude-code-python` after editable install

Why:

- Public-facing CLI repos should be easy to run from day one.
- Learners should not have to remember internal module names.

Tradeoff:

- A tiny bit more packaging/launcher code.
- Much better first-run ergonomics.

## 5. Support Offline Editable Install

Decision:

- Use a lightweight in-repo build backend.

Why:

- Reliable editable install should be tested end to end, not assumed.
- Keeping the backend in-repo makes the packaging path readable and dependency-light.
- The packaging story is part of the learning value of the repo.

Tradeoff:

- The custom backend is intentionally minimal.
- It is enough for this repo, but not a general-purpose packaging framework.

## 6. Keep Reference Notes In `docs/`

Decision:

- Keep the mapping notes and file-name references under `docs/`.

Why:

- The repo should read like a product repo, not a scratchpad.
- Reference material belongs in documentation.
- Public release notes should describe the original architecture without republishing source snapshots.

Tradeoff:

- Slightly less raw side-by-side material in the repo itself.
- Much clearer top-level repository structure.
