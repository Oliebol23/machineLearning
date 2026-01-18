import numpy as np 

class Solution():
    def sig(a):
        return 1/(1+ np.exp(-a))
    
    def compute_nll(w,X,Y):
        k = Solution.sig(X @ w)
        n = len(Y)
        res = np.sum(Y* np.log(k) + (1-Y)* np.log(1-k))
        avg  = -res / n 
        return avg 
    
    def compute_gradient(w, X, Y):
        k = Solution.sig(X @ w)
        return -X.T @ (Y-k) / len(Y)
    

class main():
    def test_case_1():
        X = np.array([[0,0,0], [1,1,1]])
        Y = np.array([0,1])
        w = np.ones(len(X[0]))
        answer = Solution.compute_nll(w, X, Y)
        print(np.isclose(answer, 0.37087))

    def test_case_2():
        X = np.array([[0,0,0], [1,1,1]])
        Y = np.array([0,1])
        w = np.ones(len(X[0]))
        answer = Solution.compute_gradient(w, X, Y)
        expected = [-0.02371, -0.02371, -0.02371]
        print(np.allclose(answer, expected, atol=1e-4))    
main.test_case_1()
main.test_case_2()
    