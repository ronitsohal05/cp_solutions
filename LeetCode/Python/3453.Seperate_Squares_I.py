class Solution:
    def separateSquares(self, squares: List[List[int]]) -> float:
        y_lo = 0.0
        y_hi = 1e9
        eps = 1e-5

        while y_hi - y_lo > eps:
            y = (y_lo + y_hi) / 2.0

            area_below = area_above = 0.0
            for x0, y0, l in squares:
                if y >= y0 + l:
                    area_below += l * l
                elif y <= y0:
                    area_above += l * l
                else:
                    area_below += (y - y0) * l
                    area_above += (y0 + l - y) * l

            if area_above <= area_below:
                y_hi = y
            else:
                y_lo = y

        return y_hi