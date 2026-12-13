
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

    for char, frequency in zip(chars, freq):
        node = Node(char, frequency)
        heapq.heappush(heap, (frequency, counter, node))
        counter += 1

    while len(heap) > 1:
        f1, _, left = heapq.heappop(heap)
        f2, _, right = heapq.heappop(heap)

        parent = Node(None, f1 + f2)
        parent.left = left
        parent.right = right

        heapq.heappush(heap, (parent.freq, counter, parent))
        counter += 1

    codes = {}

    def generate_codes(root, code):
        if root is None:
            return

        if root.char is not None:
            codes[root.char] = code if code else "0"
            return

        generate_codes(root.left, code + "0")
        generate_codes(root.right, code + "1")

    if heap:
        generate_codes(heap[0][2], "")

    return codes


n = int(input("Enter number of characters: "))

chars = []
freq = []

for i in range(n):
    ch = input("Enter character: ")
    f = int(input("Enter frequency: "))

    chars.append(ch)
    freq.append(f)

codes = huffman_encoding(chars, freq)

print("\nHuffman Codes:")

for ch, code in codes.items():
    print(ch, ":", code)
