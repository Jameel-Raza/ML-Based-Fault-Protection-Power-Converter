import joblib
import numpy as np

model = None

def load_model():
    global model
    model = joblib.load("fault_model.pkl")
    return None

def predict(model_unused, u):
    global model

    u = np.array(u, dtype=np.float32).flatten()
    u = u.reshape(1, -1)

    y_pred = model.predict(u)

    y = float(y_pred[0])

    return [y]