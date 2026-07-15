import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score
from joblib import dump

# Load dataset
df = pd.read_excel("flood dataset.xlsx")

# Features and target
X = df.drop("flood", axis=1)
y = df["flood"]

# Train/Test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Scale features
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Train model
model = XGBClassifier(
    random_state=42,
    eval_metric="logloss"
)

model.fit(X_train, y_train)

# Accuracy
pred = model.predict(X_test)
acc = accuracy_score(y_test, pred)

print("Accuracy :", round(acc * 100, 2), "%")

# Save model and scaler
dump(model, "floods.save")
dump(scaler, "transform.save")

print("Saved floods.save")
print("Saved transform.save")