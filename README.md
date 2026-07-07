# 🍷 Wine Quality Prediction System

A modern, professional, and fully responsive multi-page Streamlit application designed for evaluating and classifying red wine quality based on physicochemical properties. 

This platform uses an ensemble **Random Forest Classifier** trained on the UCI Red Wine Quality dataset, achieving objective, data-driven sensory predictions. The user interface features a premium dark-themed aesthetic with custom CSS (glassmorphism cards, gradients, smooth animations, and hover transitions).

---

## 📂 Project Structure

```text
winequality/
├── app.py                      # Landing Page (Home Page)
├── train_model.py              # Offline model training & evaluation pipeline
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
├── pages/                      # Multi-page files
│   ├── 1_Prediction.py        # Prediction portal (Single & Batch CSV)
│   ├── 2_Dashboard.py         # Exploratory Data Analysis & correlation heatmap
│   ├── 3_Model_Information.py # Model evaluation, confusion matrix, ROC curve
│   └── 4_About.py             # Project education & tech stack overview
├── models/                     # Saved models & evaluation results
│   ├── model.pkl              # Trained Random Forest model
│   ├── scaler.pkl             # Fitted Standard Scaler
│   └── eval_results.pkl       # Serialized training evaluation results
├── dataset/                    # Dataset storage
│   └── winequality-red.csv    # Red wine dataset downloaded from UCI
├── assets/                     # Graphic assets
│   └── hero_image.png         # Generated landing page banner
└── utils/                      # Helper scripts
    ├── helpers.py             # Shared navigation, batching, and history utilities
    └── styles.py              # Custom CSS rules for glassmorphism styling
```

---

## 🛠️ Getting Started

### 1. Prerequisites
Ensure you have **Python 3.8+** installed.

### 2. Install Dependencies
Install all required libraries using `pip`:
```bash
pip install -r requirements.txt
```

### 3. Train the Model
Run the training pipeline script first. This will automatically download the UCI dataset, clean it, train the Random Forest model, calculate the evaluation metrics (Confusion Matrix, ROC Curve data), and save all assets to the `models/` folder:
```bash
python train_model.py
```

### 4. Run the Streamlit Application
Start the Streamlit server locally:
```bash
streamlit run app.py
```
This will open the app in your default browser at `http://localhost:8501`.

---

## 🔮 Platform Features

### 1. Home Page (`app.py`)
- **Hero Banner:** Premium graphic banner and subtitle introducing the platform.
- **SaaS Metric Cards:** Real-time metrics showing model accuracy, records, and categories.
- **Features Guide:** Hoverable information cards outlining the significance of all 11 wine attributes.

### 2. Prediction Portal (`pages/1_Prediction.py`)
- **Single Wine Analysis:** Input chemical levels with sliders/numbers. Supports:
  - **🎲 Random Sample Autofill:** Instantly loads a random sample from the dataset for quick testing.
  - **🔄 Input Reset:** Reverts all input fields back to standard baseline defaults.
  - **📄 Report Downloader:** Generates and downloads a clean text-based analysis report of the prediction.
- **Batch CSV Analysis:** Upload a CSV file of wine samples. Predicts quality scores and categories for all rows, generates a count chart, and provides a CSV downloader for predicted outputs.
- **Session History:** Tracks all predictions made during the current browser session.

### 3. Interactive Dashboard (`pages/2_Dashboard.py`)
- Plotly pie chart of class distributions.
- Feature correlation matrix heatmap.
- Relationship charts (Alcohol and Volatile Acidity boxplots relative to Quality).
- Feature Importance chart showing what chemical factors drive the predictions.
- Dynamic Distribution Histograms for custom variables.

### 4. Model Information (`pages/3_Model_Information.py`)
- Full Classification Report containing Precision, Recall, F1 Score, and Support.
- Interactive Confusion Matrix Heatmap.
- Multi-class ROC (Receiver Operating Characteristic) curve plotting true positive rate vs false positive rate for each class, including AUC scores.

---

## 🎨 Design Colors & Styling
- **Background:** `#0E1117`
- **Card Panel:** `#1E293B` (with transparent alpha + blur: `rgba(30, 41, 59, 0.45)`)
- **Primary Accent:** `#8B0000` (Wine Red)
- **Secondary Accent:** `#FFB703` (Amber Gold)
- **Typography:** `Outfit` (sans-serif) for body and `Playfair Display` (serif) for titles/headers.
- Styling elements include hover scaling (`transform: translateY(-4px)`), neon red glows on active buttons, and custom badges.
