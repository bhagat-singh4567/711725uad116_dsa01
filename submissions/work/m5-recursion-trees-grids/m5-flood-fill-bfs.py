from collections import deque


def flood_fill_bfs(image, sr, sc, color):
    old = image[sr][sc]
    if old == color:
        return image

    rows, cols = len(image), len(image[0])
    queue = deque()

    # Paint the start cell and add it to the queue
    image[sr][sc] = color
    queue.append((sr, sc))

    # While the queue has cells: take one, paint and queue its old-coloured neighbours
    while queue:
        r, c = queue.popleft()

        for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and image[nr][nc] == old:
                image[nr][nc] = color
                queue.append((nr, nc))

    return image


print(flood_fill_bfs([[1, 1, 1], [1, 1, 0], [1, 0, 1]], 1, 1, 2))
# Output: [[2, 2, 2], [2, 2, 0], [2, 0, 1]]
