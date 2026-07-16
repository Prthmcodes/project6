nums = [1,2,3,3,4,4]
freq = {}
for num in nums:
    if num in freq:
        freq[num] += 1
    else:
        freq[num] = 1
print(freq)

duplicate = {}
for num in nums:
    if num in duplicate:
        print(f"{num} is a duplicate")
    else:
        duplicate[num] = True

numbers = [1,2,6,9,34,86]
seen = {}
target = 87
for numb in numbers:
    complement = target - numb
    if complement in seen:
        print(f"{complement} + {numb} = {target}")
    else:
        seen[numb] = True