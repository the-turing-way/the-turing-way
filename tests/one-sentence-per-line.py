import os
import re
import shlex
import difflib
import argparse
from pull_files import filter_files

HERE = os.path.dirname(os.path.abspath(__file__))  # the tests/ folder
ABSOLUTE_HERE = os.path.dirname(HERE)
SCRIPT_PATH = "tests/one-sentence-per-line.py"
IGNORE_LIST = []  # Basenames of files to skip, e.g. ["all-contributors.md"]

# Things that must never be split: inline code, links/images, HTML tags, bare URLs
PROTECT = re.compile(r"`[^`]*`|!?\[[^\]]*\]\([^)]*\)|<[^>]+>|https?://\S+")
# Sentence end (. ! ?, optional closing quote/bracket), whitespace, then a capital
BOUNDARY = re.compile(r"([.!?]+[\"')\]*_]*)\s+(?=[\"'(\[*_]*[A-Z\0])")
ABBREVIATIONS = {
    "e.g.", "i.e.", "etc.", "vs.", "cf.", "mr.", "mrs.", "ms.",
    "dr.", "prof.", "st.", "approx.", "no.", "fig.",
}
# Optional blockquote markers, indentation, list marker and task checkbox
PREFIX = re.compile(
    r"^(?P<prefix>(?:\s*>)*\s*(?:(?:[-*+]|\d+[.)])\s+(?:\[[ xX]\]\s+)?)?)(?P<body>.*)$"
)
FENCE = re.compile(r"^\s*(```|~~~)")
SKIP = re.compile(r"^\s*(#|\||<|\[[^\]]+\]:|(-{3,}|\*{3,}|_{3,})\s*$)")


def parse_args():
    """Construct command line interface for the script"""
    DESCRIPTION = "Script to check that Markdown files have one sentence per line"
    parser = argparse.ArgumentParser(description=DESCRIPTION)

    parser.add_argument(
        "files",
        nargs="*",
        help="Specific files to check. If given, these override --pull-request",
    )
    parser.add_argument(
        "--pull-request",
        type=str,
        default=None,
        help="If the script is being run on a Pull Request, parse the PR number",
    )
    parser.add_argument(
        "--github-token",
        type=str,
        default=None,
        help="A Personal Access Token to authenticate calls to the GitHub API",
    )
    parser.add_argument(
        "--fix",
        action="store_true",
        help="Rewrite the files in place instead of failing",
    )

    return parser.parse_args()


def split_sentences(text):
    """
    Split a line of text into sentences, leaving inline code, links, HTML
    tags, URLs and common abbreviations intact.

    Arguments:
        text {string} -- The text of a single line (without list markers)

    Returns:
        {list} -- A list of sentences
    """
    stash = []

    def hide(match):
        stash.append(match.group(0))
        return f"\0{len(stash) - 1}\0"

    text = PROTECT.sub(hide, text)
    parts, start = [], 0
    for match in BOUNDARY.finditer(text):
        chunk = text[start : match.end(1)]
        words = chunk.split()
        if words and words[-1].lower().lstrip("\"'([*_") in ABBREVIATIONS:
            continue
        parts.append(chunk)
        start = match.end()
    parts.append(text[start:])

    return [re.sub(r"\0(\d+)\0", lambda m: stash[int(m.group(1))], p) for p in parts]


def format_text(text):
    """
    Put every sentence of a Markdown text on its own line, keeping
    indentation, list markers and blockquote markers.

    Headings, tables, code fences, front matter, HTML comments and other
    non-prose lines are left untouched.

    Arguments:
        text {string} -- The Markdown text

    Returns:
        {tuple} -- The reformatted text, and a list of the (1-based) line
                   numbers of the original text that contained more than one
                   sentence
    """
    out, bad_lines, in_fence, in_comment = [], [], False, False

    for i, line in enumerate(text.split("\n")):
        # YAML front matter at the very top
        if i == 0 and line.strip() == "---":
            in_fence = "frontmatter"
            out.append(line)
            continue
        if in_fence == "frontmatter":
            out.append(line)
            if line.strip() in ("---", "..."):
                in_fence = False
            continue
        # Fenced code blocks
        if FENCE.match(line):
            in_fence = not in_fence
            out.append(line)
            continue
        # HTML comments (possibly spanning several lines)
        if in_comment:
            out.append(line)
            if "-->" in line:
                in_comment = False
            continue
        if "<!--" in line:
            if "-->" not in line.split("<!--", 1)[1]:
                in_comment = True
            out.append(line)
            continue
        if in_fence or not line.strip() or SKIP.match(line):
            out.append(line)
            continue

        match = PREFIX.match(line)
        prefix, body = match.group("prefix"), match.group("body")
        trailing = body[len(body.rstrip()) :]  # keep "  " hard line breaks
        sentences = split_sentences(body.rstrip())
        if len(sentences) == 1:
            out.append(line)
            continue
        # Continuation lines: keep "> " markers, replace bullet/number with spaces
        cont = re.sub(r"[-*+]|\d+[.)]|\[[ xX]\]", lambda b: " " * len(b.group()), prefix)
        bad_lines.append(i + 1)
        out.append(prefix + sentences[0])
        out.extend(cont + s for s in sentences[1:])
        out[-1] += trailing

    return "\n".join(out), bad_lines


def check_files(files, fix=False):
    """
    Function to read in Markdown files and check whether each sentence is on
    its own line. With fix=True, offending files are rewritten in place.

    Arguments:
        files {list} -- List of filenames to be checked

    Keyword Arguments:
        fix {bool} -- Rewrite offending files instead of just reporting them
                      (default: {False})

    Returns:
        {dict} -- Dictionary: Top level keys are absolute filepaths to files
                  that are not formatted correctly. Each of these has two keys:
                  'lines' containing the offending line numbers, and 'diff'
                  containing a diff of the needed changes.
    """
    failing_files = {}

    for filename in files:
        if not filename.endswith(".md") or os.path.basename(filename) in IGNORE_LIST:
            continue
        path = os.path.join(ABSOLUTE_HERE, filename)
        try:
            with open(path, encoding="utf8") as f:
                text = f.read()
        except FileNotFoundError:
            continue  # e.g. the file was deleted in the Pull Request

        formatted, bad_lines = format_text(text)
        if formatted == text:
            continue

        diff = difflib.unified_diff(
            text.splitlines(),
            formatted.splitlines(),
            fromfile=os.path.relpath(path, ABSOLUTE_HERE),
            tofile="(one sentence per line)",
            lineterm="",
        )
        failing_files[os.path.abspath(path)] = {
            "lines": bad_lines,
            "diff": "\n".join(diff),
        }

        if fix:
            with open(path, "w", encoding="utf8", newline="\n") as f:
                f.write(formatted)

    return failing_files


def format_line_numbers(numbers):
    """
    Collapse consecutive line numbers into ranges, e.g. [1, 2, 3, 5] -> "1-3, 5"

    Arguments:
        numbers {list} -- Sorted list of line numbers

    Returns:
        {string} -- The line numbers as a compact string
    """
    ranges = []
    for number in numbers:
        if ranges and number == ranges[-1][1] + 1:
            ranges[-1][1] = number
        else:
            ranges.append([number, number])

    return ", ".join(str(a) if a == b else f"{a}-{b}" for a, b in ranges)


def construct_error_message(files_dict):
    """
    Function to construct an error message listing the files that need
    reformatting and the command to fix them.

    Arguments:
        files_dict {dictionary} -- Dictionary of failing files, the offending
                                   line numbers and a diff of the changes

    Returns:
        {string} -- The error message to be raised
    """
    relative_paths = [
        os.path.relpath(path, ABSOLUTE_HERE) for path in sorted(files_dict.keys())
    ]
    quoted = " ".join(shlex.quote(path) for path in relative_paths)

    error_message = ["Files not formatted as one sentence per line:\n"]
    for path in sorted(files_dict.keys()):
        lines = format_line_numbers(files_dict[path]["lines"])
        error_message.append(
            f"\t{os.path.relpath(path, ABSOLUTE_HERE)}:\tmultiple sentences on line(s)\t[{lines}]"
        )
    error_message.append(
        "\nRun the following from the root of the repository, then commit the result:\n"
    )
    error_message.append(f"\tpython {SCRIPT_PATH} --fix {quoted}\n")

    return "\n".join(error_message)


def get_all_files(directory=os.path.join(ABSOLUTE_HERE, "book", "website")):
    """
    Get a list of Markdown files to be checked.

    Keyword Arguments:
        directory {string} -- The directory containing the files to check

    Returns:
        {list} -- List of files to check
    """
    files = []

    for rootdir, _, filenames in os.walk(directory):
        for filename in filenames:
            if filename.endswith(".md"):
                files.append(os.path.join(rootdir, filename))

    return files


def main():
    """Main function"""
    args = parse_args()

    if args.files:
        files = [os.path.abspath(f) for f in args.files]
    elif args.pull_request is not None:
        files = filter_files(args.pull_request, github_token=args.github_token)
    else:
        files = get_all_files()

    failing_files = check_files(files, fix=args.fix)

    if args.fix:
        for path in sorted(failing_files.keys()):
            print(f"Reformatted {os.path.relpath(path, ABSOLUTE_HERE)}")
    elif failing_files:
        for info in failing_files.values():
            print(info["diff"], "\n")
        raise Exception(construct_error_message(failing_files))


if __name__ == "__main__":
    main()
