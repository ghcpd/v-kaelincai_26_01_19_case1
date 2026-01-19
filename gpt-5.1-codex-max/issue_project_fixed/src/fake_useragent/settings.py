import pathlib

PACKAGE_ROOT = pathlib.Path(__file__).resolve().parent
DATA_PATH = PACKAGE_ROOT / "data" / "browsers.jsonl"

# Attributes frequently touched by debuggers or introspection tools that should
# never be treated as browser names.
DEBUGGER_ATTRS = {
    "__iter__",
    "__len__",
    "__str__",
    "__repr__",
    "__dir__",
    "__class__",
    "__dict__",
    "__members__",
    "__methods__",
    "__slots__",
    "__weakref__",
    "__getattribute__",
    "__getattr__",
    "__getitem__",
    "__setitem__",
    "__contains__",
    "__call__",
    "__next__",
    "__bool__",
    # Debug adapters sometimes probe the non-dunder variants too.
    "iter",
    "len",
    "repr",
    "str",
    "dir",
    "next",
}
