def list_stats(nums):
    list1=sorted(nums, reverse=True)
    max = list1[0]
    min = list1[-1]
    total = 0
    for i in list1:
        total += i
    avg = total/len(list1)
    print(nums)

    dict1={
        "max": max,
        "min": min,
        "avg": f"{avg:.2f}",
        "Descending": list1,
        "Every second element": list1[1::2]
    }
    return dict1

def main():
    nums = [14, 3, 9, 27, 8, 21, 5, 18]
    stats = list_stats(nums)
    print(stats.items())

if __name__ == "__main__":
    main()
