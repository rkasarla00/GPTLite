with open("input.txt", "r", encoding = "utf-8") as o:
    text = o.read()

print("Length of dataset in characters: ", len(text))

#Gather a sorted list of unique characters (set) in input.txt
chars = sorted(list(set(text)))
vocab_size = len(chars)
#Print the unique characters
print("".join(chars))
#Print size of vocabulary
print(vocab_size)

#Establish encoding/decoding mapping for Toenizer
char_to_idx = {ch: i for i, ch in enumerate(chars)}
idx_to_char = {i: ch for i, ch in enumerate(chars)}
encode = lambda s: [char_to_idx[c] for c in s]
decode = lambda l: ''.join([idx_to_char[i] for i in l])

#Test encoder and decoder functions
print(encode("hi yo"))
print(decode(encode("hi yo")))