# # # with open('file.txt', 'wt') as file:
# # #     file.write('Hello')
# # #     file.write('World')

# # # def fun():
# # #     b = 3
# # #     lam = lambda x: x * b
# # #     return lam
# # # b = 2
# # # lam = fun()
# # # result = [lam(i) for i in range(3)]
# # # print(result)  # Output: [0, 2, 4]




# # #     def func2():
# # #         nonlocal n
# # #         n = a + 2
# # #     return func1, func2
# # # f1, f2 = func(3)
# # # f1()  # Output: n= 3
# # # f2()  # n is now modified to 5
# # # f1()  # Output: n= 5

# # # l = [1, 3, 5]
# # # li = iter(l)
# # # print(3 in li)  # Output: True
# # # print(3 in li)   # Output: False

# # # print(~(-3))

# # # class Spam(object):
# # #     num_instances = 0

# # #     def count(self):
# # #         self.num_instances += 1
# # #     def __init__(self):
# # #         self.count()
# # # class Sub(Spam):
# # #     num_instances = 0

# # # sub = Sub()
# # # print(sub.num_instances, Spam.num_instances)  # Output: 0

# # # from datetime import datetime, timedelta
# # # date1 = datetime(2023, 6, 19)
# # # date2 = datetime.strftime(date1, '%b %d, %A')
# # # print(date2)  # Output: Jun 19, Monday


# # # def reg(func):
# # #     print('runing register')
# # # @reg
# # # def f1():
# # #     print('f1')
# # # print('runing main')


# # # from collections import Counter
# # # c = Counter(['eggs', 'ham'])
# # # print(c['bacon'])


# # class AException(Exception):
# #     def __str__(self):
# #         return 'Catch A Exception'
# # class BException(Exception):
# #     def __str__(self):
# #         return 'Catch B Exception'
# # try:
# #     try:
# #         raise BException()
# #     except AException:
# #         raise
# # except Exception as exc:
# #     print(str(exc))

# # class Foo:
# #     @property
# #     def x(self):
# #         return 10
# #     def get_y(self):
# #         return self.__y
# #     def set_y(self, value):
# #         self.__y = min(value, 20)
# #     y = property(get_y, set_y)

# # foo = Foo()
# # foo.y = 30
# # b = foo.y-foo.x
# # print(b)  # Output: 10


# class test(object):
#     def process_data(self, data=[]):
#         data.sort()
#         data.append('end')
#         return data
# test1 = test()
# print(test1.process_data())
# print(test1.process_data())
# test2 = test()
# print(test2.process_data(data=['name:123', 'age:34']))
# print(test2.process_data())


# hex(0x123)
# data = [[1,2,3], [4,5,6], [7,8,9]]
# result = [data[row][2] for row in range(3)]
# print(result)  # Output: [3, 6, 9]


# import re
# sentence = 'we are humans'
# matched = re.match(r'(.*)(.*)(.*)', sentence)
# print(matched.groups())  # Output: ('we ', 'are ', 'humans')

# import itertools
# num_list = [2, 4, 5, 7, 8]
# result_iter = itertools.dropwhile(lambda x: x%2==0, num_list)
# result = list(result_iter)
# print(result)  # Output: [5, 7, 8]

# a = (i for i in range(3))
# res1 = []
# res2 = []
# for x1 in a:
#     res1.append(x1)
# for x2 in a:
#     res2.append(x2)
# print(f'res1 = {res1}, res2 = {res2}')

# nums = [4,1,3,2]
# rev = reversed(nums)
# print(sorted(rev), sorted(rev))

# s = 'www. vvv.xxx .xxx.cn'
# str_split = [i.lstrip() for i in s.strip().split('.')[:-1]]
# print(str_split)  # Output: ['www', 'vvv', 'xxx']

class num:
    def __init__(self, x):
        self.x = x
    def __sub__(self, other):
        if self.x >= other.x:
            return num(self.x - other.x)
        return num(other.x - self.x)

# a = num(1)
# b = num(3)
# c = a - b
# print(c.x)  # Output: 5

# t = (1, '2', (3,4), [30,40])
# # t[0] += 1
# # t[2] += (50, 60)
# # t[1] += '2'
# t[3] += [50, 60]
# print(t)  # Output: (1, '2', (3, 4), [30, 40])

# class A:
#     x = 0
#     def func(self):
#         print(self.x)
# a = A()
# a.x = 0
# a.func(a)



print([0, 1, 2, 3, 4])  # Output: [5, 4, 3, 2, 1, 0]
print(range(0, 5))

def foo(x):
    x[0] = ['def']
    x[1] = ['abc']
    return id(x)
q = ['abc', 'def']
print(id(q)==foo(q))  # Output: True
print(q)  # Output: [['def'], ['abc']]

letters = ['a', 'b']

letters.extend(letters)
letters.extend(letters)
print(''.join(letters))  # Output: abababababababab

print(''.join(letters)*3)
print(''.join(letters*3))  # Output: a.b.a.b.a.b.a.b.a.b.a.b.a.b.a.b

import re
sentence = 'we are humans'
matched = re.match(r'(.*)(.*)(.*)', sentence)
print(matched.groups())  # Output: ('we ', 'are ', 'humans')