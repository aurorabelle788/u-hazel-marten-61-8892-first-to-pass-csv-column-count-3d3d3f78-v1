import os


def solve(data):
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()
    out = []
    append = out.append
    numbers = [b"%d\n" % i for i in range(128)]
    for line in lines:
        # Splitting at double-quotes: even pieces lie outside quotes.
        # A doubled quote inside quotes yields an empty even piece and
        # leaves the following piece odd (inside), exactly as the
        # scanner's consume-both rule does; quote-run parity matches
        # the scanner state after any run. Only ASCII comma/quote/LF
        # matter, and UTF-8 multibyte bytes never equal them.
        if 34 not in line:
            fields = line.count(44) + 1
        else:
            fields = 1
            for piece in line.split(b'"')[::2]:
                fields += piece.count(44)
        append(numbers[fields] if fields < 128 else b"%d\n" % fields)
    return b"".join(out)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [f for f in os.listdir(in_dir) if f.endswith(".in")][0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as fh:
        fh.write(solve(data))


if __name__ == "__main__":
    main()
