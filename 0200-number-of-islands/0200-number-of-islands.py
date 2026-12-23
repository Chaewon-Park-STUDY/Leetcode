# 풀이1) stack DFS - 아직 방문 안 한 "1"을 만나면 새 섬이라 개수 +1, 그 섬에 연결된 땅을 stack으로 전부 "X" 처리
# stack에 넣는 순간 "X"로 바꿔야 같은 칸이 여러 이웃에서 중복으로 들어가지 않음
# 재귀 DFS는 300x300이 전부 땅이면 깊이가 커서 재귀 한도에 걸릴 수 있어 stack 사용
# grid를 직접 "X"로 바꿔서 visited 없이 처리 (입력이 변경됨)
# Time: O(m * n), Space: O(m * n) - 최악의 경우 stack
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        stack=[]
        m,n=len(grid), len(grid[0])
        def in_range(x,y):
            return 0<=x<m and 0<=y<n
        num=0

        def check(x,y):
            for i in range(4):
                nx,ny=x+dxs[i],y+dys[i]
                if in_range(nx,ny) and grid[nx][ny]=="1":   # 값이 문자열이라 "1"과 비교
                    grid[nx][ny]="X"
                    stack.append((nx,ny))

        dxs,dys=[1,0,-1,0],[0,1,0,-1]
        for i in range(m):
            for j in range(n):
                if grid[i][j]=="1":
                    num+=1
                    grid[i][j]="X"
                    check(i,j)
                    while stack:                # stack이 비면 현재 섬의 땅을 전부 처리한 것
                        x,y=stack.pop()
                        check(x,y)
        return num