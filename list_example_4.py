
list_one = [ [1,2,3] , [4,5,6] , [7,8,9] ]
# convert the list to one single flattened list
print("list_one :: ", list_one)

flattened_list  = [ number for row in list_one for number in row ]
print("flattened_list :: ", flattened_list)

even_numbers_list = [number for row in list_one for number in row if number % 2 ==0]
odd_numbers_list = [number for row in list_one for number in row if number % 2 != 0]
print("even_numbers_list :: ", even_numbers_list)
print("odd_numbers_list :: ", odd_numbers_list)