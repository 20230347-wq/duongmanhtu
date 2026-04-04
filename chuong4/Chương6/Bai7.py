_list = ['abc', 'xyz', 'abc', '12', 'ii', '12', '5a']
_new = [x for x in _list if _list.count(x) == 1]
print(_new) # Kết quả: ['xyz', 'ii', '5a']
_list = ['abc', 'xyz', 'abc', '12', 'ii', '12', '5a']
_new = list(dict.fromkeys(_list))
print(_new) # Kết quả: ['abc', 'xyz', '12', 'ii', '5a']