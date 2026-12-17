from profitradar.cli import run
from profitradar.storage import load_shop


def main():
    try:
        shop = load_shop()
    except ValueError as error:
        print(error)
        return
    run(shop)


if __name__ == "__main__":
    main()