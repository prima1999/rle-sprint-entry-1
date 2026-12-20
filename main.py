import os
from itertools import groupby

# Decimal counts as bytes, precomputed for every short run length.
CNT = [str(i).encode() for i in range(65)]


def encode_grouped(data):
    out = bytearray()
    append = out.append
    for c, g in groupby(data):
        append(c)
        n = len(list(g))
        out += CNT[n] if n < 65 else str(n).encode()
    return out


def encode_sliced(data):
    # Imported lazily: only single-run-dominated lines pay for re.
    import re

    pat = re.compile(rb"(?P<c>[a-z])1(?:(?P=c)1)+")
    out = bytearray(2 * len(data))
    out[::2] = data
    out[1::2] = b"1" * len(data)

    def rep(m):
        n = len(m[0]) // 2
        return m[1] + CNT[n] if n < 65 else m[1] + str(n).encode()

    return pat.sub(rep, bytes(out))


def choose(data):
    # Sample the head of a long line: mostly single-letter runs
    # favour the slice path, anything else favours groupby.
    if len(data) > 20000:
        runs = 0
        multi = 0
        for _c, g in groupby(data[:8192]):
            runs += 1
            if len(list(g)) > 1:
                multi += 1
        if runs > 100 and multi * 4 < runs:
            return encode_sliced(data)
    return encode_grouped(data)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = next(n for n in os.listdir(in_dir) if n.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read().rstrip(b"\r\n")
    encoded = choose(data) if data else b""
    with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as f:
        f.write(encoded)


if __name__ == "__main__":
    main()
