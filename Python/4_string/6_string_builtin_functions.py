s = "Hello world"

print('ljust -', s.ljust(10,'$'))
print('rfind -', s.rfind('o'))
print('rindex -', s.rindex('o'))
print('rjust -', s.rjust(10,'$'))
print('rsplit - ', s.rsplit('o'))
print('lstrip -', "Hello".lstrip())
print('rstrip -', "Hello".rstrip())

print('isalnum')
print("hello","hello".isalnum())
print('he  o',"he  o".isalnum())
print('isalpha')
print("hello","hello".isalnum())
print("he123", "he123".isalnum())
print('isnumeric()')
print("12345","12345".isnumeric())
print("he123","he123".isnumeric())