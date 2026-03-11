# ranges seperated by commas - each range gives the first id and last id seperated by a dash

# they are invalid if repeating pattersn - twice
# leading zeros invalid as well


def find_silly_patterns(id):
    # split the string in half and assert each side is the same
    s = str(id)
    # if odd just reject
    if len(s) % 2 == 1:
        return False
    half = len(s) // 2
    return s[:half] == s[half:]

count = 0
with open("input2.txt" , "r" ) as data:
    ranges = data.read().split(",")
 # split via commas  -  then iterate through the range
    for r in ranges:
        start = r.split("-")[0]
        end = r.split("-")[1]

        for id in range(int(start), int(end) + 1):
            if find_silly_patterns(id):
                count += id
    

print(count)

