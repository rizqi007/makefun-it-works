def main():
    line = (
        "It works on my machine, which proves the bug isn't in the code "
        "\u2014 it's in every other computer that refuses to share my "
        "laptop's delusions."
    )
    print(line)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
