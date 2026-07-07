import os
import urllib.request
import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, precision_recall_fscore_support, roc_curve, auc
from sklearn.preprocessing import label_binarize

# Setup directories
os.makedirs('dataset', exist_ok=True)
os.makedirs('models', exist_ok=True)

DATASET_PATH = os.path.join('dataset', 'winequality-red.csv')
DATASET_URL = "https://archive.ics.uci.edu/ml/machine-learning-databases/wine-quality/winequality-red.csv"

def download_dataset():
    print(f"Downloading dataset from {DATASET_URL}...")
    try:
        urllib.request.urlretrieve(DATASET_URL, DATASET_PATH)
        print("Dataset downloaded successfully.")
    except Exception as e:
        print(f"Error downloading dataset: {e}")
        # Fallback to pandas direct read in case of network issues
        df = pd.read_csv(DATASET_URL, sep=';')
        df.to_csv(DATASET_PATH, sep=';', index=False)
        print("Dataset fetched and saved via pandas fallback.")

def train_and_evaluate():
    # Load dataset
    if not os.path.exists(DATASET_PATH):
        download_dataset()
        
    print("Loading dataset...")
    df = pd.read_csv(DATASET_PATH, sep=';')
    
    print(f"Dataset loaded. Shape: {df.shape}")
    print("Checking for missing values...")
    missing_vals = df.isnull().sum().sum()
    print(f"Total missing values: {missing_vals}")
    
    # Handle missing values if any (redundancy)
    if missing_vals > 0:
        df = df.dropna()
        print("Missing values dropped.")
        
    # Split features and target
    X = df.drop(columns=['quality'])
    y = df['quality']
    
    # Split into train and test sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=42, stratify=y)
    print(f"Train set: {X_train.shape}, Test set: {X_test.shape}")
    
    # Fit StandardScaler
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train Random Forest Classifier
    print("Training Random Forest Classifier...")
    model = RandomForestClassifier(n_estimators=200, random_state=42, class_weight='balanced')
    model.fit(X_train_scaled, y_train)
    
    # Predict on test set
    y_pred = model.predict(X_test_scaled)
    y_pred_proba = model.predict_proba(X_test_scaled)
    
    # Evaluate
    accuracy = accuracy_score(y_test, y_pred)
    conf_matrix = confusion_matrix(y_test, y_pred)
    class_report = classification_report(y_test, y_pred, output_dict=True)
    
    print(f"Accuracy: {accuracy:.4f}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    
    # Calculate ROC Curve & AUC for multi-class using One-vs-Rest approach
    classes = sorted(y.unique())
    y_test_bin = label_binarize(y_test, classes=classes)
    n_classes = len(classes)
    
    roc_data = {}
    for i, c in enumerate(classes):
        fpr, tpr, _ = roc_curve(y_test_bin[:, i], y_pred_proba[:, i])
        roc_auc = auc(fpr, tpr)
        roc_data[int(c)] = {
            'fpr': fpr.tolist(),
            'tpr': tpr.tolist(),
            'auc': float(roc_auc)
        }
    
    # Feature Importances
    feature_importances = dict(zip(X.columns, model.feature_importances_))
    
    # Save model and scaler
    print("Saving model and scaler...")
    joblib.dump(model, os.path.join('models', 'model.pkl'))
    joblib.dump(scaler, os.path.join('models', 'scaler.pkl'))
    
    # Save evaluation results for dashboard/model info page
    eval_results = {
        'accuracy': accuracy,
        'confusion_matrix': conf_matrix,
        'classification_report': class_report,
        'feature_importances': feature_importances,
        'roc_data': roc_data,
        'classes': classes,
        'total_records': len(df),
        'total_features': len(X.columns),
        'missing_values': int(missing_vals)
    }
    joblib.dump(eval_results, os.path.join('models', 'eval_results.pkl'))
    print("Model training pipeline completed successfully.")

if __name__ == '__main__':
    train_and_evaluate()
