import re
text="a ab abb abbbbb"
pattern="ba*"
print(re.findall(pattern,text))
