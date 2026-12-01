def count_frequencies(s):
    freq_dict = {}
    for char in s:
        freq_dict[char] = freq_dict.get(char, 0) + 1
    return freq_dict
s = "abracadabra"
n = len(s)
print(f"n = {n}")
print(count_frequencies(s))
#через dict мы проходим по строке один раз(цикл выполняется n раз). На каждом действии обращаемся к словарю. Операции поиска и вставки в словарь занимают О(1), n * О(1) = О(n)
#через s.count внешний цикл делает n итераций. Внутри каждой итерации вызывается s.count(ch), который каждый раз заново проходит по всей строке. n * O(n) = O(n^2)
#для строки s = "abracadabra" длина n = len(s) = 11
#результат работы функции: {'a': 5, 'b': 2, 'r': 2, 'c': 1, 'd': 1}