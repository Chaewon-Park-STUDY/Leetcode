class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        stack=[]
        m,n=len(grid), len(grid[0])
        def in_range(x,y):
            return 0<=x<m and 0<=y<n
        num=0

        def check(x,y):
            for i in range(4):
                dir=i
                nx,ny=x+dxs[dir],y+dys[dir]
                if in_range(nx,ny) and grid[nx][ny]=="1":
                    grid[nx][ny]="X"
                    stack.append((nx,ny))
            return stack

        dxs,dys=[1,0,-1,0],[0,1,0,-1]
        for i in range(m):
            for j in range(n):
                if grid[i][j]=="1":
                    num+=1
                    grid[i][j]="X"
                    check(i,j)
                    while stack:
                        x,y=stack.pop()
                        check(x,y)
        return num

        