from transformers import pipeline
import json

# Loaded once at cold start — cache model on EBS
classifier = pipeline("text-classification", model="distilbert-base-uncased-finetuned-sst-2-english")

def handler(event, context):
    body = json.loads(event.get("body", "{}"))
    text = body.get("text", "")
    result = classifier(text)
    return {"statusCode": 200, "body": json.dumps(result)}