from stack import Stack

VOID_TAGS = ["br", "hr", "img", "meta", "link", "input"]


def validate(tokens, tokenizer_error):
    stack = Stack()
    seen_doctype = False
    root_seen = False
    root_closed = False
    html_children = []

    for token in tokens:

        if token.kind == "comment":
            continue

        if token.kind == "doctype":
            if seen_doctype:
                return "Line %d: Only one <!DOCTYPE html> is allowed" % token.line
            if root_seen:
                return "Line %d: <!DOCTYPE html> must come before <html>" % token.line
            seen_doctype = True

        elif token.kind == "text":
            if token.value.strip() == "":
                continue
            leading = token.value[:len(token.value) - len(token.value.lstrip())]
            text_line = token.line + leading.count("\n")
            if stack.is_empty():
                return "Line %d: Text is not allowed outside <html>" % text_line
            top_name = stack.peek().name
            if top_name == "html":
                return "Line %d: Text is not allowed directly inside <html>" % text_line
            if top_name == "head":
                return "Line %d: Text is not allowed directly inside <head>" % text_line

        elif token.kind == "open":
            name = token.value

            if token.self_closing and name not in VOID_TAGS:
                return "Line %d: <%s/> cannot be self-closed; use <%s></%s>" % (
                    token.line, name, name, name)

            if stack.is_empty():
                if root_closed:
                    return "Line %d: Nothing is allowed after </html>, found <%s>" % (
                        token.line, name)
                if not seen_doctype:
                    return "Line %d: Missing <!DOCTYPE html> before <html>" % token.line
                if name != "html":
                    return "Line %d: Expected <html> as the root, found <%s>" % (
                        token.line, name)
                root_seen = True

            elif stack.peek().name == "html":
                if name not in ("head", "body"):
                    return "Line %d: Inside <html> only <head> and <body> are allowed, found <%s>" % (
                        token.line, name)
                count = len(html_children)
                if count == 0 and name == "body":
                    return "Line %d: Expected <head> first, found <body>" % token.line
                if count == 1 and name == "head":
                    return "Line %d: Duplicate <head>; <body> must come next" % token.line
                if count >= 2:
                    return "Line %d: <html> already has <head> and <body>, found extra <%s>" % (
                        token.line, name)
                html_children.append(name)

            else:
                if name in ("html", "head", "body"):
                    return "Line %d: <%s> is not allowed here" % (token.line, name)

            if name not in VOID_TAGS:
                stack.push(name, token.line)

        elif token.kind == "close":
            name = token.value

            if name in VOID_TAGS:
                return "Line %d: <%s> is a void element and must not have a closing tag" % (
                    token.line, name)
            if stack.is_empty():
                return "Line %d: Unexpected </%s>, no tag is open" % (token.line, name)

            top = stack.peek()
            if top.name != name:
                return "Line %d: Expected </%s>, found </%s>" % (
                    token.line, top.name, name)

            if name == "html":
                if len(html_children) == 0:
                    return "Line %d: <html> must contain <head> and <body>" % token.line
                if len(html_children) == 1:
                    return "Line %d: <html> is missing its <body>" % token.line
                root_closed = True

            stack.pop()

    if tokenizer_error is not None:
        return tokenizer_error
    if not seen_doctype:
        return "Line 1: Missing <!DOCTYPE html>"
    if not root_seen:
        return "Line 1: No <html> element found"
    if not stack.is_empty():
        top = stack.peek()
        return "Line %d: <%s> was never closed" % (top.line, top.name)

    return None