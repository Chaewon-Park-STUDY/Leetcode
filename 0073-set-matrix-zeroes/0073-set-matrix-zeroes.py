class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        m,n=len(matrix),len(matrix[0])

        for i in range(m):
            for j in range(n):
                if matrix[i][j]==0:   
                    for k in range(n):
                        if matrix[i][k]!=0:
                            matrix[i][k]="#"
                    for r in range(m):                                       # j번 열 표시
                        if matrix[r][j]!=0:
                            matrix[r][j]="#"

        for i in range(m):                          # "#"를 0으로
            for j in range(n):
                if matrix[i][j]=="#":
                    matrix[i][j]=0