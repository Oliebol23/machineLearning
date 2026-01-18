import numpy as np

class Solution():
    
    def sig(a):
        return 1/ (1 + np.exp(-a))
    
    def compute_objective(x, w1, w2):
        layer1 = Solution.sig(w1 * x)
        layer2 = Solution.sig(w2*layer1)
        return layer2
    
    def compute_gradient(x, w1, w2):
        term1 = Solution.compute_objective(x,w1,w2)
        term2 = 1- term1
        ki = term1* term2 
        inside  = Solution.sig(w1*x)
        term3 = inside * (1-inside)
        w1icin = ki * term3  * w2 * x
        w2icin = ki * inside
        return np.array([w1icin, w2icin])
    
class TestSolution():
    @staticmethod
    def test_prediction():
        x = np.array([0.])
        w1 = np.array([0.])
        w2 = np.array([0.])

        expected = np.array([0.5])
        answer = Solution.compute_objective(x, w1, w2)

        print(np.allclose(expected, answer))

    @staticmethod
    def test_gradient():
        x = np.array([0.])
        w1 = np.array([0.])
        w2 = np.array([0.])
        
        expected = np.array([0.,0.125])
        answer = Solution.compute_gradient(x, w1, w2)
        #print(answer)
        print(np.allclose(answer.flatten(), expected))

TestSolution.test_prediction()
TestSolution.test_gradient()