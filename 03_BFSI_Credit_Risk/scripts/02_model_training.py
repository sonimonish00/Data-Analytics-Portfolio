import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.metrics import classification_report, roc_auc_score, recall_score
import warnings
warnings.filterwarnings('ignore')

# Determine the absolute directory where this Python script is currently located
script_dir = os.path.dirname(os.path.abspath(__file__))

print("1. Loading data...")
# Build the absolute path for the input file relative to the script's directory
csv_file_path = os.path.join(script_dir, '../data/processed/filtered_loans.csv')

# Debug print to show exactly where Python is looking for the file
print(f"Looking for file at: {os.path.abspath(csv_file_path)}")

df = pd.read_csv(csv_file_path)
# creating a copy of the dataframe for tableau export
df_tableau = df.copy()

print("2. Handling Missing Values (Strategic Imputation)...")
# Fill missing values in numerical columns with Median
num_cols = df.select_dtypes(include=['float64', 'int64']).columns
df[num_cols] = df[num_cols].fillna(df[num_cols].median())

# Fill missing values in text (categorical) columns with 'Unknown' (if any text columns exist)
cat_cols = df.select_dtypes(include=['object']).columns
if len(cat_cols) > 0:
    df[cat_cols] = df[cat_cols].fillna('Unknown')

print("3. Feature Engineering (New Columns)...")
# New feature: Income to Loan Ratio
if 'annual_inc' in df.columns and 'loan_amnt' in df.columns:
    df['income_to_loan'] = df['annual_inc'] / df['loan_amnt']

print("4. Categorical Encoding (One-Hot Encoding)...")
# Convert remaining text columns (grade, purpose, etc.) into 0/1 (Dummies)
if len(cat_cols) > 0:
    df = pd.get_dummies(df, columns=cat_cols, drop_first=True)

print("5. Separating Features (X) and Target (y) & Cleaning Column Names...")
# loan_default is our target, which came from SQL as 0 and 1
X = df.drop(columns=['loan_default'])
y = df['loan_default']

# FIX: Remove special characters from column names that XGBoost rejects
X.columns = X.columns.str.replace(r'[\[\]<>]', '_', regex=True)

print("6. Train/Test Split (80/20)...")
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

print("7. Data Scaling (Required for Logistic Regression)...")
# Logistic Regression requires features to be on the same scale
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print("8. Training and Evaluating 3 Models...")
# Defaulters are only 10-15%, so telling the model to focus more on them (Penalty)
ratio = float(y_train.value_counts()[0]) / y_train.value_counts()[1]

# Dictionary of our 3 models
# we've calculated other metrics like F1, Precision, Recall, and ROC-AUC during testing, but have included only ROC-AUC and Recall in the final output for simplicity.
models = {
    "Logistic Regression (Basic)": LogisticRegression(class_weight='balanced', random_state=42, max_iter=1000),
    "Random Forest (Strength)": RandomForestClassifier(class_weight='balanced', random_state=42, n_estimators=100, n_jobs=-1),
    "XGBoost (Best Performance)": XGBClassifier(scale_pos_weight=ratio, random_state=42, eval_metric='logloss')
}

best_model = None
best_roc_auc = 0
best_model_name = ""

for name, model in models.items():
    print(f"\n-> Training {name}... (Please wait)")
    
    # Logistic Regression uses scaled data, others use regular data
    if "Logistic" in name:
        model.fit(X_train_scaled, y_train)
        y_prob = model.predict_proba(X_test_scaled)[:, 1]
        y_pred = model.predict(X_test_scaled)
    else:
        model.fit(X_train, y_train)
        y_prob = model.predict_proba(X_test)[:, 1]
        y_pred = model.predict(X_test)
        
    roc_auc = roc_auc_score(y_test, y_prob)
    recall = recall_score(y_test, y_pred)
    
    print(f"ROC-AUC Score: {roc_auc:.4f} | Recall (Defaulters Caught): {recall:.4f}")
    
    # Save the model with the highest ROC-AUC score
    if roc_auc > best_roc_auc:
        best_roc_auc = roc_auc
        best_model = model
        best_model_name = name

print(f"\n🏆 Best Model: {best_model_name} (ROC-AUC: {best_roc_auc:.4f})")

print("\n9. Generating Risk Score for Tableau...")
# If Logistic Regression won, we must scale the entire X dataset before predicting
if "Logistic" in best_model_name:
    X_final = scaler.transform(X)
else:
    X_final = X

# Extract risk score from 0 to 100% using the BEST model
df_tableau['risk_score'] = best_model.predict_proba(X_final)[:, 1]

# Apply the absolute path fix to the export destination as well
output_path = os.path.join(script_dir, '../data/processed/tableau_ready_data.csv')
df_tableau.to_csv(output_path, index=False)

print(f"✅ 'tableau_ready_data.csv' successfully saved at: {os.path.abspath(output_path)}!")