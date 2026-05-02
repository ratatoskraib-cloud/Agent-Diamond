from functions.write_file import write_file

print('Result for "lorem.txt":' + write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))

print('Result for "pkg":' + write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))

print('Result for "tmp":' + write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))