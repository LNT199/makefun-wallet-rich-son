import os


def output_path():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    if target.endswith(".txt"):
        return target
    return os.path.join(target, "entry.txt")


def build_entry():
    fragment_a = "I took in $1,850 yesterday."
    fragment_b = "Rent and your sister's $300 tuition left before breakfast,"
    fragment_c = "signed 'from your rich son' —"
    fragment_d = "Mum just called to frame the note."
    parts = [fragment_a, fragment_b, fragment_c, fragment_d]
    return " ".join(parts)


def main():
    entry = build_entry()
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    print(entry)
    print(len(entry))


if __name__ == "__main__":
    main()
