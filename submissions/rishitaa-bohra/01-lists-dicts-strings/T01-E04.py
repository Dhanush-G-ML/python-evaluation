def compare_attendance(d1,d2):
    s1=set(d1)
    s2=set(d2)
    return{
        "both": sorted(s1&s2),
        "either": sorted(s1|s2),
        "only_day1": sorted(s1-s2),
        "only_day2": sorted(s2-s1),
        "one_day_only": sorted(s1^s2)
    }

def dedupe_keep_order(items):
    result=[]
    for i in items:
        if i not in result:
            result.append(i)

    #s=set(items)

    return result

def min_max(nums):
    return "min="+str(min(nums))+" max="+str(max(nums))

# print(min_max([7, 2, 9, 4]))