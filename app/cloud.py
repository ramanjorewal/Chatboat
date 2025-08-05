import boto3
import os
import datetime

LOG_TABLE = os.environ.get("LOG_TABLE", "rag_chat_logs")


def log_interaction(user, question, answer, source):
    client = boto3.resource("dynamodb")
    table = client.Table(LOG_TABLE)
    table.put_item(
        Item={
            "user_id": user.get("username", "anonymous"),
            "timestamp": datetime.datetime.utcnow().isoformat(),
            "question": question,
            "answer": answer,
            "source": source,
        }
    )
