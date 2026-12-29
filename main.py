import sys

def swap_case(data: bytes) -> bytes:
    out = bytearray(data)
    for i, b in enumerate(out):
        if 65 <= b <= 90:
            out[i] = b + 32
        elif 97 <= b <= 122:
            out[i] = b - 32
    return bytes(out)

def main() -> None:
    data = open(sys.argv[1], 'rb').read() if len(sys.argv) > 1 else sys.stdin.buffer.read()
    sys.stdout.buffer.write(swap_case(data))

if __name__ == '__main__':
    main()
