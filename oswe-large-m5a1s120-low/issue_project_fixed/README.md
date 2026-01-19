# fake-useragent – Fix for Issue #339

This is a **fixed** version of `fake-useragent` addressing intermittent error logs when debugging:

> `Error occurred during getting browser: iter, but was suppressed with fallback.`

The bug appeared **only under debuggers** (e.g., VS Code) when stepping through code. Debuggers probe special attributes like `iter` / `__iter__`, which were mistakenly treated as browser names, triggering noisy error logs.

## ✅ What’s fixed
- Safe `__getattr__` that **ignores debugger/introspection attributes** (`__iter__`, `iter`, `__len__`, etc.).
- Logs are emitted **only** for unknown but *plausible* browser names, preserving legacy fallback behavior.
- Added `__dir__` for clean introspection (shows known browsers + public API).

## 🚀 Quick Start
```bash
# From repository root
cd issue_project_fixed
python -m pip install -e .[dev]

# Prefer invoking with src on PYTHONPATH to avoid global fake-useragent shadowing
PYTHONPATH=src python demo_normal.py   # normal run (no errors)
python -m pytest -q                    # run tests (pytest.ini already sets pythonpath=src)
```

> 💡 If you already have `fake-useragent` globally installed, ensure `src/` is first on `PYTHONPATH` or uninstall the global package to avoid importing the wrong module.

## 🐞 Debugger verification
1. Open `demo_debugger_test.py` in VS Code.
2. Set breakpoints on each `print` line.
3. Start debugging (F5) and step over (F10).
4. **Expected:** No `Error occurred during getting browser` messages appear.

## 📁 Structure
```
issue_project_fixed/
├── src/fake_useragent/
│   ├── fake.py          # Fixed __getattr__ logic
│   ├── utils.py         # Data loading & helpers
│   ├── errors.py        # Exceptions
│   ├── log.py           # Logger setup
│   ├── settings.py      # Constants & probe list
│   └── data/browsers.jsonl
├── tests/
│   ├── test_issue_339.py       # Regression tests for debugger probes
│   ├── test_debugger_safe.py   # Protocol/magic attribute safety
│   └── test_basic_functionality.py
├── demo_normal.py
├── demo_debugger_test.py
├── README.md
└── SOLUTION.md
```

## 🔧 Usage
```python
from fake_useragent import UserAgent
ua = UserAgent()
print(ua.random)
print(ua.chrome)
print(ua.getBrowser("firefox"))
```

## 🧪 Testing
- `pytest tests/`
- Tests cover basic functionality, debugger probe attributes, unknown browsers, and fallback behavior.

## 📚 More
See `SOLUTION.md` for deep-dive analysis, root cause, and design decisions.
