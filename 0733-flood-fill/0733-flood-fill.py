import sys

sys.setrecursionlimit(10000)


class Solution:
    def ff(
        self, img: List[List[int]], i: int, j: int, nw: int, od: int, n: int, m: int
    ) -> None:
        if i == -1 or i == n or j == -1 or j == m:
            return
        if img[i][j] != od:
            return
        img[i][j] = nw
        self.ff(img, i - 1, j, nw, od, n, m)
        self.ff(img, i, j - 1, nw, od, n, m)
        self.ff(img, i + 1, j, nw, od, n, m)
        self.ff(img, i, j + 1, nw, od, n, m)

    def floodFill(
        self, image: List[List[int]], sr: int, sc: int, color: int
    ) -> List[List[int]]:
        n = len(image)
        m = len(image[0])
        if image[sr][sc] != color:
            self.ff(image, sr, sc, color, image[sr][sc], n, m)
        return image