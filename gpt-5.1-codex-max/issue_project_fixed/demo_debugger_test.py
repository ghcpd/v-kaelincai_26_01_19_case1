"""Debugger-friendly demo for issue #339.

Set a breakpoint on each property access and single-step with your debugger.
You should not see noisy logs about "iter" or other special attributes.
"""
from fake_useragent import UserAgent


def run_demo() -> None:
    ua = UserAgent()
    print("random:", ua.random)
    print("chrome:", ua.chrome)
    print("firefox:", ua.firefox)
    print("safari:", ua.safari)
    print("edge:", ua.edge)

    # Introspection-style accesses that used to log errors when stepped through
    # in a debugger; they should now raise AttributeError quietly or behave
    # normally without logging.
    try:
        getattr(ua, "iter")
    except AttributeError:
        pass
    dir(ua)
    str(ua)


if __name__ == "__main__":
    run_demo()
