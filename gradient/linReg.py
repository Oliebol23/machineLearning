import numpy as np

class Solution():
  
    """
    Computes the objective function.
    
    Returns the objective function.
      l - Lambda
      w - Weight vector represented as a vector of size D.
      X - Matrix containing rows of objects.
      Y - Vector of labels.
    """
    def compute_objective_function(l, W, X, Y):
        result = l * (W @ W)
        n = len(Y)
        result += np.sum((X @ W - Y)**2)/n
        return result 
  
    """
    Computes the Gradient.
    
    Returns the gradient.
      l - Lambda
      w - Weight vector represented as a vector of size D.
      X - Matrix containing rows of objects.
      Y - Vector of labels.
    """
    def compute_gradient(l, W, X, Y):
        n = len(Y)
        result = 2 * X.T @(X@ W -Y) / n
        result += l* W * 2 
        return result




class TestSolution():

  def test_case_1():
    X = np.array([[0, 0, 0], [1, 1, 1]])
    Y = np.array([0, 1])
    W = np.ones(len(X[0]))
    l = 1

    answer = Solution.compute_objective_function(l, W, X, Y)
    print(5.0 ==  answer)


  def test_case_2():
    X = np.array([[10, 20], [10, 40]])
    Y = np.array([0, 1])
    W = np.array([0.5, 0.5])
    l = 10
    
    answer = Solution.compute_gradient(l, W, X, Y)
    print(np.allclose(answer, np.array([400., 1270.])))

TestSolution.test_case_1()
TestSolution.test_case_2()
