d = {'banana': 'yellow', 'apple': 'red', 'grape': 'purple', 'kiwi': 'green'}
print("Original Dictionary:", d)
sorted_by_keys = dict(sorted(d.items()))
print("Sorted by Keys:", sorted_by_keys)
sorted_by_values = dict(sorted(d.items(), key=lambda item: item[1]))
print("Sorted by Values:", sorted_by_values)
