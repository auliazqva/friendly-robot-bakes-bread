#!/usr/bin/env python3
"""He Baked It Himself! - make.fun one-image entry (rebuild).

Bounty: One Image: A Friendly Robot Trying to Bake Bread
Slug: u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef
Gate: one 1024x1024 PNG, at most 1 MiB, written to /output/entry.png.

Composition workshop (judge: Pixar concept artist, pairwise voting;
scores are Appeal / Story / Silhouette / Pairwise punch, each /10):

1. Judge lens: instant story, appealing silhouette and emotion beat
   detail. At thumbnail size "tiny robot + lopsided sourdough + pride"
   must read in one second: big round loaf, small round robot, clear
   gesture. Flour dust is the comedy evidence; warm kitchen light is
   the heart. Symmetrical centred poses lose to a dynamic diagonal
   with the loaf tilted like a trophy.

2. A) Trophy Lift - tiny robot hoists the loaf overhead on tiptoes,
   knees buckling, flour puff halo. 9/9/10/9 = 37.
   B) Giant Loaf, Tiny Chef - loaf bigger than the robot, robot peeking
   proudly from behind with a thumbs-up mitt. 8/8/9/8 = 33.
   A wins on gesture; B risks the loaf hiding the character.

3. C) Oven Reveal - tray pulled from a glowing oven, steam curling
   into a heart. 9/8/7/8 = 32; the oven rectangle eats the frame.
   D) Flour Sneeze - mid-sneeze flour explosion, loaf safe in one arm.
   7/9/8/7 = 31; funny, but a sneeze can read as distress, not pride,
   and the prompt asks for proudly holding.

4. E) Too-Big Apron Parade - apron dragging, chef hat over one eye,
   marching the loaf to camera. 8/7/8/7 = 30.
   F) Presenting to You - three-quarter robot extending the tray
   toward the viewer, loaf lopsided toward the lens, eyes locked on
   the viewer. 10/9/9/10 = 38. Winner: direct eye contact plus a
   foreshortened loaf stops the pairwise scroll, pride unmistakable.

5. Refining F: robot left of centre, loaf right and slightly higher
   on a diagonal; one side ballooned golden, the other collapsed,
   crooked scoring slash. Flour on antenna, handprint on belly, puff
   at the feet - evidence without hiding shapes. Cream/teal robot
   against a deep teal kitchen, amber rim light, one red mitt accent.

6. Final brief: square polished 3D animated-film concept art, tiny
   round cream-and-teal robot proudly presenting the lopsided loaf on
   a wooden board, flopped chef hat, beaming eyes, simple cozy kitchen,
   props only at the edges. No text, logos, brands or extra characters;
   the imperfection is the joke and the heart.

The illustration ships beside this file as preview.png. This script
reads it via __file__, self-checks the gate, and writes it atomically
to /output/entry.png (OUTPUT_PATH overrides the destination).
"""

import os
import struct
import sys
import tempfile
from pathlib import Path

EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
DEFAULT_OUTPUT = "/output/entry.png"


def find_preview():
    # Resolve beside this script first: the grader's cwd is not promised.
    here = Path(__file__).resolve().parent
    for candidate in (here / "preview.png", Path.cwd() / "preview.png"):
        if candidate.is_file():
            return candidate
    raise FileNotFoundError("preview.png not found beside main.py (%s)" % here)


def check_png(data):
    if len(data) > MAX_BYTES:
        raise ValueError("entry is %d bytes, over the 1 MiB cap" % len(data))
    if len(data) < 45:
        raise ValueError("entry too short to be a valid PNG: %d bytes" % len(data))
    if data[:8] != PNG_SIGNATURE:
        raise ValueError("missing PNG signature")
    ihdr_len = struct.unpack(">I", data[8:12])[0]
    if data[12:16] != b"IHDR" or ihdr_len != 13:
        raise ValueError("first chunk is not a 13-byte IHDR")
    width, height = struct.unpack(">II", data[16:24])
    bit_depth, colour_type = data[24], data[25]
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError("IHDR is %dx%d, expected 1024x1024" % (width, height))
    if bit_depth not in (1, 2, 4, 8, 16) or colour_type not in (0, 2, 3, 4, 6):
        raise ValueError("implausible IHDR bit depth/colour type")
    if data[-12:] != b"\x00\x00\x00\x00IEND\xaeB`\x82":
        raise ValueError("missing IEND trailer at end of file")
    return width, height


def write_atomically(destination, data):
    dest = Path(destination)
    dest.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=str(dest.parent), suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_name, dest)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise
    return dest


def main():
    preview = find_preview()
    data = preview.read_bytes()
    width, height = check_png(data)
    output = os.environ.get("OUTPUT_PATH") or DEFAULT_OUTPUT
    dest = write_atomically(output, data)
    written = dest.read_bytes()
    if written != data:
        raise RuntimeError("written bytes differ from preview.png")
    check_png(written)
    print("wrote %s (%dx%d PNG, %d bytes, verified identical to %s)"
          % (dest, width, height, len(written), preview.name))
    return 0


if __name__ == "__main__":
    sys.exit(main())
