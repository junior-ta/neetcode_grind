class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        p1, p2 = 0, len(numbers)-1

        while p1!=p2:
            if numbers[p1] + numbers[p2] > target:
                p2-=1
            elif numbers[p1] + numbers[p2] < target:
                p1+=1
            else:
                return [p1+1,p2+1]

        return None

def main():
    algo= Solution()
    print(algo.twoSum([1,2,3,4,5,6,7,8,9],9))

if __name__ == "__main__":
    main()