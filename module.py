# import math
# print(math.sqrt(8))
# print(math.factorial(8))
# print(math.pi)
# print(math.gcd(2))

# from math import pi,sqrt,factorial
# print(pi)
# print(sqrt(64))
# print(factorial(8))


# import random
# print(random.randint(1,99))
# print(random.choice(['A','B','C','D','E']))

# import datetime
# now=datetime.datetime.now()
# print("DATE AND TIME:",now)
# print(now.year)
# print(now.date)

# import os
# print(os.getcwd())
# print(os.listdir())


# import sys
# print(sys.version)
# print(sys.platform)


# import time
# print(time.time())
# print(time.ctime())
# print(time.sleep(3))


# import statistics
# data=[10,20,30,40,50,60]
# print(statistics.mean(data))
# print(statistics.mode(data))
# print(statistics.median(data))


# import json
# d={"name":"sima","age": 19}
# json_data=json.dumps(d)
# print(json_data)

# import json

# data='{"name":"sima","age":19,"city":"surendnagar"}'
# json_data=json.loads(data)
# print(json_data)


import hashlib
text='hello world'
# hash=hashlib.md5(text.encode())
hash=hashlib.sha1(text.encode())
h=hashlib.sha256(text.encode())
ha=hashlib.sha512(text.encode())

print(hash.hexdigest())
print(h)
print(ha)