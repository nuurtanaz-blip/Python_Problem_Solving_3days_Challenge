nums = [1,2,3,4,5,9,8,7,5,2,1,1,2,3,6]

count = {}

for n in nums:
    if n in count:
        count[n] += 1
    else:
        count[n] = 1

print("Counts:", count)

# threshold = 2
threshold = 2

print("\nNumbers repeated more than or equal to", threshold)

for k, v in count.items():
    if v >= threshold:
        print(k, "->", v)
