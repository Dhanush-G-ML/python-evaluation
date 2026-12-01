def compare_att(d1, d2):
    s1=set(d1)
    s2=set(d2)
    return{
        "both": s1&s2,
        "either": s1|s2,
        "only_day1": s1-s2,
        "only_day2": s2-s1,
        "only_day_only": s1^s2
    }

def dedupe_keep_order(items):
    seen = set()
    result = []

    for i in items:
        if i not in result:
            result.append(i)

    return result

def min_max(nums):
    return "min=" + str(min(nums)) + ", max=" + str(max(nums))

min_max([7, 2, 9, 4])

