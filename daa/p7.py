# Write a program to implement Huffman Encoding using a greedy strategy.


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
        codes[char] = codes[char] or "0"

    print("Huffman Codes:", codes)

    encoded = "".join(codes[char] for char in text)
    print("Encoded String:", encoded)


text = input("Enter a string: ")
huffman_encoding(text)




# import heapq
# from collections import Counter

# class Node:
#     def __init__(self, char, freq):
#         self.char = char
#         self.freq = freq
#         self.left = None
#         self.right = None

#     def __lt__(self, other):
#         return self.freq < other.freq


# def generate_codes(node, code, codes):
#     if node is None:
#         return

#     if node.char is not None:
#         codes[node.char] = code or "0"
#         return

#     generate_codes(node.left, code + "0", codes)
#     generate_codes(node.right, code + "1", codes)


# def huffman_encoding(text):
#     # Calculate character frequencies
#     frequency = Counter(text)

#     # Create a min heap
#     heap = []

#     for char, freq in frequency.items():
#         heapq.heappush(heap, Node(char, freq))

#     # Construct Huffman Tree
#     while len(heap) > 1:
#         left = heapq.heappop(heap)
#         right = heapq.heappop(heap)

#         merged = Node(None, left.freq + right.freq)
#         merged.left = left
#         merged.right = right

#         heapq.heappush(heap, merged)

#     # Generate Huffman codes
#     codes = {}
#     generate_codes(heap[0], "", codes)

#     print("Character\tFrequency\tCode")

#     for char in codes:
#         print(char, frequency[char], codes[char], sep="\t\t")

#     # Encode the original text
#     encoded = "".join(codes[char] for char in text)

#     print("Encoded String:", encoded)


# text = input("Enter a string: ")

# if text:
#     huffman_encoding(text)
# else:
#     print("Empty string")


# Enter a string: aaaabbc

# Character       Frequency       Code
# c               1               00
# b               2               01
# a               4               1

# Encoded String: 1111010100