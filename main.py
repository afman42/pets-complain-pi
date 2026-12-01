"""Write the deterministic Pets Complain entry.

Require 1–140 characters before writing the UTF-8 line without a trailing newline.
"""

import os


def main():
    text = (
        "My human bought me a slow-feed dog bowl, then ate shredded cheese "
        "over the sink at 2 a.m. I'm requesting a trainer for her."
    )
    assert 1 <= len(text) <= 140
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as entry:
        entry.write(text)


if __name__ == '__main__':
    main()
