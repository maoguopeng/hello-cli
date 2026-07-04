import argparse


def greet(name="World"):
    return f"Hello, {name}!"


def main():
    parser = argparse.ArgumentParser(description="Greet someone by name.")
    parser.add_argument("name", nargs="?", default="World", help="Name to greet")
    args = parser.parse_args()
    print(greet(args.name))


if __name__ == "__main__":
    main()
