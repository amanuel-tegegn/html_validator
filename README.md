# HTML File Validator

Language: Python 3
Files: main.py, stack.py, tokenizer.py, validator.py

## How to run

From inside the html_validator folder:

    python main.py tests/valid1.html

Replace the path with any .html file you want to check.

## How it works

- stack.py: my own stack built from a linked list (push, pop, peek, is_empty).
  Each node stores a tag name and the line number where it was opened.
- tokenizer.py: reads the file character by character and splits it into tokens
  (text, opening tag, closing tag, comment, doctype). It counts line numbers
  starting at 1 and ignores a ">" that is inside a quoted attribute value.
- validator.py: goes through the tokens. Opening tags are pushed onto the stack.
  Each closing tag is compared with the tag on top of the stack
  (last in, first out). It also checks the document structure rules.
- main.py: reads the file as UTF-8, runs the tokenizer and validator,
  and prints the result.

Only the first problem found is reported.

## Output

- If everything is correct: Valid HTML under the assignment rules
- If not: the first problem with its line number, for example
  Line 5: Expected </em>, found </p>
- For an unclosed tag, the line where the tag was opened is reported.

## Rules checked

- One <!DOCTYPE html> before a single <html> root
- <html> has exactly two children: <head> then <body>
- Tag names and the doctype are case-insensitive
- Every normal element needs a matching closing tag
- Void elements (br, hr, img, meta, link, input) have no closing tag
- Attributes can use single or double quotes
- Comments (<!-- -->) are allowed
- A literal < in text must be written as &lt;

## Assumptions

- Text directly inside <html> or <head> is an error. Text inside <body>
  or inside other elements (like <title>) is allowed.
- Scripts, styles and omitted closing tags are not supported.

## Test files

The tests folder has 2 valid files and 9 invalid files, one for each
kind of error.