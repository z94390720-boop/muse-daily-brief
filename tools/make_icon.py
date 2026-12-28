"""生成主屏幕图标（纯 Python，无需额外依赖）：python tools/make_icon.py"""
import struct
import zlib
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "static"


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def draw(size: int) -> bytes:
    top, bottom = (99, 102, 241), (147, 51, 234)
    s = size / 512
    paper = (int(120 * s), int(104 * s), int(392 * s), int(408 * s))  # x0, y0, x1, y1
    radius = 28 * s
    bars = [  # (y0, y1, x1, color)
        (150, 186, 360, (79, 70, 229)),
        (222, 240, 360, (203, 213, 225)),
        (262, 280, 360, (203, 213, 225)),
        (302, 320, 330, (203, 213, 225)),
        (342, 360, 280, (203, 213, 225)),
    ]
    rows = []
    for y in range(size):
        row = bytearray([0])
        for x in range(size):
            c = lerp(top, bottom, (x + y) / (2 * size))
            x0, y0, x1, y1 = paper
            if x0 <= x < x1 and y0 <= y < y1:
                cx = min(max(x, x0 + radius), x1 - radius)
                cy = min(max(y, y0 + radius), y1 - radius)
                if (x - cx) ** 2 + (y - cy) ** 2 <= radius ** 2:
                    c = (255, 255, 255)
                    for by0, by1, bx1, bc in bars:
                        if by0 * s <= y < by1 * s and 152 * s <= x < bx1 * s:
                            c = bc
            row += bytes(c)
        rows.append(bytes(row))
    raw = zlib.compress(b"".join(rows), 9)

    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", raw) + chunk(b"IEND", b""))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for name, size in (("apple-touch-icon.png", 180), ("icon-192.png", 192), ("icon-512.png", 512)):
        (OUT / name).write_bytes(draw(size))
        print("wrote", name)
