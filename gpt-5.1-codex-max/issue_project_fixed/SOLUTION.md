# Solution for Issue #339: Debugger-Triggered "iter" Errors

## Problem Analysis

- **Symptom**: Stepping through `fake-useragent` in a debugger printed `Error occurred during getting browser: iter, but was suppressed with fallback.` after each user-agent property access.
- **Trigger**: Debuggers probe common introspection attributes (`__iter__`, `iter`, `__len__`, `__repr__`, `__dir__`, etc.). The legacy `__getattr__` treated any unknown attribute as a browser name, logged an error, and fell back to a random user agent.
- **Why only in debuggers**: Normal execution never touches these probe attributes, but debuggers inspect them to power watches and stepping. That inspection invoked `__getattr__`, which logged the warning even though no real browser lookup was intended.

## Root Cause

`__getattr__` lacked a guard for introspection/debugger attributes. Names like `iter` or `__iter__` were interpreted as browser names, leading to an error log followed by a fallback user agent.

## Fix Strategy

- Identify attributes commonly touched by debuggers and introspection tools.
- Short-circuit `__getattr__` for these names by raising `AttributeError` quietly (the correct contract for "not a real attribute"), so no log is emitted.
- Keep existing behavior for truly unknown browser names: log once and fall back to a random user agent for backward compatibility.

## Key Code Changes

- **Debugger guard**: Added `DEBUGGER_ATTRS` in `src/fake_useragent/settings.py` and helper `is_debugger_attr` in `src/fake_useragent/utils.py`.
- **Safer dynamic lookup**: Updated `UserAgent.__getattr__` in `src/fake_useragent/fake.py` to bypass logging for debugger attributes while preserving logging for genuine unknown browser names.
- **Stable introspection**: Implemented `__iter__`, `__len__`, `__repr__`, `__str__`, and `__dir__` to avoid falling back into `__getattr__` during debugging.

## Testing

- `tests/test_issue_339.py`: Ensures debugger/introspection attributes (`iter`, `__iter__`, `__len__`, etc.) produce no error logs, while real unknown browser names still log once and fall back.
- `tests/test_debugger_safe.py`: Verifies `dir`, `str`/`repr`, iteration, and length work without logging.
- `tests/test_basic_functionality.py`: Confirms core functionality (known browsers, `random`, `getBrowser`, `__len__`, `__dir__`).

Run all tests with `pytest`.

## Behavior After Fix

- Normal execution unchanged: browser properties and `random` still return valid user agents.
- Debugger stepping no longer emits noisy error logs for introspection attributes.
- Unknown browser names continue to log a single suppressed error and fall back, matching legacy expectations.

## Compatibility & Considerations

- Backward compatible public API (`UserAgent`, `getBrowser`, dynamic browser attributes) is preserved.
- Logging remains opt-in via standard `logging` configuration; default level is `WARNING` to stay quiet.
- Data is shipped locally (`data/browsers.jsonl`) for deterministic tests.
