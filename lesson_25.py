

# import codecs
#
# def delete_html_tags(html_file, result_file='cleaned.txt'):
#
#     with codecs.open(html_file, 'r', 'utf-8') as file:
#         html = file.read()
#
#     clean_text = ''
#     inside_tag = False
#
#     for char in html:
#         if char == '<':
#             inside_tag = True
#         elif char == '>':
#             inside_tag = False
#         elif not inside_tag:
#             clean_text += char
#
#     with codecs.open(result_file, 'w', 'utf-8') as file:
#         file.write(clean_text)
#
#
# delete_html_tags('draft.html')



######################################## Example ########################################


# import codecs
#
#
# def delete_html_tags(html_file: str, result_file: str = 'cleaned.txt') -> None:
#
#     with codecs.open(html_file, 'r', 'utf-8') as file:
#         html_code = file.read()
#
#     cleaned_text = []
#     # cleaned_text = ""
#     is_tag = False
#
#     for char in html_code:
#         if char == '<':
#             is_tag = True
#         elif char == '>':
#             is_tag = False
#         elif not is_tag:
#             cleaned_text.append(char)
#             # cleaned_text += char
#
#     cleaned_text = ''.join(cleaned_text)
#     # cleaned_text = '\n'.join(line.lstrip() for line in cleaned_text.splitlines() if line.strip())
#
#     with codecs.open(result_file, 'w', 'utf-8') as file:
#         file.write(cleaned_text)
#
#
# delete_html_tags('draft.html', 'cleaned.txt')


# import codecs
# import re
#
#
# def delete_html_tags(html_file, result_file='cleaned.txt'):
#     with codecs.open(html_file, 'r', 'utf-8') as file:
#         html = file.read()
#
#     clean_text = re.sub(r'<[^>]+>', '', html)
#
#     cleaned_lines = [line for line in clean_text.splitlines() if line.strip()]
#     clean_text_no_empty_lines = '\n'.join(cleaned_lines)
#
#     with codecs.open(result_file, 'w', 'utf-8') as file:
#         file.write(clean_text_no_empty_lines)
#
#     print(f"HTML-теги та пусті рядки видалено. Текст збережено в '{result_file}'.")
#
#
# delete_html_tags("draft.html")


# from bs4 import BeautifulSoup
# import codecs
#
#
# def delete_html_tags(html_file, result_file='cleaned.txt'):
#
#     with codecs.open(html_file, 'r', 'utf-8') as file:
#         soup = BeautifulSoup(file, 'html.parser')
#         text = soup.get_text(separator=' ').strip()
#
#     with open(result_file, 'w', encoding='utf-8') as result:
#         for line in text.split('\n'):
#             cleaned_line = line.strip()
#             if cleaned_line:
#                 result.write(cleaned_line + '\n')
#
#
# delete_html_tags("draft.html", "cleaned.txt")











# class Cat:
#     arms_num = 4
#
#     def __new__(cls, *args, **kwargs):
#         pass
#
#     def __init__(self, name, age, color, sound):  # метод додавання атрибутів у екземпляр класу
#         self.name = name
#         self.age = age
#         self.color = color
#         self.sound = sound
#
#     @staticmethod
#     def cat_sound(sound):
#         return "Cat said " + sound
#
#     def cat_sound(self):
#         return "Cat said " + self.sound
#
#     def __repr__(self):
#         return f"This is {self.name}"
#
#     def __str__(self):
#         return f"This is a cat, it's name {self.name}, it's age {self.age}"
#
#
# cat_1 = Cat("Barsik", 5, "black", "Hello")
# cat_2 = Cat("Tom", 3, "white", "Meow")
# cat_list = [cat_1, cat_2]
#
# print(cat_1.cat_sound(cat_1.sound))

# print(cat_sound())
# print(cat_list)
# print(Cat.cat_sound())
#
# print(Cat.name)
# print(Cat.age)


from datetime import date
from pyexpat.errors import messages

# class Person(object):
#
#     # Дозволяє обчислити дані, і повернути новий екземпляр класу, з цими даними
#     @classmethod
#     def from_birth_year(cls, name, year):
#         return Person(name, date.today().year - year)
#
#     def __new__(cls, *args, **kwargs):
#         pass
#
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     # Метод, який не пов'язаний зі змінними ні цього класу, ні його екземплярів
#     @staticmethod
#     def is_adult(age):
#         return age > 18
#     # Метод, який не пов'язаний зі змінними ні цього класу, ні його екземплярів
#
#     # def is_adult(self):
#     #     return self.age > 18
#
#
# person1 = Person('Michael', 16)
# person2 = Person.from_birth_year('John', 1996)
# person3 = person2.from_birth_year('mayank3', 2000)
# #
# print(person1.age)
# print(person1.is_adult(person1.age))
#
# print(person2.age)
# print(person3.age)





# MRO – (Method Resolution Order)


# class D:
#
#     def print_smile(self):
#         print (":P)")
#
#
# class A(D):
#     pass
#
#
# class B:
#
#     def print_smile(self):
#         print(":(")
#
#     def __str__(self):
#         return "B str"
#
#
# class C(A, B):
#     pass
#
# my_var = C()
# # my_var.print_smile() # Пошук атрибутів у класах батьках, завжди йде зліва направо, і знизу вгору
# print(my_var)
# print(C.mro())
# print(C.__mro__)




########################################### Exception ###############################################


# my_list = []
#
#
# try:
#     num = 8 / 0
#     # print(my_list[1])
# # except ZeroDivisionError:
# #     print("ZeroDivisionError")
# # except ArithmeticError:
# #     print("ArithmeticError")
# except IndexError:
#     print("IndexError")
# # except Exception as e:
# #     print("error", e)
#
#
# print("end")


# class UserException(Exception):
#
#     def __init__(self, message, x):
#         super().__init__()
#         self.message = message
#         self.x = x
#
#
#     def get_exception_message(self):
#         return self.message
#
#
# def positive(num):
#     if num < 0:
#         raise UserEзжʼ
#        xception("Error positive(): negative value", num)
#     return num
#
# try:
#     print(positive(-1))
# except UserException as e:
#     print(e.message)
#     print(e.x)




my_list = []


try:
    # num = 8 / 0
    print(my_list[1])
except ZeroDivisionError:
    print("ZeroDivisionError")
else:
    print("else")
finally:
    print("finally")



print("end")








