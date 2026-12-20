import os

CNT = [str(i).encode() for i in range(128)]


def encode(data):
    n = len(data)
    if n == 0:
        return b""
    if n > 4096:
        m = n // 2
        if (
            data[:512] == data[0:1] * 512
            and data[m:m + 512] == data[m:m + 1] * 512
            and data[-512:] == data[-1:] * 512
        ):
            if data == data[0:1] * n:
                return data[:1] + str(n).encode()
            # Very long runs throughout: extract runs at C speed instead
            # of walking every letter in Python.
            import re

            runs = re.findall(
                rb"a+|b+|c+|d+|e+|f+|g+|h+|i+|j+|k+|l+|m+"
                rb"|n+|o+|p+|q+|r+|s+|t+|u+|v+|w+|x+|y+|z+",
                data,
            )
            cnt_t = CNT
            return b"".join(
                r[:1] + (cnt_t[n] if (n := len(r)) < 128 else str(n).encode())
                for r in runs
            )
    out = bytearray()
    ap = out.append
    ex = out.extend
    cnt_t = CNT
    prev = data[0]
    cnt = 1
    for c in data[1:]:
        if c == prev:
            cnt += 1
        else:
            ap(prev)
            if cnt < 10:
                ap(48 + cnt)
            elif cnt < 128:
                ex(cnt_t[cnt])
            else:
                ex(str(cnt).encode())
            prev = c
            cnt = 1
    ap(prev)
    if cnt < 10:
        ap(48 + cnt)
    elif cnt < 128:
        ex(cnt_t[cnt])
    else:
        ex(str(cnt).encode())
    return bytes(out)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
        if name is None:
            name = entry
    if name is None:
        return
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    data = data.rstrip(b"\r\n")
    result = encode(data)
    stem = name[:-3] if name.endswith(".in") else name
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "wb") as f:
        f.write(result)
        f.write(b"\n")


if __name__ == "__main__":
    main()
