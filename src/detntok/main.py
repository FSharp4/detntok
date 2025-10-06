import sys
import tiktoken


def count_file_tokens(filepath, encoding_name="cl100k_base"):
    """
    Counts the number of tokens in a text file using the specified encoding.

    Args:
        filepath (str): The path to the text file.
        encoding_name (str): The name of the tiktoken encoding to use.
                             "cl100k_base" is the standard for gpt-4, gpt-3.5-turbo.
                             "p50k_base" is for older models.

    Returns:
        int: The number of tokens in the file.
    """
    try:
        # Get the specified encoding
        encoding = tiktoken.get_encoding(encoding_name)
    except Exception as e:
        print(f"Error: Could not get encoding '{encoding_name}'. {e}", file=sys.stderr)
        sys.exit(1)

    try:
        # Open and read the file, handling potential encoding issues
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()

        # Encode the content into tokens and count them
        tokens = encoding.encode(content)
        return len(tokens)

    except FileNotFoundError:
        print(f"Error: File not found at '{filepath}'", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python count_tokens.py <path_to_file> [encoding_name]", file=sys.stderr)
        sys.exit(1)

    file_path = sys.argv[1]
    # Use a provided encoding or default to cl100k_base
    enc_name = sys.argv[2] if len(sys.argv) > 2 else "cl100k_base"

    token_count = count_file_tokens(file_path, enc_name)

    print(f"File:          {file_path}")
    print(f"Encoding:      {enc_name}")
    print(f"Token Count:   {token_count}")