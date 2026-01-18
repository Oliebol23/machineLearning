import numpy as np

class Solution():
  
    """
    Computes the objective function.
    
    Returns the objective function.
      W - Weight vector represented as a vector of size D.
      X - Matrix containing rows of objects and columns of features of size N * D.
      Y - Vector of labels.
    """
    def compute_objective_function(W, X, Y):
        obj = -Y @W.T * X
       
        return np.sum(obj[obj>0])
  # ya da 
  # margins  = -Y *(X @ W)
  # j = np.sum(np.max(0, margins))
    """
    Computes the Gradient.
    
    Returns the gradient.
      W - Weight vector represented as a vector of size D.
      X - Matrix containing rows of objects and columns of features of size N * D.
      Y - Vector of labels.
    """
    def compute_gradient(W, X, Y):
       D = len(W)
       grad  = np.zeros(D)
       for i in range(len(X)):
          score = 0 
          for j in range(len(W)):
             score += X[i][j] * W[j]
          margin =-Y[i] * score
          if(margin) > 0:
             for j in range(len(W)):
                grad[j] += -Y[i] * X[i][j]
       return grad        
            
          


   



class TestSolution():

  def test_case_1():
    X = np.array([[0, 0, 0], [1, 1, 1], [1, 1, 1]])
    Y = np.array([1, -1, -1])
    W = np.ones(len(X[0]))

    answer = Solution.compute_objective_function(W, X, Y)
    print(6.0 ==  answer)

  def test_case_2():
    X = np.array([[10, 20], [10, 40]])
    Y = np.array([-1, 1])
    W = np.array([0.5, 0.5])
    
    answer = Solution.compute_gradient(W, X, Y)
    print(np.array_equal(answer, [10, 20]))
TestSolution.test_case_1()
TestSolution.test_case_2()