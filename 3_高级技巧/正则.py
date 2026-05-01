import re
from re import match

a = re.match("^[a-zA-Z0-9_-]+@[a-zA-Z0-9_-]+(\.[a-zA-Z0-9_-]+)+$", "")
b = re.findall("123", "1123")
c = re.search("123", "123123")
d = re.match("123", "123123")