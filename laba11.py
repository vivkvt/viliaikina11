def count_frequencies(s):
    freq_dict = {}
    for char in s:
        freq_dict[char] = freq_dict.get(char, 0) + 1
    return freq_dict
s = "abracadabra"
n = len(s)
print(f"n = {n}")
print(count_frequencies(s))