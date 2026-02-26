import numpy as np
from sklearn.ensemble import IsolationForest

model = IsolationForest(contamination=0.1)

# Train with normal OTP patterns
data = np.random.randint(1000, 9999, (100,1))
model.fit(data)

def check_fraud(otp):
    pred = model.predict([[int(otp)]])
    return pred[0] == -1