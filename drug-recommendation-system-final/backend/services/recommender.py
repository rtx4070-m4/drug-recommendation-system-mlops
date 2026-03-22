
import numpy as np
import os

class RecommenderService:
    def __init__(self):
        path=os.path.join(os.path.dirname(__file__),"../../ml/predictions.npy")
        self.pred=np.load(path)

    def recommend(self, pid, k=3):
        idx=pid-1
        scores=self.pred[idx]
        top=np.argsort(scores)[-k:][::-1]
        return [(int(i), float(scores[i])) for i in top]
