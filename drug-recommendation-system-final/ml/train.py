
import pandas as pd
import numpy as np
from matrix_factorization import ALSRecommender

df=pd.read_csv("../data/sample_dataset.csv")
pivot=df.pivot(index="patient_id", columns="drug_id", values="effectiveness").fillna(0)
R=pivot.values

model=ALSRecommender()
model.fit(R)
pred=model.predict()

np.save("../ml/predictions.npy",pred)
print("Training done")
