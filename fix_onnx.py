import onnx

model = onnx.load("fault_model.onnx")

while len(model.graph.output) > 1:
    model.graph.output.pop()

onnx.save(model, "fault_model_fixed.onnx")

print("Fixed ONNX saved as fault_model_fixed.onnx")