n, m = map(int, input().split()) # splits the input based on space

if (n * m) % 2 == 0:
    print("Yes")
else:
    print("No")

# Sample OUTPUT 1:
# 2 5
# Yes

# Sample OUTPUT 2:
# 1 3
# No