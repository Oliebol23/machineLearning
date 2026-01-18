import numpy as np

class Solution():
    
  def compute_misclassification(labels):
    """
    Computes the error rate impurity for a set of objects.
            BU SADECE 0 VE 1 LER ICIN CALISIR 
    Returns the error rate impurity.
      labels - A vector containing the labels of all objects.
    """
    
    counter  =np.count_nonzero(labels)
    
    p  =counter/ len(labels)
    q = 1-p
    if p< q:
       return p
    return q
  
  def compute_missclass_forevery_label(labels):
        _, counts = np.unique(labels, return_counts=True)
        probs = counts / len(labels)
        return 1 - np.max(probs)

  def compute_gain(labels, subsets):
    """
    Computes the information gain in terms of the error rate.

    Returns the information gain.
      labels - A vector containing the labels of all objects.
      subsets - A vector of subsets indicating a split.
    """
   
    ip  = Solution.compute_misclassification(labels)
    top = 0
    for sub in np.unique(subsets):
       sl = labels[subsets ==sub]
       ims = Solution.compute_misclassification(sl)
       portion = len(sl)/len(labels)
       top += portion*ims   
    

    return ip - top


class main():
    def test_case_1():
        labels = np.array([0,1,1,0,1])
        
        error_rate_answer = Solution.compute_missclass_forevery_label(labels)
        print(np.isclose(0.4, error_rate_answer))

    def test_case_2():
        labels = np.array([0,1,1,0,1])
        subsets = np.array([0,1,2,1,0])
            
        gain_answer = Solution.compute_gain(labels, subsets)
        print(np.isclose(0.0, gain_answer))
main.test_case_1()
main.test_case_2()
