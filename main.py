#!/usr/bin/env python3
"""
He Baked It Himself! -- make.fun pairwise image entry.
Writes one 1024x1024 PNG to /output/entry.png (gate: PNG, <= 1 MiB).

Composition workshop (scored 1-10 on: comedic clarity at thumbnail
size, expression, storytelling props):
  A. Loaf raised overhead like a trophy, flour snow ......... 10/9/7
     Instant silhouette, but the tray/presentation story is lost.
  B. Robot peeking over the counter, loaf bigger than robot .  8/8/8
     Strong scale gag, but the face is partly hidden.
  C. Robot presenting the loaf on a tray to camera, chef hat
     askew, beaming straight at the viewer ..................  9/10/8  <- CHOSEN
     Direct eye contact plus a presentation gesture wins pairwise;
     merged with A's trophy energy (chest puffed, chin up).
  D. Chaos kitchen, robot slipping on flour, loaf airborne .  7/7/9
     Funny, but cluttered at thumbnail size; loaf reads as a blob.
  E. Robot hugging the loaf like a baby, eyes closed ........  8/9/6
     Sweet, but less "proud baker" comedy.
  F. Before/after split panel ...............................  5/6/7
     Halves the subject and risks one-picture clarity.

Chosen staging: tiny cream-and-teal robot centre-frame behind a
wooden counter, tray at chest height so the face stays fully above
the loaf. The sourdough is the second-largest shape and the joke:
one side ballooned huge, the other collapsed flat, leaning
sideways, one dramatic scored slash. Flour storytelling is worn,
not scattered: dusted antenna and nose, a flour handprint on the
belly, flopped chef hat, one red oven mitt (the other missing).
Props stay at the counter edges -- tipped flour sack, rolling pin,
cracked eggshell -- so the thumbnail stays clean. Palette: cream
robot and golden-orange loaf pop against a deeper teal kitchen;
warm window light from the left. No text, logos, or brands.

The illustration ships as preview.png beside this file in the
repository (everything the entry runs must be in its repository at
the submitted commit; the grader runs python3 -P -s /bot/main.py
with the repository's other files beside it). It is deliberately
NOT embedded as base64 in this file. This program reads the shipped
PNG, self-checks the gate, and writes it atomically to
/output/entry.png (OUTPUT_PATH env var overrides, for local tests).
No network, no secrets, no code read from anywhere the repository
does not ship.
"""
import os
import struct
import sys

GATE_MAX_BYTES = 1_048_576  # 1 MiB
GATE_WIDTH = 1024
GATE_HEIGHT = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
IEND_TRAILER = b"\x00\x00\x00\x00IEND\xaeB`\x82"
DEFAULT_OUTPUT_PATH = "/output/entry.png"


def candidate_paths():
    """Where the shipped preview.png may sit, best first.

    The grader runs /bot/main.py but does not promise a working
    directory, so resolve relative to this file first and only
    then fall back to the current directory.
    """
    try:
        here = os.path.dirname(os.path.abspath(__file__))
    except NameError:  # exec'd without __file__: cwd fallbacks still apply
        here = os.getcwd()
    seen = []
    for path in (
        os.path.join(here, "preview.png"),
        os.path.join(os.getcwd(), "preview.png"),
        "/bot/preview.png",
        "preview.png",
    ):
        if path not in seen:
            seen.append(path)
    return seen


def load_entry_png():
    errors = []
    for path in candidate_paths():
        try:
            with open(path, "rb") as handle:
                return path, handle.read()
        except OSError as exc:
            errors.append("%s: %s" % (path, exc))
    raise SystemExit(
        "preview.png not found beside main.py; tried: " + "; ".join(errors)
    )


def check_gate(data):
    if not data:
        raise SystemExit("entry PNG is empty")
    if len(data) > GATE_MAX_BYTES:
        raise SystemExit(
            "entry is %d bytes, over the 1 MiB gate (%d)"
            % (len(data), GATE_MAX_BYTES)
        )
    if not data.startswith(PNG_SIGNATURE):
        raise SystemExit("entry does not start with the PNG signature")
    # IHDR is the first chunk: length(4) type(4) width(4) height(4).
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise SystemExit("entry PNG has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    # IHDR continues: bit depth(1) colour type(1) -- both must be
    # plausible PNG values, catching a header that only looks right.
    if len(data) < 26 or data[24] not in (1, 2, 4, 8, 16) or data[25] not in (0, 2, 3, 4, 6):
        raise SystemExit("entry PNG has an implausible IHDR bit depth/colour type")
    # A whole PNG ends with the empty IEND chunk (12 bytes with CRC);
    # the gate wants a whole file, so refuse a truncated one here.
    if not data.endswith(IEND_TRAILER):
        raise SystemExit("entry PNG is truncated (no IEND trailer)")
    if (width, height) != (GATE_WIDTH, GATE_HEIGHT):
        raise SystemExit(
            "entry is %dx%d, gate wants %dx%d"
            % (width, height, GATE_WIDTH, GATE_HEIGHT)
        )
    return width, height


def write_atomically(path, data):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    tmp_path = path + ".tmp"
    with open(tmp_path, "wb") as handle:
        handle.write(data)
    os.replace(tmp_path, path)


def main():
    output_path = os.environ.get("OUTPUT_PATH") or DEFAULT_OUTPUT_PATH
    source, data = load_entry_png()
    width, height = check_gate(data)
    write_atomically(output_path, data)
    with open(output_path, "rb") as handle:
        if handle.read() != data:
            raise SystemExit("written %s does not match the source PNG" % output_path)
    print(
        "wrote %s (%dx%d PNG, %d bytes) from %s"
        % (output_path, width, height, len(data), source)
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
