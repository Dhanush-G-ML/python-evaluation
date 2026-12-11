# T01-E04 - Sets for attendance, tuples for pairs
#
# Two training days have attendance lists. Write `compare_attendance(day1, day2)` returning a dictionary with sorted lists for: `both`, `either`, `only_day1`, `only_day2` and `one_day_only` (people who came on exactly one of the days). Write `dedupe_keep_order(items)` that removes duplicates but keeps the first occurrence order. Write `min_max(nums)` that returns a tuple `(smallest, largest)`; unpack it when printing. Print in the order shown.

def compare_attendance(day1, day2):
    s1 = set(day1)
    s2 = set(day2)

    return{
        "both": sorted(s1&s2),
        "either": sorted(s1|s2),
        "only_day1": sorted(s1-s2),
        "only_day2": sorted(s2-s1),
        "one_day_only": sorted(s1^s2)
    }

def dedupe_keep_order(items):
    no_dupes= []
    for i in items:
        if i not in no_dupes:
            no_dupes.append(i)

    return no_dupes

def min_max(nums):
    return (min(nums),max(nums))

day1 = ["asha", "ben", "chen", "dina", "emil", "farah"]
day2 = ["ben", "dina", "gita", "hugo", "asha"]
signups = ["asha", "ben", "asha", "chen", "ben", "dina"]

dict1 = compare_attendance(day1, day2)
print(f"Both: {dict1["both"]}")
print(f"Either: {dict1["either"]}")
print(f"Only day 1: {dict1["only_day1"]}")
print(f"Only day 2: {dict1["only_day2"]}")
print(f"One day only: {dict1["one_day_only"]}")

print(f"Unique signups: {dedupe_keep_order(signups)}")
print(min_max([7, 2, 9, 4]))