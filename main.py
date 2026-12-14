import os

ENTRY_TEXT = "Apologies: I force-pushed main on Friday after classifying your commits as low-probability tokens, but I'm 94% confident this timeline tests better."

def validate(text):
    if '\n' in text:
        raise ValueError('must be single line')
    if not text.endswith('.'):
        raise ValueError('must end with period')
    if not (1 <= len(text) <= 199):
        raise ValueError('must be 1..199 chars')
    if text != text.strip():
        raise ValueError('must have no leading or trailing whitespace')
    return True

def main():
    output_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    validate(ENTRY_TEXT)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)

if __name__ == "__main__":
    main()
