
import heapq

class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None


def huffman_encoding(chars, freq):
    heap = []
    counter = 0

    # Create Min Heap
    for char, frequency in zip(chars, freq):
        node = Node(char, frequency)
        heapq.heappush(heap, (frequency, counter, node))
        counter += 1

    # Build Huffman Tree
    while len(heap) > 1:
        f1, _, left = heapq.heappop(heap)
        f2, _, right = heapq.heappop(heap)

        parent = Node(None, f1 + f2)
        parent.left = left
        parent.right = right

        heapq.heappush(heap, (parent.freq, counter, parent))
        counter += 1

    codes = {}

    # Generate Huffman Codes
    def generate_codes(root, code):
        if root is None:
            return

        if root.char is not None:
            codes[root.char] = code if code else "0"
            return

        generate_codes(root.left, code + "0")
        generate_codes(root.right, code + "1")

    if heap:
        root = heap[0][2]
        generate_codes(root, "")

        print("\nHuffman Codes:")
        for ch, code in codes.items():
            print(ch, ":", code)

        return codes, root

    return codes, None


# Decoding Function
def decode(root, encoded_bits):
    result = ""
    current = root

    for bit in encoded_bits:
        if bit == "0":
            current = current.left
        else:
            current = current.right

        if current.char is not None:
            result += current.char
            current = root

    return result


# Main Program
n = int(input("Enter number of characters: "))

chars = []
freq = []

for i in range(n):
    ch = input("Enter character: ")
    f = int(input("Enter frequency: "))

    chars.append(ch)
    freq.append(f)

codes, root = huffman_encoding(chars, freq)

if root is not None:

    # Encoding
    message = input("\nEnter message to encode: ")

    encoded_bits = ""
    for ch in message:
        if ch not in codes:
            print("Character not found in Huffman codes:", ch)
            break
        encoded_bits += codes[ch]
    else:
        # Decoding
        decoded_message = decode(root, encoded_bits)

        print("\nEncoding & Decoding Verification:")
        print("Sample Message :", message)
        print("Encoded Bits   :", encoded_bits)
        print("Decoded Message:", decoded_message)
