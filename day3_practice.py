# import time 
# import asyncio
# import requests




# async def function1():
#     image_url = "https://www.python.org/static/community_logos/python-logo-master-v3-TM.png"
#     response = requests.get(image_url) 
#     with open("python_logo.png",'wb') as f:
#         f.write(response.content)
#     print("func 1")
#     return "hello"

# async def function2():
#     await asyncio.sleep(1)
#     print("func 2")

# async def function3():
#     await asyncio.sleep(4)
#     print("func 3")

# async def main():
#     # task = asyncio.create_task(function1())
#     # await function1()
#     # await function2()
#     # await function3()

#     L = await asyncio.gather(function1(), function2(), function3())
#     print(L)

# asyncio.run(main())





# monkey patching
