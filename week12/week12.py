# def combine_lists(list1, list2):
#     combined = list1 + list2
#     print(combined)
#
# a = [1,2,3,4,5]
# b = ["red", "yellow", "green"]
# combine_lists(a,b)
#
# def print_common_elements(list1, list2):
#     for elem in list1:
#         if elem in list2:
#             print(elem)
#
# a = [1,2,3,4,5]
# b = [4, 5, 6, 7, 8]
# print_common_elements(a, b)

# def check_palindrom(a_list):
#     reversed_list = []
#     for elem in list:
#         reversed_list.insert(0,elem)
#     if reversed_list == a_list:
#         print("Palindrom")
#     else:
#         print("Not Palindrom")
#
# list = [1,2,3,2,1]
# b = [4,5,6]
# check_palindrom(list)
# check_palindrom(b)

# def second_largest(arr):
#     largest = max(arr)
#     second = None
#     for elem in arr:
#         if elem != largest:
#             if second == None or elem > second:
#                 second = elem
#     return second
#
# a = [18,3,8,18,2]
# print(second_largest(a))

# def filter_range(list):
#     for elem in list:
#         if elem < 10:
#             list.remove(elem)
#         elif elem > 50:
#             list.remove(elem)
#     return list
#
# a = [500,25,10,50,81,12,23]
# print(filter_range(a))

##SINAV SORULARI##

# def interleaveStrings(str1, str2):
#     result = ""
#     for i in range(len(str1)):
#         result += str1[i] + str2[i]
#     return result
#
# print(interleaveStrings("ABC", "123"))

# def factorial(n):
#     result = 1
#     for i in range(1,n+1):
#         result *= i
#     return result
#
# def is_Strong(n):
#     total = 0
#     for digit in str(n):
#         total = total + factorial(int(digit))
#         if total == n:
#             return True
#         else:
#             return False
#
# print(is_Strong(145))

# list = []
# total_score = 0
# passed_count = 0
# failed_count = 0
#
# for a in range(100):
#     a = int(input("Enter a number: "))
#     list.append(a)
#     if a > 100:
#         list.remove(a)
#     elif a == -1:
#         list.remove(a)
#         break
#
# for elem in list:
#     total_score += elem
# Average = total_score / len(list)
#
# for elem in list:
#     if elem >= 60:
#         passed_count += 1
#     else:
#         failed_count += 1
#
# print("Passed: " , passed_count)
# print("Failed: " , failed_count)
# print("Average: " , Average)




