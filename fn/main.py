import json, os
def handler(event, context):
    return {"source": "git", "rev": "r1", "env": os.environ.get("E2E3_FN", ""), "sm": os.environ.get("E2E_SM_KEY", ""), "path": event["path"], "src": event.get("source", "http")}
