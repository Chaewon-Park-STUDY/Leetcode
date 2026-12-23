class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        #dp
        if m==1 and n==1:
            return 1
        # 오른쪽, 아래 방향으로 밖에 이동 못 함 
        path=[[0]*n for _ in range(m) ]
        #1열
        for i in range(1,m):
            path[i][0]=1
        #1행
        for i in range(1,n):
            path[0][i]=1
        for i in range(1,m):
            for j in range(1,n):
                path[i][j]=path[i-1][j]+path[i][j-1]
        return path[m-1][n-1]
        