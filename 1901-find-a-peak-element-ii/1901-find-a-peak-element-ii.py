class Solution:
    def checkMaxInCol(self, mat, col):
        # Find the row index of the maximum element in the given column
        max_row = 0
        for i in range(1, len(mat)):
            if mat[i][col] > mat[max_row][col]:
                max_row = i
        return max_row

    def findPeakGrid(self, mat):
        m, n = len(mat), len(mat[0])

        # Binary Search on columns
        low, high = 0, n - 1

        while low <= high:
            # Find the middle column
            mid = low + (high - low) // 2

            # Find the row containing the maximum element in the middle column
            row = self.checkMaxInCol(mat, mid)

            # Get the left and right neighboring values
            # If a neighbor doesn't exist, treat it as -1
            left = -1 if mid == 0 else mat[row][mid - 1]
            right = -1 if mid == n - 1 else mat[row][mid + 1]

            # If the current element is greater than both neighbors,
            # we have found a peak element
            if mat[row][mid] > left and mat[row][mid] > right:
                return [row, mid]

            # If the left neighbor is larger, move to the left half
            elif left > mat[row][mid]:
                high = mid - 1

            # Otherwise, move to the right half
            else:
                low = mid + 1

        return []