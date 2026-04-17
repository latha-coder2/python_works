def twoSum(nums, target: int) :
    output = []
    for i in range(0,len(nums)):
        for j in range(1,len(nums)):
            if i != j:
                sum = nums[i] + nums[j]
                if target_value == sum:
                   output = [i,j]
    return output



if __name__ == "__main__":
    nums = list(map(int,input().split()))
    target_value = int(input())
    result = twoSum(nums,target_value)
    
    print(result)

