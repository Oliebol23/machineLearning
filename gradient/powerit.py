import numpy as np

class Solution():
    def compute_eigenvector(M, e):
        v0 = np.ones((len(M), 1)) #tuple istiyor 
        v0 = v0 / np.linalg.norm(v0)
        dis = np.inf
        while dis > e: 
            v1 = M @ v0 / np.linalg.norm(M @ v0) # iteration 
            dis = np.linalg.norm(v0-v1) # aralarindaki fark
            v0 =v1
        return v0
    


    def compute_m_star(v, M):
        eigval = M @ v @ v.T
        upM = M - eigval @ v @ v.T
        return upM
    
    def compute_two_eigenvectors(M):
        e = 1e-4
        eigvectors = list()
        v1 = Solution.compute_eigenvector(M, e)
        M_star = Solution.compute_m_star(v1, M)
        v2 = Solution.compute_eigenvector(M_star,e)
        eigvectors.append(v1)
        eigvectors.append(v2)

    
        return eigvectors


class main():
    @staticmethod
    def test_compute_eigenvector ():
        M = np.array([[2, 0],[0, 1]])
        answer = Solution.compute_eigenvector(M, 1e-4)
        expected = np.array([[1.], [0.]])
        print(np.allclose(expected, answer, atol = 1e-2) or np.allclose(-expected, answer, atol=1e-2))
    @staticmethod
    def test_compute_m_star():
        # Simetrik, eigenvalue'ları bilinen bir matris
        M = np.array([[2., 0.],
                    [0., 1.]])

        # Birinci eigenvector (normalize edilmiş!)
        v = np.array([[1.],
                    [0.]])

        answer = Solution.compute_m_star(v, M)

        # λ = 2 olduğu için:
        # M* = M - 2 * v v^T
        expected = np.array([[0., 0.],
                            [0., 1.]])

        print(np.allclose(answer, expected, atol=1e-2))

    @staticmethod
    def test_compute_m_star2():
        M = np.array([[1.,-1.],[-1.,1.]])
        v = np.array([[1.],[1.]])
        answer = Solution.compute_m_star(v, M)
        expected = M
        print(np.allclose(answer, expected, atol =1e-2))
    @staticmethod
    def test_compute_two_eigenvectors ():
        M = np.array([[2.,0.],[0.,1.]])
        answer = Solution.compute_two_eigenvectors (M)
        v1 = np.array([[1.],[0.]])
        v2 = np.array([[0.],[1.]])
        expected = [v1,v2]

        print((np.allclose(expected[0],answer[0],atol=1e-2) or np.allclose(-expected[0],answer[0],atol=1e-2)) and (np.allclose(expected[1],answer[1],atol=1e-2) or np.allclose(-expected[1],answer [1],atol=1e-2)))
# TESTS END HERE
main.test_compute_eigenvector()
main.test_compute_m_star()
main.test_compute_two_eigenvectors()