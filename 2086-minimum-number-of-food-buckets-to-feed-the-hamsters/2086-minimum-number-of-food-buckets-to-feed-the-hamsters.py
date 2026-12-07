class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        hamsters_list = list(hamsters)
        buckets = 0
        
        for i in range(n):
            if hamsters_list[i] == 'H':
               
                if i > 0 and hamsters_list[i - 1] == 'B':
                    continue
                
                
                if i + 1 < n and hamsters_list[i + 1] == '.':
                    hamsters_list[i + 1] = 'B'
                    buckets += 1
                elif i > 0 and hamsters_list[i - 1] == '.':
                    hamsters_list[i - 1] = 'B'
                    buckets += 1
                else:
                    return -1
                    
        return buckets