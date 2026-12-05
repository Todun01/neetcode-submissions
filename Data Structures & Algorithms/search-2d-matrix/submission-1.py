class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])
        u, d = 0, m-1
        while u <= d:
            mid = u + ((d-u)//2)
            m1, m2 = matrix[mid][0], matrix[mid][-1]
            if target < m1:
                d = mid - 1
            elif target > m2:
                u = mid + 1
            else:
                l, r = 0, len(matrix[mid]) - 1
                while l <= r:
                    rMid = l + ((r-l)//2)
                    if target > matrix[mid][rMid]:
                        l = rMid + 1
                    elif target < matrix[mid][rMid]:
                        r = rMid - 1
                    else:
                        return True
                return False
        return False

            