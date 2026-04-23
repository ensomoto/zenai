import pickle, json, numpy as np

# Model loaded once at cold start
with open("/opt/ml/model/model.pkl", "rb") as f:
    model = pickle.load(f)

def handler(event, context):
    body = json.loads(event.get("body", "{}"))
    features = body.get("features")  # expects a list of lists

    if not features:
        return {"statusCode": 400, "body": json.dumps({"error": "No features provided"})}

    predictions = model.predict(np.array(features)).tolist()
    return {
        "statusCode": 200,
        "body": json.dumps({"predictions": predictions})
    }