from pathlib import Path

# Path to bundled browsers data
DATA_DIR = Path(__file__).parent / "data"
BROWSERS_JSONL = DATA_DIR / "browsers.jsonl"

# Known magic/protocol attribute names that debuggers often probe
DEBUGGER_PROBE_ATTRS = {
    "__iter__",
    "__len__",
    "__str__",
    "__repr__",
    "__dir__",
    "__class__",
    "__dict__",
    "__getattribute__",
    "__getattr__",
    "__getstate__",
    "__setstate__",
    "__slots__",
    "__weakref__",
    "__format__",
    "__reduce__",
    "__reduce_ex__",
    "__sizeof__",
    "__subclasshook__",
    "__init_subclass__",
    "__annotations__",
    "__module__",
    "__mro__",
    # Non-dunder attributes debuggers/introspection tools commonly query
    "iter",
    "next",
    "keys",
    "items",
    "values",
    "__ipython_canary_method_should_not_exist__",
}
