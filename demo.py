from model import Bank
b=Bank()
for row,arrival in [(0,0),(0,10),(1,20)]: print(b.request(row,arrival))
