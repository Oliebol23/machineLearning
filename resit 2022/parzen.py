import numpy as np
class Solution():
   def kernel(x):
    if np.abs(x) <= 1:
      return 0.5
    return 0

   def parzen_pdf(x, data_points, h):
    res = 0
    for xi in data_points:
        kern = Solution.kernel(x - xi / h)
        res += kern/h
    result  = res /len(data_points)    
    return result
    #  n = len(data_points)
    #return (1 / n) * (1 / h) * np.sum([Solution.kernel((x - xi) / h) for xi in data_points])



class main():
    @staticmethod
    def test_parzen_one_sample_unidimensional_far():
        x = 2
        sample_data = np.array([5])
        h = 1
        answer = Solution.parzen_pdf(x, sample_data, h)
        print(answer == 0)
    @staticmethod
    def test_parzen_one_sample_unidimensional_close():
        x = 2
        sample_data = np.array([2.5])
        h = 1
        answer = Solution.parzen_pdf(x, sample_data, h)
        print(answer== 0.5)

    def test_parzen_4_samples_unidimensional_half_close():
        x = 3
        sample_data = np.array([3.5, 0.5, 2, 1])
        h = 1
        answer = Solution.parzen_pdf(x, sample_data, h)
        print(answer == 0.25)

main.test_parzen_one_sample_unidimensional_far()
main.test_parzen_4_samples_unidimensional_half_close()
main.test_parzen_one_sample_unidimensional_close()