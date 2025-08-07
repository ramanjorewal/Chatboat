import boto3
import datetime
import config

dynamodb = boto3.resource('dynamodb', region_name=config.AWS_REGION)
table = dynamodb.Table(config.DYNAMODB_TABLE)

def log_interaction(user_id, session_id, question, answer, sources):
    table.put_item(Item={
        'user_id': user_id,
        'session_id': session_id,
        'timestamp': datetime.datetime.utcnow().isoformat(),
        'question': question,
        'answer': answer,
        'sources': sources
    })
