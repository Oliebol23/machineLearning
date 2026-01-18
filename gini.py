import numpy as np


class Solution():

  def compute_gini_index(labels):
    """
    Computes the Gini index for a set of objects.

    Returns the gini index.
      labels - A vector containing the labels of all objects.
    """
    _ , counts = np.unique(labels, return_counts=True)
    prob =  counts/len(labels)
    return np.sum(prob*(1-prob))


  def compute_gain(labels, subsets):
    """
    Computes the information gain in terms of the Gini index.

    Returns the information gain.
      labels - A vector containing the labels of all objects.
      subsets - A vector of subsets indicating a split.
    """
    parent  = Solution.compute_gini_index(labels=labels)
    
    split = 0
    for sub in np.unique(subsets):
      
        sl = labels[subsets == sub]
        if len(sl) ==0:
          continue
        ratio =  len(sl)/len(labels) 
        split += ratio * Solution.compute_gini_index(sl)
    return parent -split

class TestSolution():

  def test_case_1():
    labels = np.array([0,1,1,0,1])
    
    gini_index_answer = Solution.compute_gini_index(labels)
    print(np.isclose(0.48, gini_index_answer))

  def test_case_2():
    labels = np.array([0,1,1,0,1])
    subsets = np.array([0,1,2,1,0])
    
    gain_answer = Solution.compute_gain(labels, subsets)
    print(np.isclose(0.08, gain_answer))
  
TestSolution.test_case_1()
TestSolution.test_case_2()
