import os
import argparse
import sys
import io


def read_lines(file):
    """
    Read lines from a binary file, decode them, and return a list of lines.
    """
    file_bytes = file.read()
    text = file_bytes.decode()
    lines = text.split(os.linesep)[:-1]
    return lines


def get_file_name(file_path):
    """
    Extract and return the file name from a given file path.
    """
    file_name = file_path.split(os.path.sep)[-1]
    return file_name


def count_characters(file):
    """
    Count the number of characters in a file.
    """
    file.seek(0)  # seek to the beginning of the file
    text = file.read()
    return len(text)


def count_lines(file):
    """
    Count the number of lines in a file.
    """
    file.seek(0)
    lines = read_lines(file)
    return len(lines)


def count_words(file):
    """
    Count the number of words in a file.
    """
    file.seek(0)
    lines = read_lines(file)
    text = " ".join(lines)
    words_count = len(text.split())
    return words_count


def get_size(file):
    """
    Get the size of the file in bytes.
    """
    file.seek(0, 2)
    file_size = file.tell()
    return file_size


def main(args):
    """
    Main function to parse arguments and calculate file statistics.
    """
    # if a file path is provided
    if args.filename:
        try:
            file = open(args.filename, "rb")
        except FileNotFoundError as e:
            print(f"File not found: {e}")
            sys.exit(1)
        except PermissionError as e:
            print(f"Permission denied: {e}")
            sys.exit(1)
        except OSError as e:
            print(f"OS error: {e}")
            sys.exit(1)
    else:
        file = io.BytesIO()
        input_bytes = sys.stdin.read().encode()
        file.write(input_bytes)

    # if no options provided
    no_options_provided = not args.c and not args.l and not args.w and not args.m
    outputs = []

    if args.c:
        file_size_bytes = get_size(file)
        outputs.append((file_size_bytes))
    if args.l or no_options_provided:
        lines_count = count_lines(file)
        outputs.append(lines_count)
    if args.w or no_options_provided:
        word_count = count_words(file)
        outputs.append(word_count)
    if args.m or no_options_provided:
        characters_count = count_characters(file)
        outputs.append(characters_count)

    file_name = "" if not args.filename else get_file_name(args.filename)
    outputs.append(file_name)
    print("    " + "   ".join(map(str, outputs)))
    file.close()


def parse_arguments():
    """
    Parse command line arguments for the script.
    """
    parser = argparse.ArgumentParser(
        prog="wc",
        description="counts bytes, lines, characters, size of a file or a file stream",
    )
    parser.add_argument("filename", nargs="?")
    parser.add_argument("-c", action="store_true", help="shows file size in bytes")
    parser.add_argument("-l", action="store_true", help="shows lines count")
    parser.add_argument("-w", action="store_true", help="shows words count")
    parser.add_argument("-m", action="store_true", help="shows characters count")

    return parser.parse_args()


if __name__ == "__main__":
    args = parse_arguments()
    main(args)
