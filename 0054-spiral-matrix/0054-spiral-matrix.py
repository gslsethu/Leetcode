class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        if not matrix or not matrix[0]:
            return []

        m, n = len(matrix), len(matrix[0])
        visited = [[False] * n for _ in range(m)]
        dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # Right, Down, Left, Up
        dir_idx = 0
        r = c = 0
        result = []

        for _ in range(m * n):
            result.append(matrix[r][c])
            visited[r][c] = True

            dr, dc = dirs[dir_idx]
            nr, nc = r + dr, c + dc

            if nr < 0 or nr >= m or nc < 0 or nc >= n or visited[nr][nc]:
                dir_idx = (dir_idx + 1) % 4
                dr, dc = dirs[dir_idx]
                nr, nc = r + dr, c + dc

            r, c = nr, nc

        return result
        