from module5_mod import NumberStore


def main() -> None:
    n = int(input())
    store = NumberStore()
    store.add_numbers_from_input(n)
    x = int(input())
    print(store.find_first_index(x))


if __name__ == "__main__":
    main()
