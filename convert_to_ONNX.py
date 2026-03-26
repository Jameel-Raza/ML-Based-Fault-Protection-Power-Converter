import joblib
import numpy as np
from skl2onnx import convert_sklearn
from skl2onnx.common.data_types import FloatTensorType

model = joblib.load("fault_model.pkl")

initial_type = [('input', FloatTensorType([None, 64]))]

onnx_model = convert_sklearn(
    model,
    initial_types=initial_type,
    options={
        id(model): {
            'zipmap': False,
            'output_class_labels': False
        }
    }
)

with open("fault_model.onnx", "wb") as f:
    f.write(onnx_model.SerializeToString())

print("Clean ONNX created")