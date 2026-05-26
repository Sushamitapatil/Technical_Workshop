def isValid(exp):
    stk = []
    tab = {')':'(', '}':'{', ']':'['}
    for ch in exp:
        if ch in tab:
            popped = stk.pop() if stk else '#'
            if popped != tab[ch]: return False
        else: stk.append(ch)
    return not stk

print(isValid("()"))
print(isValid("()[]{}"))    
print(isValid("(]"))
print(isValid("([)]"))
print(isValid("{[]}"))