"""Entry for make.fun mini 'Your Mom's Most Repeated Line'.

Writes the entry text to /output/entry.txt, exactly as the bounty requires.
The entry is the one sentence the entrant's mom repeats most often.
"""

ENTRY = "Pulang sebelum azan magrib, jangan sampai mama yang jemput pakai sendal!"


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote entry ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
# Entry text fixed at build time; do not edit by hand.
