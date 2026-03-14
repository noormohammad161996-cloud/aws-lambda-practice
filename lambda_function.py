import json

def lambda_handler(event, context):

    data = {
        "message": "Hello Noor Mohammad!",
        "course": "DevOps",
        "service": "AWS Lambda"
    }

    return {
        'statusCode': 200,
        'body': json.dumps(data)
    }
