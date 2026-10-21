class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        i=intervals
        i.sort(key=lambda p:p[0])
        op=[i[0]]

        for start,end in i:
            lastEnd=op[-1][1]
            if start<=lastEnd:
                op[-1][1]=max(lastEnd,end)
            else:
                op.append([start,end])

        return op
        