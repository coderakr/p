import heapq
from collections import Counter

def huffman_encoding(text):
    frequency = Counter(text)

    heap = []
    codes = {}

    for char, freq in frequency.items():
        heapq.heappush(heap, (freq, char))
        codes[char] = ""

    while len(heap) > 1:
        f1, c1 = heapq.heappop(heap)
        f2, c2 = heapq.heappop(heap)

        for char in c1:
            codes[char] = "0" + codes[char]

        for char in c2:
            codes[char] = "1" + codes[char]

        heapq.heappush(heap, (f1 + f2, c1 + c2))

    for char in codes:
        codes[char] = codes[char] or '0'

    print("Huffman codes: ", codes)
    encoded =  "".join(codes[char] for char in text)
    print("Encoded String: ", encoded)

text = input("enter text: ")
huffman_encoding(text)