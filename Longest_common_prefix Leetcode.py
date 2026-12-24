a = []
pre = []
while True:
    i = input("> ")
    if i == "":
        break
    a.append(i)

for chars in zip(*a):
    if len(set(chars)) == 1:
        pre.append(chars[0])
    else:
        break

result = "".join(pre)
print(result)
