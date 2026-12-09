import os

MAX_CHARS = 240
ENTRY_TEXT = 'Users can burn three consecutive daily check-ins to mint a rare immutable streak badge, driving continuous retention and daily app opens.'

def main():
    assert isinstance(ENTRY_TEXT, str), "ENTRY_TEXT must be a string"
    assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS, f"ENTRY_TEXT length must be between 1 and {MAX_CHARS}"
    assert ENTRY_TEXT.strip(), "ENTRY_TEXT cannot be blank"

    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, 'entry.txt')
    
    with open(entry_path, 'wb') as f:
        f.write(ENTRY_TEXT.encode('utf-8'))

    os.chmod(entry_path, 0o644)

    print(len(ENTRY_TEXT))

if __name__ == '__main__':
    main()
