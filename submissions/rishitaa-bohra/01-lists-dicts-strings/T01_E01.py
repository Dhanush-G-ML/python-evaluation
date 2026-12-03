def list_stats(nums):
    ans={
        "max":max(nums),
        "mins":min(nums),
        "total":sum(nums),
        "average": sum(nums)/len(nums),
        "descending": sorted(nums, reverse=True),
        "every second": nums[::2]
    }
    for key, value in ans.items():
        return [key,": ",value]


l=[14, 3, 9, 27, 8, 21, 5, 18]
list_stats(l)
