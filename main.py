"""The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one recipe line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

The field leans hard on browned butter, lemon, chicken thighs and
spaghetti, so this entry goes somewhere nobody else went: beets.
Four cheap beets roasted unpeeled until jammy, torn over cold tangy
whipped yogurt, finished with toasted walnuts -- three ordinary
ingredients, one patient trick (roast them in their skins so the
sugars concentrate and the skins slip straight off), and a plate
that looks and tastes like a tasting-menu starter.

Before writing, the program validates its own line against the
bounty gate (one line, 1 to 160 characters, not only whitespace)
and against the recipe brief itself: all three ingredients named,
the roasting temperature and time present, no fourth ingredient
sneaking in. It refuses to write anything invalid. The write is
atomic (temp file, then rename) and read back afterwards, so the
bytes on disk are provably the validated line. The output file is
explicitly chmodded to 0644 (and the output directory to 0755 where
permitted): tempfile.mkstemp creates its file 0600, and the atomic
rename would otherwise carry that private mode onto entry.txt,
leaving it unreadable to a grader running as a different user.
"""

import os
import sys
import tempfile

MIN_CHARS = 1
MAX_CHARS = 160

LINE = (
    "Roast 4 unpeeled beets at 220°C for 50 min till knife-tender; "
    "slip off skins, tear jammy ruby wedges over cold, tangy "
    "whipped yogurt, scatter toasted walnuts."
)

# The three ingredients the brief allows, and the exact trick that
# elevates them. The validator checks both are really in the line.
INGREDIENTS = ("beets", "yogurt", "walnuts")
TRICK_MARKERS = ("unpeeled", "220°c", "50 min", "knife-tender")

# Common fourth ingredients that must not sneak into the line.
FORBIDDEN = (
    "butter", "lemon", "honey", "cheese", "garlic", "olive oil",
    "salt", "sugar", "cream", "herb", "vinegar", "chili",
)


def check(line):
    """Return a problem description, or None if the line passes."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        return "line is %d characters, gate is %d-%d" % (
            len(line),
            MIN_CHARS,
            MAX_CHARS,
        )
    if "\n" in line or "\r" in line:
        return "line must be a single line"
    if line.strip() != line or not line.strip():
        return "line must not be blank or padded with whitespace"
    # Reject tabs and other control characters: they can render
    # invisibly in a judge's viewer and corrupt a one-line entry.
    for ch in line:
        if ch == "\t" or ord(ch) < 0x20 or ord(ch) == 0x7F:
            return "line contains a tab or control character"
    if "  " in line:
        return "line must use single spaces between words"
    if line[-1] not in ".!?":
        return "line must end with terminal punctuation"
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        return "line is not valid UTF-8 text: %s" % exc
    words = line.split(" ")
    if any(not word for word in words):
        return "line contains an empty word (stray spacing)"
    if not 10 <= len(words) <= 40:
        return "line is %d words, expected a recipe of 10-40" % len(words)
    lowered = line.lower()
    for ingredient in INGREDIENTS:
        if ingredient not in lowered:
            return "line never names ingredient %r" % ingredient
    for marker in TRICK_MARKERS:
        if marker not in lowered:
            return "line is missing the trick marker %r" % marker
    for extra in FORBIDDEN:
        if extra in lowered:
            return "line smuggles in a fourth ingredient: %r" % extra
    return None


def self_test():
    """Guard the validator itself with known good/bad samples.

    If a future edit breaks check(), this fails loudly before any
    entry is written instead of silently shipping an invalid line.
    """
    good = LINE
    bad_samples = [
        "",
        " padded at the start.",
        "padded at the end. ",
        "two\nlines in one entry.",
        "a\ttab hiding inside.",
        "double  space inside.",
        "Roast beets and yogurt and walnuts with no trick at all here.",
        LINE.replace("walnuts", "walnuts and honey"),
        "x" * (MAX_CHARS + 1) + ".",
    ]
    if check(good) is not None:
        return "self-test failed: valid sample was rejected"
    for sample in bad_samples:
        if check(sample) is None:
            return "self-test failed: invalid sample %r was accepted" % sample
    return None


def write_atomically(line, out_path):
    """Write via a sibling temp file, rename, then verify by reading."""
    out_dir = os.path.dirname(os.path.abspath(out_path))
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(line)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_path, out_path)
        # mkstemp's 0600 mode survives the rename; make the entry
        # world-readable so a grader running as another user can
        # read it (mode 0644), and keep the directory traversable.
        os.chmod(out_path, 0o644)
        try:
            os.chmod(out_dir, 0o755)
        except OSError:
            pass
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    with open(out_path, encoding="utf-8") as handle:
        if handle.read() != line:
            raise IOError("entry on disk differs from the validated line")


def main():
    problem = self_test() or check(LINE)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not out_dir.strip():
        print("MAKEFUN_OUTPUT_DIR is set but empty", file=sys.stderr)
        return 1
    try:
        os.makedirs(out_dir, exist_ok=True)
        if not os.path.isdir(out_dir):
            print("output path is not a directory: %s" % out_dir, file=sys.stderr)
            return 1
        write_atomically(LINE, os.path.join(out_dir, "entry.txt"))
    except OSError as exc:
        print("could not write entry: %s" % exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
