class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        st = set()

        for i in range(9):
            for j in range(9):
                ch = board[i][j]

                if ch == '.': 
                    continue
                
                row = f"{ch} in row {i}"
                col = f"{ch} in col {j}"
                box = f"{ch} in box {i // 3} {j // 3}"

                if (row in st) or (col in st) or (box in st):
                    return False
                else:
                    st.add(row)
                    st.add(col)
                    st.add(box)
        
        return True