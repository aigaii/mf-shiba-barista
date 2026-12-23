"""Shiba Barista Latte Art Sprint entry.

How the picture was chosen: three candidates were generated for this
brief and compared side by side on prompt adherence, visual craft,
charm, humour, and how clearly the latte art reads. The winner shipped
here shows a red Shiba Inu in a striped shirt and denim apron, round
glasses pushed up on its forehead, leaning over a wooden counter with
total concentration while it pours a thin milk stream from a steel jug
into a large ceramic cup. The rosetta pattern on the coffee is crisp
and centred, the paws and jug line up believably, the cup is complete
with handle and saucer, and there is no text or watermark anywhere.
The warm cafe background (espresso machine, pastry case, hanging
plants) supports the scene without stealing focus from the pour, which
is why this candidate beat the others.
"""

import os
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
# Every well-formed PNG ends with the empty IEND chunk; checking the
# trailer catches a truncated copy that the header check alone misses.
PNG_IEND_TRAILER = b"\x00\x00\x00\x00IEND\xaeB`\x82"
MAX_BYTES = 1024 * 1024


def main() -> None:
    source = Path(__file__).resolve().parent / "assets" / "entry.png"
    data = source.read_bytes()
    assert data[:8] == PNG_MAGIC, "source is not a PNG"
    assert data.endswith(PNG_IEND_TRAILER), "source PNG is truncated (no IEND)"
    assert 0 < len(data) <= MAX_BYTES, f"source is {len(data)} bytes, over 1 MiB"

    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.png"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(data)

    written = output.read_bytes()
    assert written == data, "written bytes differ from source"
    print(f"wrote {len(written)} bytes to {output}")


if __name__ == "__main__":
    main()
