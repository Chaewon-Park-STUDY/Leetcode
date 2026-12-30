"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from typing import Optional


# 풀이1) DFS + dict(원본 노드 -> 복제본 노드)
# dfs(node)는 node의 복제본을 반환: 이미 복제했으면 dict에서 꺼내고, 처음이면 새로 만들어 이웃까지 연결
# 이웃으로 파고들기 전에 dict에 먼저 등록해야 1 -> 2 -> 1처럼 되돌아올 때 무한 재귀 없이 기존 복제본을 연결
# set이 아니라 dict인 이유: 방문 여부뿐 아니라 이웃에 연결할 복제본 객체를 꺼내야 함
# Time: O(V + E) - 노드마다 한 번 복제, 간선마다 한 번 확인, Space: O(V) - dict + 재귀 호출 스택
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        copies = {}                  # key: 원본 노드, value: 복제본 노드

        def dfs(node):
            if node in copies:
                return copies[node]

            clone = Node(node.val)
            copies[node] = clone

            for neighbor in node.neighbors:
                clone.neighbors.append(dfs(neighbor))

            return clone

        return dfs(node)