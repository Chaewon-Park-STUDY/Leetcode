class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        dxs,dys=[0,1,0,-1],[1,0,-1,0]
        x,y=0,0
        result=[]
        dir=0
        m,n=len(matrix),len(matrix[0])
        def in_range(x,y):
            return 0<=x<m and 0<=y<n
        num_count=0
        visited=set()
        while num_count<m*n:
            result.append(matrix[x][y])
            visited.add((x,y))
            nx,ny=x+dxs[dir],y+dys[dir]
            if in_range(nx,ny) and (nx,ny) not in visited:
                x,y=nx,ny
            else:
                dir=(dir+1)%4
                x,y=x+dxs[dir],y+dys[dir]

            num_count+=1
        return result
        
