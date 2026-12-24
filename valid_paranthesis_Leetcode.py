def valid(s):
    a = []
    match = {')':'(','}':'{',']':'['}
    for char in s:
        if char in match.values():
            a.append(char)
        elif char in match:
            if a and a[-1] == match[char]:
                a.pop()
            else:
                return False
    return len(a) == 0            
