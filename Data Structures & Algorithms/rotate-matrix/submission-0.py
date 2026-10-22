class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        m=matrix
        m.reverse()
        for i in range(len(m)):
            for j in range(i+1,len(m)):
                m[i][j],m[j][i]=m[j][i],m[i][j]
                