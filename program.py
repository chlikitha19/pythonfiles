def num():
    nums = input()
    target =int(input)
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            nums[i]+nums[j]==target
            return [i,j]
num()
