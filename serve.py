from datadog_lambda.metric import lambda_metric
import pickle, json, numpy as np, time

with open("/opt/ml/model/model.pkl", "rb") as f:
    model = pickle.load(f)

def handler(event, context):
    body = json.loads(event.get("body", "{}"))
    features = body.get("features")

    start = time.time()
    predictions = model.predict(np.array(features)).tolist()
    latency = (time.time() - start) * 1000

    # Custom metrics visible in Datadog
    lambda_metric("ml.inference.latency", latency, tags=["model:random_forest"])
    lambda_metric("ml.inference.requests", 1, tags=["model:random_forest"])

    return {"statusCode": 200, "body": json.dumps({"predictions": predictions})}