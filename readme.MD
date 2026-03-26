# ⚡ ML-Based Fault Detection & Protection in DC-DC Buck Converter

This project implements a Machine Learning-based fault detection and protection system for a DC-DC Buck Converter using MATLAB Simulink, Python, and ONNX.

The goal of this system is not just to classify faults, but to integrate the model directly into the simulation and use its predictions to actively control and protect the converter in real-time.

NOTE: The project is done in MATLAB Simulink R2025b version.

---

## 🚀 Project Overview

This project is built as a complete engineering pipeline that connects:
- **Power Electronics** (Simulink)
- **Data Engineering** (Signal processing)
- **Machine Learning** (Python)
- **Deployment** (ONNX inside Simulink)
- **Control Systems** (Fault-based protection)

**The workflow is iterative:** `Data Generation` → `Model Training` → `ONNX Conversion` → `Simulink Integration` → `System Behavior` → `New Data` → `Retraining`

This means the system improves as more simulation data is generated.

---

## ⚙️ Fault Classes

| Label | Condition             |
|-------|-----------------------|
| 0     | Normal Operation      |
| 1     | Overcurrent Fault     |
| 2     | Switch Stuck ON       |
| 3     | Switch Stuck OFF      |

---

## 📊 Phase 1 — Data Generation using Simulink

This is the most important step because the ML model is only as good as the data generated here.

### Step 1 — Open the Simulink Model
Open: `AI_Fault_Detection_Buck.slx`

### Step 2 — Understand the Electrical Model
The model consists of:
- DC Source
- MOSFET Switch
- Diode
- Inductor
- Capacitor
- Load Resistance

Sensors are used to extract:
- Output voltage (Vout)
- Inductor current (IL)
- Gate signal
- Additional fault-related signals

### Step 3 — Configure Fault Scenarios
You must manually configure the circuit for different conditions:
- **Normal Mode:** No changes; standard switching operation.
- **Overcurrent Fault:** Reduce load resistance significantly. This increases current beyond safe limits.
- **Switch Stuck ON:** Force gate signal permanently HIGH.
- **Switch Stuck OFF:** Force gate signal permanently LOW.

### Step 4 — Signal Collection Pipeline
Inside Simulink:  
`Signals` → `MUX` → `Buffer` → `Reshape` → `To Workspace`

**Important blocks used:**
- **Buffer:** Collects time-series data into fixed-size frames (64 samples).
- **Reshape:** Converts column vector into ML-compatible format.
- **To Workspace:** Stores output as timetable.

### Step 5 — Run Simulation
1. Click Run
2. Simulate for ~0.3 seconds
3. Stop simulation
4. Repeat for each fault condition

### Step 6 — Extract Data in MATLAB
In MATLAB Command Window:
```matlab
labels_numeric = cell2mat(label_data.Data);
time_vector = seconds(label_data.Time);
label_ts = timeseries(labels_numeric, time_vector);
```

### Step 7 — Create Dataset
Export collected data into: `fault_dataset.csv`

This dataset contains:
- 64 feature values per sample
- 1 label column

---

## 🤖 Phase 2 — Model Training (Python)

**File:** `train_model.py`

### Step 1 — Run Training
```bash
python train_model.py
```

### Step 2 — What Happens Internally
- Reads dataset (`fault_dataset.csv`)
- Splits into training and testing data
- Trains Random Forest classifier
- Evaluates accuracy
- Prints classification report

### Step 3 — Model Output
Saved file: `fault_model.pkl`  
*(This is the trained ML model used later).*

---

## 🔄 Phase 3 — Convert Model to ONNX

Simulink cannot directly use `.pkl` models, so conversion is required.

### Step 1 — Convert Model
**File:** `convert_to_ONNX.py`
```bash
python convert_to_ONNX.py
```
**Output:** `fault_model.onnx`

### Step 2 — Fix ONNX Output
*Problem:* ONNX model may produce multiple outputs or incompatible formats for Simulink.

**File:** `fix_onnx.py`
```bash
python fix_onnx.py
```
**Output:** `fault_model_fixed.onnx`

This ensures:
- Single output
- Proper format for Simulink ONNX block

---

## 🔌 Phase 4 — Real-Time Simulink Deployment

### Input Pipeline
`Signals` → `MUX` → `Buffer` (64 samples) → `Reshape` → `ONNX Model`

### ONNX Block
- **Input:** 1x64 feature vector
- **Output:** Fault label (0–3)

### Control Logic
`Label` → `Compare blocks (==1, ==2)` → `OR` → `NOT` → `Product` → `Gate Signal Control`

### Behavior
- **Fault detected:** Switching disabled
- **Normal:** PWM allowed
- **Misclassification:** Controlled fallback ensures stability

---

## ⚠️ Key Learnings

- **Buffer block** converts continuous signals into ML-ready frames.
- **Rate Transition** ensures correct timing between blocks.
- **Signal Specification** enforces fixed-size signals.
- **ONNX** requires strict input-output consistency.
- **ML deployment** requires careful data formatting (not just training).

---

## ▶️ How to Run (Complete Setup Guide)

### Step 1 — Open MATLAB
Open: `AI_Fault_Detection_Buck.slx`

### Step 2 — Ensure Files Are in Same Folder
Required files:
- `fault_model_fixed.onnx`
- `fault_model.pkl`
- Python scripts
- Simulink model

> **📁 File Structure Note:** Model files (`.onnx`, `.pkl`) are kept in the root directory. This is required because Simulink and ONNX blocks depend on relative paths.

### Step 3 — Run Simulation
Click **Run ▶**

### Step 4 — Observe Outputs
- Fault label display
- Converter response
- Switching behavior

### Step 5 — Optional Data Processing
```matlab
labels_numeric = cell2mat(label_data.Data);
time_vector = seconds(label_data.Time);
label_ts = timeseries(labels_numeric, time_vector);
```

---

## 📸 Screenshots
Refer to the **Screenshots** folder for:
- Simulink model
- Control logic
- Output behavior

---

## 🔮 Future Improvements

- [ ] Hardware implementation
- [ ] Better dataset diversity
- [ ] Real-time embedded system deployment
- [ ] Predictive fault detection

---

## 🤝 Author
**Jameel Raza**

⭐ *Star the repo if you found this useful!*

---

## 📖 Deep Dive & Project Context

This project is an attempt to bridge machine learning with a real electrical system rather than treating ML as an isolated prediction tool. The core idea was to take a DC-DC Buck Converter model in MATLAB Simulink, observe its behavior under different fault conditions, and build a system that not only detects those faults using a trained model but also reacts to them in real time through control logic.

The development process naturally evolved into two tightly connected phases: an offline phase for data generation and training, and an online phase for deployment and control. 

### Phase 1: Data Generation
In the first phase, the Simulink model was used as a controlled environment to generate labeled data. Different fault conditions such as overcurrent, switch stuck ON, and switch stuck OFF were manually injected by modifying circuit parameters like load resistance and gate signals. During simulation, key electrical signals such as output voltage, inductor current, and switching behavior were captured. These signals were not directly usable by a machine learning model, so they were passed through a structured pipeline consisting of MUX, Buffer, and Reshape blocks. The Buffer block played a critical role by converting continuous streaming signals into fixed-size windows (64 samples), effectively transforming time-series behavior into feature vectors suitable for classification.

The collected data was logged using Simulink’s *To Workspace* blocks in timetable format and later processed in MATLAB to extract numerical arrays. This processed data was then exported into a CSV file, forming the dataset used for training. The dataset essentially represents system behavior snapshots, where each row corresponds to a window of signal activity and its associated fault label.

### Phase 2: Model Training & Conversion
In the second stage, the dataset was used in Python to train a machine learning model. A Random Forest classifier was chosen due to its robustness and ability to handle nonlinear relationships without heavy preprocessing. The training script loads the dataset, splits it into training and testing sets, trains the model, and evaluates its performance using accuracy and classification metrics. Once trained, the model is saved as a `.pkl` file.

However, since Simulink cannot directly use Python pickle models, the next step involved converting the trained model into ONNX format. This conversion is handled using `skl2onnx`, where the model is exported with a defined input shape corresponding to the 64-sample feature vector. A separate fix step was required to modify the ONNX graph, as the initial conversion sometimes produced multiple outputs or incompatible structures for Simulink. The fix script ensures that only the required output (fault label) is retained, resulting in a clean ONNX model that can be embedded into the Simulink environment.

### Phase 3: Real-Time Deployment
The real-time deployment phase integrates this ONNX model directly into the Simulink model using the ONNX inference block. The same signal pipeline used during data generation is reused here to maintain consistency between training and inference. Signals from the converter are buffered and reshaped into a 1x64 vector, which is then passed into the ONNX block to obtain a predicted fault label.

The most critical part of the system is the control logic built around this prediction. Instead of treating the model output as a passive indicator, it is actively used to control the switching behavior of the converter. Logical blocks compare the predicted label against fault conditions and decide whether to allow or block the PWM gate signal. In the event of detected faults such as overcurrent or switch malfunction, the system overrides the normal switching signal and effectively shuts down the converter to prevent damage. This creates a closed-loop system where the ML model directly influences the physical behavior of the system.

### Key Takeaways
One important realization during this process was that deploying ML inside a simulation environment introduces constraints that are not present during training. Issues such as variable-size signals, sample time mismatches, and strict input-output formatting requirements became critical. Blocks like Rate Transition and Signal Specification were essential to ensure compatibility across different parts of the model. Additionally, maintaining consistency between how data is generated during training and how it is fed during inference turned out to be more important than the choice of the model itself.

Another key observation is that this system is not a one-time pipeline but an iterative loop. The behavior of the system during deployment can generate new patterns of data, especially when control logic starts interacting with fault conditions. This data can then be fed back into the training pipeline to improve model robustness. In that sense, the system continuously evolves, moving from simple fault classification toward a more adaptive and resilient control system.

Overall, this project demonstrates how machine learning can be meaningfully integrated into engineering systems when combined with proper signal processing, system modeling, and control logic. It goes beyond prediction and moves toward decision-making within a constrained physical simulation, which is a much closer representation of real-world deployment scenarios.