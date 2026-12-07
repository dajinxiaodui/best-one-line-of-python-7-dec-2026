"""Best One Line of Python: a Mandelbrot set rendered in one line.

The entry is a single line of Python that draws the Mandelbrot fractal as
ASCII art. A walrus operator inside a list comprehension iterates
z = z*z + c fifty times from z = 0; points that stay bounded (|z| < 2) are
ink, the rest are blank. No imports, no helpers, no second line.
"""

import os

ONE_LINE = (
    "print('\\n'.join(''.join('#'if abs((lambda z,c:[z:=z*z+c for _ in "
    "range(50)][-1])(0j,complex(x/30-2.2,y/12-1)))<2 else' 'for x in "
    "range(78))for y in range(24)))"
)

# The entry must be exactly one line of Python.
assert "\n" not in ONE_LINE.strip() and ONE_LINE.strip(), "entry is not one line"
assert len(ONE_LINE) <= 500, "entry exceeds the 500-character gate"

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ONE_LINE + "\n")
    print(ONE_LINE)
