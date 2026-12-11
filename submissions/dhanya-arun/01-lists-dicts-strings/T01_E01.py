# T01-E01 - Lists: max, min, sum, sorting and stepping
#
# Given the list `numbers`, write a function `list_stats(nums)` that returns a dictionary with the keys `max`, `min`, `total`, `average`, `descending` (a new list sorted from largest to smallest) and `every_second` (elements at index 0, 2, 4, ...). Then print the results exactly as shown. Do not change the original list.

def list_stats(nums):
    
    list1= sorted(nums,reverse=True)
    max_list= list1[0]
    min_list= list1[-1]

    total=0
    for i in list1:
        total= total+ i

    average= total/len(list1)
    print(nums)

    dict1={
        "Max": max_list,
        "Min": min_list,
        "Total":total,
        "Average":f"{average:.2f}",
        "Descending":list1,
        "Every second":nums[0::2]
    }
    return dict1

def main():
    numbers = [14, 3, 9, 27, 8, 21, 5, 18]
    dict1= list_stats(numbers)
    print(dict1.items())

if __name__ == '__main__':
    main()