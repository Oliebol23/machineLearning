import numpy as np

class Solution():

    def compute_objective(w, X, Y):
        sum = 0
        f = X @ w
        err = -Y * f
        #print(err.shape[0]) 
        #print(err.shape[1])
        for erri in err:

            if(erri > 0): sum  += erri**2
        
        
        return sum


    def compute_gradient(w, X, Y):
        margins = -Y *(X @ w)
        mask = margins >0 
        res = 2*( margins[mask] * -Y[mask]) @ X[mask]
        #2 * (X @ w)[mask] @ X[mask] CUNKU Y -1 YA DA 1 
  
        return res

    
    
class main():
    @staticmethod
    def test_case_1():
        X = np.array([[1,0],[1,2]])
        Y = np.array([1,-1])
        w = np.array([-1,1])
        answer = Solution.compute_objective(w, X, Y)
        expected = 2.
        print(np.isclose(answer, expected))
    @staticmethod
    def test_case_2():
        X = np.array([[1,0],[1,2]])
        Y = np.array([1,-1])
        w = np.array([-1,1])
        answer = Solution.compute_gradient(w, X, Y)
        expected = [0.,4.]
        print(np.allclose(answer, expected, atol=1e-4))
main.test_case_1()
main.test_case_2()