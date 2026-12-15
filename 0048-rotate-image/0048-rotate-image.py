class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        k=[]
        for i in range(len(matrix)):
            for j in range(i+1,len(matrix)):
                matrix[i][j],matrix[j][i]=matrix[j][i],matrix[i][j]
            # print(matrix)
            matrix[i]=matrix[i][::-1]
        #     l=matrix[i]
        #     l=l[::-1]
        #     k.append(l)
        # print(k)  
        return matrix