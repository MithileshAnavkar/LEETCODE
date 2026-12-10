class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        a1=[]
        d={}
        for i in nums:
            if i not in d:
                d[i]=0
            d[i]+=1
        a1=list(d.values())
 
        a1.sort()
        a1=a1[len(a1)-k:]
        a2=[]
        for i in d:
            if d[i] in a1:
                a2.append(i)
            if len(a2)==k:
                break
        return a2