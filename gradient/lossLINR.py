import numpy as np

class Solution():

    def compute_objective(w, X, Y):
        return np.sum((X @ w - Y)**2)

    def compute_gradient(w, X, Y):
        res = X @ w - Y 
        cvp = 2 * (res @ X)
        return cvp


class main():
    @staticmethod    
    def test_case_1():
        X = np.array([[0,0,0], [1,1,1]])
        Y = np.array([0,1])
        w = np.ones(len(X[0]))
        answer = Solution.compute_gradient(w, X, Y)
        print(np.allclose(answer , [4, 4, 4]))
    @staticmethod
    def test_case_2():
        X = np.array([[0,0,0], [1,1,1]])
        Y = np.array([1,0])
        w = np.ones(len(X[0]))
        answer = Solution.compute_gradient(w, X, Y)
        print(np.allclose(answer , [6, 6, 6]))


main.test_case_1()
main.test_case_2()
    