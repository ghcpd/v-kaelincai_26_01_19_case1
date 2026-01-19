from fake_useragent import UserAgent


def main() -> None:
    ua = UserAgent()
    print("random:", ua.random)
    print("chrome:", ua.chrome)
    print("firefox:", ua.firefox)
    print("safari:", ua.safari)


if __name__ == "__main__":
    main()
