from pathlib import Path
import hashlib
import struct


def read_in_chunks(path, size):
    with open(path, "rb") as f:
        while True:
            chunk = f.read(size)
            if chunk == b"":
                break
            yield chunk


def sha256_of_file(path):
    hasher = hashlib.sha256()

    for chunk in read_in_chunks(path, 4096):
        hasher.update(chunk)

    return hasher.hexdigest()


def copy_file(src, dst):
    with open(src, "rb") as fin, open(dst, "wb") as fout:
        for chunk in read_in_chunks(src, 4096):
            fout.write(chunk)


def pack_ints(path, values):
    fmt = f"<{len(values)}I"

    with open(path, "wb") as f:
        f.write(struct.pack(fmt, *values))


def unpack_ints(path):
    with open(path, "rb") as f:
        data = f.read()

    count = len(data) // 4
    fmt = f"<{count}I"

    return list(struct.unpack(fmt, data))


def main():
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)

    # Part 1: Create bytes.bin
    binary_file = output_dir / "bytes.bin"

    with open(binary_file, "wb") as f:
        f.write(bytes(range(256)))

    print("Size:", binary_file.stat().st_size)

    # Part 2: Chunk lengths
    chunk_lengths = [
        len(chunk)
        for chunk in read_in_chunks(binary_file, 100)
    ]
    print("Chunks of 100:", chunk_lengths)

    # Part 3: First 4 bytes as hex
    with open(binary_file, "rb") as f:
        first4 = f.read(4)

    print("First 4 bytes (hex):", first4.hex())

    # Part 4: SHA-256
    file_hash = sha256_of_file(binary_file)
    print("SHA-256:", file_hash)

    # Part 5: Copy file
    copy_path = output_dir / "bytes_copy.bin"
    copy_file(binary_file, copy_path)

    same_hash = (
        sha256_of_file(binary_file)
        == sha256_of_file(copy_path)
    )

    print("Copy identical:", same_hash)

    # Part 6: struct packing/unpacking
    ints_file = output_dir / "ints.bin"
    values = [1, 256, 65535]

    pack_ints(ints_file, values)

    with open(ints_file, "rb") as f:
        raw_bytes = f.read()

    print("Packed bytes:", raw_bytes)
    print("Unpacked:", unpack_ints(ints_file))


if __name__ == "__main__":
    main()