import heapq
from collections import Counter


# ==========================
# HUFFMAN NODE
# ==========================

class HuffmanNode:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq


# ==========================
# READ FILE
# ==========================

def read_file(filepath):
    with open(filepath, "r", encoding="utf-8") as file:
        return file.read()


# ==========================
# CHARACTER FREQUENCY
# ==========================

def calculate_frequency(text):
    return Counter(text)


# ==========================
# BUILD HUFFMAN TREE
# ==========================

def build_huffman_tree(frequency):

    heap = []

    for char, freq in frequency.items():
        heapq.heappush(heap, HuffmanNode(char, freq))

    while len(heap) > 1:

        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        merged = HuffmanNode(None, left.freq + right.freq)

        merged.left = left
        merged.right = right

        heapq.heappush(heap, merged)

    return heap[0]


# ==========================
# GENERATE HUFFMAN CODES
# ==========================

def generate_codes(root):

    codes = {}

    def traverse(node, code):

        if node is None:
            return

        if node.char is not None:
            codes[node.char] = code if code else "0"
            return

        traverse(node.left, code + "0")
        traverse(node.right, code + "1")

    traverse(root, "")

    return codes


# ==========================
# COMPRESS TEXT
# ==========================

def compress_text(text, codes):

    compressed = ""

    for char in text:
        compressed += codes[char]

    return compressed


# ==========================
# SAVE COMPRESSED FILE
# ==========================

def save_compressed_file(data):

    path = "compressed_files/compressed.huff"

    with open(path, "w") as file:
        file.write(data)

    return path


# ==========================
# DECOMPRESS TEXT
# ==========================

def decompress_text(encoded_text, root):

    decoded = ""

    current = root

    for bit in encoded_text:

        if bit == "0":
            current = current.left
        else:
            current = current.right

        if current.char is not None:
            decoded += current.char
            current = root

    return decoded


# ==========================
# SAVE DECOMPRESSED FILE
# ==========================

def save_decompressed_file(text):

    path = "decompressed_files/decompressed.txt"

    with open(path, "w", encoding="utf-8") as file:
        file.write(text)

    return path


# ==========================
# SAVE FREQUENCY TABLE
# ==========================

def save_frequency_table(frequency):

    with open("outputs/frequency_table.txt", "w") as file:

        file.write("Character\tFrequency\n")
        file.write("-" * 30 + "\n")

        for char, freq in frequency.items():

            display = char

            if char == "\n":
                display = "\\n"

            elif char == " ":
                display = "[SPACE]"

            file.write(f"{display}\t{freq}\n")


# ==========================
# SAVE HUFFMAN CODES
# ==========================

def save_huffman_codes(codes):

    with open("outputs/huffman_codes.txt", "w") as file:

        file.write("Character\tCode\n")
        file.write("-" * 30 + "\n")

        for char, code in codes.items():

            display = char

            if char == "\n":
                display = "\\n"

            elif char == " ":
                display = "[SPACE]"

            file.write(f"{display}\t{code}\n")


# ==========================
# COMPRESSION REPORT
# ==========================

def generate_report(text, compressed_data):

    original_bits = len(text) * 8
    compressed_bits = len(compressed_data)

    ratio = compressed_bits / original_bits

    saved = (
        (original_bits - compressed_bits)
        / original_bits
    ) * 100

    report = f"""
==============================
COMPRESSION REPORT
==============================

Original Size     : {original_bits} bits

Compressed Size   : {compressed_bits} bits

Compression Ratio : {ratio:.2f}

Space Saved       : {saved:.2f}%
"""

    print(report)

    with open(
        "outputs/compression_report.txt",
        "w"
    ) as file:
        file.write(report)


# ==========================
# MAIN
# ==========================

def main():

    print("\n===================================")
    print("Dynamic File Compression Utility")
    print("===================================")

    input_file = "input_files/sample.txt"

    print("\nReading File...")
    text = read_file(input_file)

    print("Calculating Frequencies...")
    frequency = calculate_frequency(text)

    save_frequency_table(frequency)

    print("Building Huffman Tree...")
    root = build_huffman_tree(frequency)

    print("Generating Huffman Codes...")
    codes = generate_codes(root)

    save_huffman_codes(codes)

    print("\nGenerated Codes:")

    for char, code in codes.items():

        display = char

        if char == " ":
            display = "[SPACE]"

        elif char == "\n":
            display = "\\n"

        print(f"{display} -> {code}")

    print("\nCompressing File...")

    compressed_data = compress_text(text, codes)

    print(f"Original Bits : {len(text) * 8}")
    print(f"Encoded Bits  : {len(compressed_data)}")

    save_compressed_file(compressed_data)

    print("Compression Successful")

    print("\nDecompressing File...")

    decompressed_text = decompress_text(
        compressed_data,
        root
    )

    save_decompressed_file(decompressed_text)

    print("Decompression Successful")

    generate_report(
        text,
        compressed_data
    )

    print("\nProject Completed Successfully!")


if __name__ == "__main__":
    main()