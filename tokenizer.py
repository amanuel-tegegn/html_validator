class Token:
    def __init__(self, kind, value, line, self_closing=False):
        self.kind = kind
        self.value = value
        self.line = line
        self.self_closing = self_closing


def is_name_char(ch):
    return ch.isalnum() or ch == "-"


def tokenize(source):
    tokens = []
    i = 0
    line = 1
    n = len(source)

    while i < n:

        if source[i] != "<":
            start = i
            start_line = line
            while i < n and source[i] != "<":
                if source[i] == "\n":
                    line += 1
                i += 1
            tokens.append(Token("text", source[start:i], start_line))

        elif source.startswith("<!--", i):
            end = source.find("-->", i + 4)
            if end == -1:
                return tokens, "Line %d: Comment is never closed (missing -->)" % line
            comment = source[i:end + 3]
            tokens.append(Token("comment", "", line))
            line += comment.count("\n")
            i = end + 3

        elif source.startswith("<!", i):
            end = source.find(">", i)
            if end == -1:
                return tokens, "Line %d: Unfinished <! declaration" % line
            content = " ".join(source[i + 2:end].split()).lower()
            if content != "doctype html":
                return tokens, "Line %d: Invalid doctype, expected <!DOCTYPE html>" % line
            tokens.append(Token("doctype", "", line))
            line += source[i:end + 1].count("\n")
            i = end + 1

        elif source.startswith("</", i):
            j = i + 2
            while j < n and is_name_char(source[j]):
                j += 1
            name = source[i + 2:j].lower()
            k = j
            while k < n and source[k].isspace():
                k += 1
            if name == "" or k >= n or source[k] != ">":
                return tokens, "Line %d: Malformed closing tag" % line
            tag_text = source[i:k + 1]
            tokens.append(Token("close", name, line))
            line += tag_text.count("\n")
            i = k + 1

        else:
            j = i + 1
            if j >= n or not source[j].isalpha():
                return tokens, ("Line %d: '<' must be followed by a tag name "
                                "(use &lt; for a literal <)" % line)
            while j < n and is_name_char(source[j]):
                j += 1
            name = source[i + 1:j].lower()

            tag_line = line
            current_line = line
            quote = None
            found_end = False
            k = j
            while k < n:
                ch = source[k]
                if ch == "\n":
                    current_line += 1
                if quote is not None:
                    if ch == quote:
                        quote = None
                elif ch == '"' or ch == "'":
                    quote = ch
                elif ch == "<":
                    break
                elif ch == ">":
                    found_end = True
                    break
                k += 1

            if not found_end:
                return tokens, "Line %d: Tag <%s> is not finished" % (tag_line, name)

            inside = source[j:k].rstrip()
            self_closing = inside.endswith("/")
            tokens.append(Token("open", name, tag_line, self_closing))
            line = current_line
            i = k + 1

    return tokens, None