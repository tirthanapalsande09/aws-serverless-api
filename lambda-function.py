
import json

def lambda_handler(event, context):

    # Get query parameters from API Gateway
    params = event.get("queryStringParameters") or {}

    # Get the user's name
    name = params.get("name", "Guest")

    # Create response
    response = {
        "message": f"Hello {name}!",
        "status": "Success",
        "service": "AWS Lambda",
        "project": "Serverless API"
    }

    # Return response to API Gateway
    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps(response)
    }
