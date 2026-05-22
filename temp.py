#dunder methods 
# class Employee:
#     name = "devi"

#     def __len__(self):
#         i=0
#         for c in self.name:
#             i+=1
#         return i
# e = Employee()
# print(e.name)
# print(len(e))


# class User:
#     def __init__(self, name):
#         self.name = name

# u = User("Devi")
# print(u.name)


# class User:
#     def __init__(self, name):
#         self.name = name

#     def __str__(self):
#         return f"User: {self.name}"

# u = User("Devi")
# print(u)

# class Playlist:
#     def __init__(self, songs):
#         self.songs = songs

#     def __len__(self):
#         return len(self.songs)

# p = Playlist(["a", "b", "c"])

# print(len(p))


# class Money:
#     def __init__(self, amount):
#         self.amount = amount

#     def __add__(self, other):
#         return Money(self.amount + other.amount)

#     def __str__(self):
#         return str(self.amount)

# m1 = Money(100)
# m2 = Money(50)

# print(m1 + m2)

# class Greeter:
#     def __call__(self):
#         print("Hello")

# g = Greeter()

# g()


# lst = [1, 2, 3, 4, 5]
# for i in lst:
#     print(i)
# #iterators and generators
# iterable = iter(lst)

# for i in iterable:
#     print(i)
# try:
#     print(next(iterable))
# except StopIteration:
#     print("the iterator is empty")

    #generators
# def square(n):
#     for i in range(n):
#         yield i ** 2
    
# square(3)

# context manager
# with open('file.txt',r) as f:
#     content = f.read()


# class HandleFile:
#     def __init__(self, filename,mode):
#         self.filename = filename
#         self.mode = mode
#     def __enter__(self):
#         self.file = open(self.filename,self.mode)
#         return self.file
#     def __exit__(self):
#         self.file.close()
    



# logging

# import logging

# logging.basicConfig(level=logging.WARNING,filename='test.log')

# logging.debug("This is a debug message")
# logging.info("This is an info message")
# logging.warning("This is a warning message")
# logging.error("This is an error message")
# logging.critical("This is a critical message")


import logging
logger = logging.getLogger("mytestlogger")
logger.setLevel(logging.DEBUG)
handler = logging.StreamHandler()
fomatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
handler.setFormatter(fomatter)
logger.addHandler(handler)
file_handler = logging.FileHandler("test.log")
file_handler.setFormatter(fomatter)
logger.addHandler(file_handler)

# logger.info("my name is devi")
# logger.debug("debugging my code")


def addition(a,b):
    logger.info(f"value of a is {a} and value of b is {b}")
    logger.info(f"we are doing addition of {a} and {b}")
    logger.info(f"it will return {a} + {b}")
    return a + b
addition(5,10)

