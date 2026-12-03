from pathlib import Path
import hashlib
import struct


def read_in_chunks(path, size):
    with open(path, "rb") as f:
        while True:
            chunk = f.read(size)
            if not chunk:
                break
            yield chunk


def sha256_of_file(path):
    h = hashlib.sha256()

    for chunk in read_in_chunks(path, 8192):
        h.update(chunk)

    return h.hexdigest()


def copy_file(src, dst, chunk_size=8192):
    Path(dst).parent.mkdir(parents=True, exist_ok=True)

    with open(src, "rb") as fin, open(dst, "wb") as fout:
        while True:
            chunk = fin.read(chunk_size)
            if not chunk:
                break
            fout.write(chunk)


def pack_ints(path, values):
    with open(path, "wb") as f:
        for value in values:
            f.write(struct.pack("<I", value))


def unpack_ints(path):
    values = []

    with open(path, "rb") as f:
        while True:
            data = f.read(4)
            if not data:
                break
            values.append(struct.unpack("<I", data)[0])

    return values


def main():
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)

    bytes_file = output_dir / "bytes.bin"

    with open(bytes_file, "wb") as f:
        f.write(bytes(range(256)))

    print(f"Size: {bytes_file.stat().st_size}")

    chunk_lengths = [len(chunk) for chunk in read_in_chunks(bytes_file, 100)]
    print(f"Chunks of 100: {chunk_lengths}")

    with open(bytes_file, "rb") as f:
        first4 = f.read(4)

    print(f"First 4 bytes (hex): {first4.hex()}")

    file_hash = sha256_of_file(bytes_file)
    print(f"SHA-256: {file_hash}")

    copy_path = output_dir / "bytes_copy.bin"
    copy_file(bytes_file, copy_path)

    same = (
        sha256_of_file(bytes_file)
        == sha256_of_file(copy_path)
    )

    print(f"Copy identical: {same}")

    ints_file = output_dir / "ints.bin"
    values = [1, 256, 65535]

    pack_ints(ints_file, values)

    raw_bytes = ints_file.read_bytes()
    print(f"Packed bytes: {raw_bytes}")

    unpacked = unpack_ints(ints_file)
    print(f"Unpacked: {unpacked}")


if __name__ == "__main__":
    main()