#---------------------list----------------------------------
#
# list1 = [11,12,13,14,15]
# number = [11,12,13,14,15]
# list2 = ["Mahesh","Dada"]
#
# print(len(list1))
#
# second_po = list1[1]
# print(second_po)
# last_po = list1[-1]
# print(last_po)
#
# reverse_list = list1[::-1]
# print(reverse_list)
#
# rev = list(reversed(number))
# print(rev)
#
# list1.append(16)
# print(list1)
#
# list1.insert(3,17)
# print(list1)
#
# list1.sort()
# print(list1)


# -----------------------String-------------

# s = "interview"
# s2 = " NavaN"
#
# length_s2 = len(s2)
# print(length_s2)
#
# concat = s + s2
# print(concat)
#
# is_palindrome = s2 == s2[::-1]
# print(is_palindrome)
#
# # Searching, Indexing & Counting
# if "a" in s2:
#     print("Yes present")
# else:
#     print("Not present")
#
# position_of_a = s2.find("a")
# print(position_of_a)
#
# position_of_N = s2.index("N")
# print(position_of_N)
# counting_a = s2.count("a")
# print(counting_a)
#
# # Splitting, Joining & Cleanin
# s3 = " mahesh "
# # rstrip,lstrip,strip
# spliting = s3.rstrip()
# print(spliting)
#
# words = "apple,banana,chery"
# split_word = words.split(",")
# print(split_word)
#
# l = ["Python","is","fun"]
# joing_words = " ".join(l)
# print(joing_words)
#
# # Character Analysis & Transformations
# s4 = "Mahesh"
# check_upper = s4.isupper()
# print(check_upper)
#
# check_lower = s4.islower()
# print(check_lower)
#
# check_alphabetic = s4.isalpha()
# print(check_alphabetic)
#
# check_alphanumeric = s4.isalnum()
# print(check_alphanumeric)
#
# replace_old_new = s4.replace("Mahesh","Dada")
# print(replace_old_new)

# --------------------------------Dictionarires-----------------
#
# dict = { "apple" : 5,
#          "banana": 10,
#          "cherry" : 30
#          }
#
# for fruit in dict.keys():
#     print(fruit)
#
# for counts in dict.values():
#     print(counts)
#
# for f,c in dict.items():
#     # print(f"fruits : {f} --- counts : {c}")
#     print(f,c)


# if "apple" in dict:
#     print("Yes")
# else:
#     print("No")
#
# dict["sweet_apple"] = 10
# print(dict)
#
# del dict["sweet_apple"]
# print(dict)

# --------------------FIle handling------------------
# with open("random_file.txt","a") as f:
#     f.write("I am computer engineer\n")
#     f.write("My doughter name is Manasavi\n")

# with open("random_file.txt","r") as f:
#     print(f.read())

# with open("random_file.txt","r") as f:
#     print(f.readline())

# with open("random_file.txt","r") as f:
#     print(f.readlines())


# Best practice for looping through lines in Python:
# with open("random_file.txt", "r") as f:
#     for line in f:
#         print(line.strip())  # .strip() removes the trailing \n


# ------------------for loop-------------------
# for i in range(1,21):
#     if i%2 == 0:
#         print(i)


# s = "automation"
# # num = s.count("a")
# # print(num)
# count_of_a_letter = 0
# for i in s:
#     if i == "a":
#      count_of_a_letter = count_of_a_letter + 1
# print(count_of_a_letter)
#
# x = 7
#
# for i in range (1,11):
#     table_seven = x * i
#     print(table_seven)


# s = "automation"
# vowels = "aeiou"
# words = []
#
# for i in s:
#     if i in vowels:
#         print(words.append(i))
#
# print(words)


# for x in range(1,11):
#     for y in range(1,11):
#         print(x * y,end='\t')
#     print()

# number = [10, -5, 20, -12, 0, 30]
# positive_number = []
#
# for i in number:
#     if i > 0:
#         positive_number.append(i)
# print(positive_number)

# prices = {"apple":50 ,"banana" : 20,"cherry":100}
#
# for key,value in prices.items():
#     price_with_tax = value * 1.10
#     print(key,price_with_tax)

# word = "Python"
# reversedd_word = ''
# for i in word:
#     reversedd_word = i + reversedd_word
# print(reversedd_word)
# reversed_word = word[::-1]
# reversed_word = "".join(reversed(word))
# print(reversed_word)

# x = '*'
#
# for i in range (5,0,-1):
#     star = i * x
#     print(star)



# number = [1, 3, 5, 3, 7, 9, 1, 5]
#
# uni = []
# dup = []
#
# for i in number:
#     # Check if number appears more than once
#     if number.count(i) > 1:
#         if i not in dup:
#             dup.append(i)
#     else:
#         uni.append(i)

# Optional: Sort them if desired
# uni.sort()
# dup.sort()
#
# print("Unique elements:", uni)      # Output: [7, 9]
# print("Duplicate elements:", dup)  # Output: [1, 3, 5]


#-------------------Function---------------------------
# def area_of_reactangle(length,width):
#     result = length * width
#     print(result)
# area_of_reactangle(10,20)


# def check_even_odd(num):
#     if num%2== 0:
#         print("Even number")
#     else:
#         print("Odd number")
#
# check_even_odd(11)


# def find_max_number(a,b,c):
#      if a >= b and a >= c:
#          print("a is greater")
#      elif b >= a and b >= c:
#          print("b is greater")
#      else:
#          print("c is greater")
#
#
# find_max_number(30,40,10)



# def sum_of_all(*args):
#     total = sum(args)
#     print(total)
#
# sum_of_all(10,20,30)

# def student_info(**kwargs):
#     print(f"I am {kwargs.get('name')} from {kwargs.get('location')}.")
#
# student_info(name = "Mahesh",location = "Pune")




# ---------------------Pandas--------------------------------------
import io
import pandas as pd
import numpy as np
from pandasql import sqldf
#
# employees_csv = """id,first_name,last_name,age,status,salary
# 101,Aarav,Sharma,34,ACTIVE,75000
# 102,Priya,Patel,28,ACTIVE,58000
# 103,Rohan,Verma,42,INACTIVE,
# 104,Sneha,Kulkarni,31,ACTIVE,82000
# 105,Vikram,Singh,25,PENDING,45000
# 106,Neha,Joshi,38,ACTIVE,
# 107,Aniket,Deshmukh,45,ACTIVE,91000"""
#
# df = pd.read_csv(io.StringIO(employees_csv))

# filterd_df = df[(df["age"] > 30) & (df["status"] == "ACTIVE")]
# print(filterd_df)


# df["full_name"] = df["first_name"] + " " + df["last_name"]
# print(df)

# mydataset = {
#     "cars" : ["BMW","volvo","ford"],
#     "passings" : [4,5,np.nan]
# }
#
# myvar = pd.DataFrame(mydataset)
#
# # print(myvar.loc[[1,2]])
# #
# # print(pd.options.display.max_rows)
# # print(myvar.to_string())
#
# # print(myvar.info())
#
# # new_myvar= myvar.dropna()
# # print(new_myvar)
#
# # up_myvar = myvar.fillna({'passings' : 7},inplace=True)
# # print(up_myvar)
# print(myvar)



employee = {
    "emp_id" : [101,102,103,104,105],
    "name" : ["mahesh","sameer","Dada","Sandesh","Suresh"],
    "dept_id" : [1,2,3,4,5]
}

department = {
    "dept_id" : [1,2,3,4],
    "dept_name" : ["Hr","Dev","Qal","Maint"]
}

emp = pd.DataFrame(employee)
dept = pd.DataFrame(department)

print(pd.merge(left=emp,right=dept,on='dept_id',how='outer'))
print(sqldf("SELECT * FROM emp FULL OUTER JOIN dept ON emp.dept_id = dept.dept_id"))