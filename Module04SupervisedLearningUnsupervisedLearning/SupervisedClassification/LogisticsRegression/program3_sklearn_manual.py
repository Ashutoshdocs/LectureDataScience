import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression

# Create a model WITHOUT calling fit(), then plug in your own b0 and b1
model = LogisticRegression()
model.classes_ = np.array(["Fail", "Pass"])
model.coef_ = np.array([[0.8]])        # b1
model.intercept_ = np.array([-3.0])    # b0
model.n_features_in_ = 1
model.feature_names_in_ = np.array(["study_hours"], dtype=object)

new_student = pd.DataFrame({"study_hours": [5.5]})

print("Probabilities [Fail, Pass]:", model.predict_proba(new_student)[0].round(4))
print("Final prediction          :", model.predict(new_student)[0])
