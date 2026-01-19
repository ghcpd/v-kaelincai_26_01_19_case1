# Issue #339 Fix: Debugger-Safe fake-useragent

This project is a minimal, debugger-friendly fork of `fake-useragent` that fixes issue #339, where debuggers probing attributes like `iter` would trigger noisy error logs (`Error occurred during getting browser: iter, but was suppressed with fallback.`).

## Quick Start

```bash
pip install -e .[test]
python demo_normal.py
pytest
```

## Debugger Verification

1. Open `demo_debugger_test.py` in VS Code.
2. Set breakpoints on the property access lines.
3. F5 to start debugging and F10 to step through.
4. No "Error occurred during getting browser" messages should appear.

## Key Change

Dynamic attribute resolution now ignores debugger/introspection attributes (e.g., `__iter__`, `iter`, `__len__`) and raises `AttributeError` quietly, preventing spurious error logs while stepping through code.

## Files

- `src/fake_useragent/fake.py` – core `UserAgent` implementation with debugger-safe `__getattr__`.
- `tests/` – pytest suite covering the regression and baseline behavior.
- `demo_normal.py` – normal execution demo.
- `demo_debugger_test.py` – debugger stepping demo.
