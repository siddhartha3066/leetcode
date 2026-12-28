class Solution:
    def minLights(self,lights:list[int])->int:
        n=len(lights)
        diff=[0]*(n+1)
        for i in range(n):
            if lights[i]>0:
                l=max(0,i-lights[i])
                r=min(n-1,i+lights[i])
                diff[l]+=1
                diff[r+1]-=1
        ans=0
        coverage=0
        for i in range(n):
            coverage+=diff[i]
            if coverage==0:
                ans+=1
                j=min(i+1,n-1)
                l=max(0,j-1)
                r=min(n-1,j+1)
                diff[l]+=1
                diff[r+1]-=1
                coverage+=1
        return ans