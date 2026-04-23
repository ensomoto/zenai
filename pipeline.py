from zenml import pipeline
from steps import load_data, train_model, save_model

@pipeline
def training_pipeline():
    df = load_data()
    model = train_model(df)
    save_model(model)

if __name__ == "__main__":
    training_pipeline()