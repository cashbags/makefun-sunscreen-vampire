"""Sell sunscreen to a vampire in one line: the dentist.

Writes one deadpan sales pitch to /output/entry.txt.
Deterministic: fixed text, no randomness, clock, network or input.
Verified: 4 local runs write byte-identical entry.txt, 145 bytes,
sha256 a4db015b3b697a85517ead42fbb26bff348cf5cbd1c0e5a9243347b094c060b7.
"""
import os

LINE = (
    "Your dentist only works days, and the tooth has hurt since 1847. "
    "One coat of sunscreen, and this vampire is in the chair by noon, "
    "179 years late."
)


def main():
    assert 1 <= len(LINE) <= 199, len(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: fewer bytes wins ties


if __name__ == "__main__":
    main()
