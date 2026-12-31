import os

parts = [
    "Honestly, ",
    "I saw you ",
    "waving, but ",
    "in eleven ",
    "years on ",
    "Route 42 ",
    "nobody has ",
    "ever waved ",
    "at me just ",
    "to say hi, ",
    "so I ",
    "panicked, ",
    "honked twice ",
    "like an ",
    "idiot, and ",
    "drove off ",
    "before you ",
    "could see ",
    "me blush.",
]

def build_text():
    return "".join(parts)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(build_text())
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
