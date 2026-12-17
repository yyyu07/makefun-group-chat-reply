LINE = (
    "Noted. Motion to adjourn until everyone has eaten, slept, "
    "and remembered we actually like each other."
)


def main():
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
