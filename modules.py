# import math
# print(math.sqrt(100))
# print(math.pi)
# print(math.factorial(5))
# print(math.gcd(140))

# import random
# print(random.randint(10,20))
# print(random.choice(['A','B','C','D']))

# import math
# print(math.factorial(10))
# print(math.sqrt(50))
# print(math.pi)
# print(math.gcd(15))
# print(math.asin(0.1))
# print(math.asinh(12))
# print(math.ceil(12))
# print(math.tan(15))
# print(math.cos(-23))
# print(math.cosh(-12))
# print(math.acosh(56))
# print(math.floor(34))
# print(math.atan(15))


# import random
# print(random.randint(10,24))
# print(random.random())
# print(random.choice(['a','b','c','d','e','f']))
# print(random.choices(['a','b','c']))
# a=random.randbytes(15)
# print("byte
# print(random.gauss(25))s:",a)

# import datetime
# date=datetime.datetime.now()
# print("DATE:",date)
# print("YEAR:",date.year)

# import datetime
# date=datetime.datetime.now()
# print("DATE:",date)
# print("YEAR:",date.year)



# import os
# print(os.getcwd)
# print(os.listdir)

# import os
# print(os.getcwd)
# print(os.listdir)
# print(os.access)
# print(os.add_dll_directory)

# import sys
# print(sys.version)
# print(sys.platform)
# import sys
# print(sys.version)
# print(sys.platform)
# print(sys.abi_info)
# print(sys.api_version)
# print(sys.argv)
# print(sys.base_exec_prefix)


# import time
# print(time.time())
# print(time.ctime())
# print(time.sleep(3))
# import time
# print(time.time())
# print(time.ctime())
# print(time.sleep(4))



# import statistics
# d=[10,20,30,40]
# print(statistics.mode(d))
# print(statistics.median(d))
# print(statistics.mean(d))
# import statistics
# d=[10,20,30,40,45,70]
# print(statistics.mode(d))
# print(statistics.median(d))
# print(statistics.mean(d))

# import json
# d='{"name" : "sima","age":19,"city":"surendnagar"}'
# # json_data=json.dumps(d)
# json_data=json.loads(d)
# print("json data:",json_data)

import itertools
for i in itertools.count(1):
    if i > 8:
        print(i)
        break
       
# import hashlib
# text="hello"
# hash=hashlib.md5(text.encode())
# print(hash.hexdigest())
# print(hash)
# import hashlib
# text="hello"
# hash=hashlib.sha224(text.encode())
# print(hash.hexdigest())
# print(hash)

# import hashlib
# text='hello world..'
# result=hashlib.sha256(text.encode())
# text1=hashlib.sha512(text.encode())
# print(text1.hexdigest())
# print(result.hexdigest())
# # print(result)

# import hashlib
# text= 'hello'
# result = hashlib.sha256(text.encode())
# text1 = hashlib.sha512(text.encode())
# text2 = hashlib.sha224(text.encode())
# text3 = hashlib.sha1(text.encode())
# text4 = hashlib.sha3_224(text.encode())
# text5 = hashlib.sha3_256(text.encode())
# text6 = hashlib.sha3_384(text.encode())
# print(text6.hexdigest())
# print(text5.hexdigest())
# print(text4.hexdigest())
# print(text3.hexdigest())
# print(text2.hexdigest())
# print(text1.hexdigest())
# print(result.hexdigest())