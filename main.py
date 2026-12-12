"""It works on my machine: one-line excuse.

The excuse names the cause instead of listing symptoms. The fix never
left the laptop, and the demo to the CEO is happening anyway. That
last detail is the punchline, so it goes last.

Revision note: "uncommitted, unpushed" escalates in the order a
developer would check, so the confession feels procedural rather than
random. Repeating "on my machine" turns the cliche into the literal
explanation, and the CEO demo raises the stakes without needing a
second sentence or a named villain.
"""

import os

ENTRY = (
    "It works on my machine because the fix is still on my machine: "
    "uncommitted, unpushed, and currently being demoed to the CEO."
)


def main():
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY), "characters")


if __name__ == "__main__":
    main()
