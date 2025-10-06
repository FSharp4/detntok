# tcount-project/src/tcount/cli.py

import argparse
import sys
import tiktoken


def main():
    """Main function for the tcount command-line tool."""

    parser = argparse.ArgumentParser(
        description="Count the number of LLM tokens in a text file locally."
    )
    parser.add_argument(
        "filepath",
        metavar="FILEPATH",
        type=str,
        help="The path to the text file to process."
    )
    parser.add_argument(
        "-e", "--encoding",
        type=str,
        default="cl100k_base",
        help="The tiktoken encoding to use (e.g., 'cl100k_base', 'p50k_base'). Defaults to 'cl100k_base'."
    )

    args = parser.parse_args()

    try:
        encoding = tiktoken.get_encoding(args.encoding)
    except Exception as e:
        print(f"Error: Could not get encoding '{args.encoding}'. {e}", file=sys.stderr)
        sys.exit(1)

    try:
        with open(args.filepath, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()

        tokens = encoding.encode(content)
        token_count = len(tokens)

        print(f"File:          {args.filepath}")
        print(f"Encoding:      {args.encoding}")
        print(f"Token Count:   {token_count}")

    except FileNotFoundError:
        print(f"Error: File not found at '{args.filepath}'", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()