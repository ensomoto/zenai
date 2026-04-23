import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import pickle, os
from zenml import step

@step
def load_data() -> pd.DataFrame:
    # Replace with your own CSV or data source
    from sklearn.datasets import load_iris
    iris = load_iris(as_frame=True)
    df = iris.frame
    return df

@step
def train_model(df: pd.DataFrame) -> RandomForestClassifier:
    X = df.drop(columns=["target"])
    y = df["target"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
    model = RandomForestClassifier(n_estimators=100)
    model.fit(X_train, y_train)
    acc = accuracy_score(y_test, model.predict(X_test))
    print(f"Accuracy: {acc:.4f}")
    return model

@step
def save_model(model: RandomForestClassifier) -> None:
    os.makedirs("/opt/ml/model", exist_ok=True)
    with open("/opt/ml/model/model.pkl", "wb") as f:
        pickle.dump(model, f)
    print("Model saved to /opt/ml/model/model.pkl")