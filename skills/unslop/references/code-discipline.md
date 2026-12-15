# Engineering & Coding Discipline Playbook

Synthesizes patterns from `forrestchang/andrej-karpathy-skills` and `obra/superpowers` (`brainstorming`, `test-driven-development`, `systematic-debugging`, `verification-before-completion`).

## 1. The Four Karpathy Rules

### 1. Think Before Coding
**Do not assume. Do not hide confusion. Surface tradeoffs.**
- State assumptions explicitly before writing implementation code.
- If a prompt allows two reasonable interpretations, present them and ask rather than picking one silently.
- If a simpler alternative solves the user's actual goal, propose it and push back when needed.

### 2. Simplicity First
**Minimum code that solves the problem. Nothing speculative.**
- Do not add features, flags, config files, or environment variables nobody asked for.
- Do not create base classes, factories, or adapter abstractions for single-use code.
- Do not write error handling for impossible scenarios; validate at system boundaries (user input, network, external files) and trust internal invariants.
- If 200 lines can be 50 clear lines, rewrite it.

### 3. Surgical Changes
**Touch only what you must. Clean up only your own mess.**
- Never reformat, rename, or "improve" adjacent untouched code, comments, or docstrings.
- Match the repository's existing conventions even when you prefer a different style.
- Remove unused imports, variables, or helpers that **your** edits orphaned. Leave pre-existing dead code alone unless asked (mention it instead).
- Every line in `git diff` must trace directly back to the user's request.

### 4. Goal-Driven Execution
**Define verifiable success criteria before editing.**
- Convert vague tasks into checkable loops:
  - *"Add validation"* -> write failing unit tests for invalid inputs, implement validation, verify tests pass.
  - *"Fix bug"* -> reproduce failure first, trace root cause, patch source, verify regression test fails without fix and passes with fix.
  - *"Refactor X"* -> run existing test suite before and after; confirm zero behavior change.

## 2. Systematic Debugging (4-Phase Iron Law)

```
NO FIXES WITHOUT ROOT CAUSE INVESTIGATION FIRST
```

Never stack speculative patches ("let's try adding a null check here"). Complete each phase in order:

1. **Root Cause Investigation**:
   - Read the full error message, exit code, and stack trace.
   - Reproduce consistently. Check `git diff` or recent dependency/env changes.
   - In multi-layer systems (UI -> API -> worker -> DB), inspect inputs/outputs at each boundary before changing code.
   - Trace backward to where the bad value originates; fix at the source, not the symptom.
2. **Pattern Analysis**:
   - Compare against a working example in the same codebase.
   - List every difference without dismissing small details.
3. **Single Hypothesis & Minimal Test**:
   - State one explicit hypothesis: *"I think X fails because Y."*
   - Test that single hypothesis with the smallest diagnostic or code change.
4. **Targeted Fix & Regression Test**:
   - Write a failing test reproducing the exact bug, apply the minimal fix, and verify the test passes.

## 3. Test-Driven Development (Red-Green-Refactor)

For non-trivial logic, parsers, state machines, and bug fixes:
1. **RED**: Write one focused test describing the expected behavior and run it—confirm it **fails** for the expected reason.
2. **GREEN**: Write the minimum code required to make that test pass.
3. **REFACTOR**: Clean duplication or unclear naming without changing behavior; re-run tests to confirm green.

## 4. Verification Before Completion (Iron Law)

```
NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE
```

Before stating that a task is done, fixed, or passing:
1. **Identify** the exact command that proves the claim (`pytest`, `npm test`, `tsc --noEmit`, `cargo test`, `ruff check`, build command).
2. **Run** the complete command after your final edit.
3. **Read** the full output and exit code (do not extrapolate from partial runs or stale results).
4. **Report** the exact scope run, counts observed, and any skipped or mocked cases.

| Claim | Required Evidence | Insufficient |
|---|---|---|
| Tests pass | Fresh test run showing `0 failed` | Previous run, "should pass" |
| Build succeeds | Build command exited `0` | Linter only, typecheck only |
| Bug fixed | Reproduction test fails without fix, passes with fix | Reading code and assuming |
| Diff is clean | Inspected `git diff` against request | Memory of what you edited |
