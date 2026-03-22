
import numpy as np

class ALSRecommender:
    def __init__(self, k=10, reg=0.1, iters=10):
        self.k=k; self.reg=reg; self.iters=iters

    def fit(self, R):
        m,n=R.shape
        self.U=np.random.rand(m,self.k)
        self.V=np.random.rand(n,self.k)
        for _ in range(self.iters):
            for i in range(m):
                self.U[i]=np.linalg.solve(self.V.T@self.V+self.reg*np.eye(self.k), self.V.T@R[i])
            for j in range(n):
                self.V[j]=np.linalg.solve(self.U.T@self.U+self.reg*np.eye(self.k), self.U.T@R[:,j])
    def predict(self):
        return self.U@self.V.T
