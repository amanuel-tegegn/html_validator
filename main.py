import sys
from tokenizer import tokenize
from validator import validate


def main():
    if len(sys.argv) != 2:
        print("Usage: python main.py <file.html>")
        return

    path = sys.argv[1]

    try:
        with open(path, "r", encoding="utf-8-sig") as f:
            source = f.read()
    except FileNotFoundError:
        print("Error: file not found:", path)
        return
    except UnicodeDecodeError:
        print("Error: file is not valid UTF-8:", path)
        return
    except OSError as e:
        print("Error: could not read file:", e)
        return

    tokens, tokenizer_error = tokenize(source)
    error = validate(tokens, tokenizer_error)

    if error is None:
        print("Valid HTML under the assignment rules")
    else:
        print(error)


main()