dictionary = {'banana': 'yellow', 'apple': 'red', 'cherry': 'dark red'}

by_keys = dict(sorted(dictionary.items()))
by_values = dict(sorted(dictionary.items(), key=lambda item: item[1]))

print("Original:", dictionary)
print("Sorted by keys:", by_keys)
print("Sorted by values:", by_values)
