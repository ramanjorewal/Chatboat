import boto3
import os
import datetime

LOG_TABLE = os.environ.get("LOG_TABLE", "rag_chat_logs")


def log_interaction(user, question, answer, source):
    """Log interaction to AWS DynamoDB if configured, otherwise skip silently"""
    try:
        # Check if AWS credentials are configured
        if not os.getenv("AWS_ACCESS_KEY_ID") or not os.getenv("AWS_SECRET_ACCESS_KEY"):
            print("AWS credentials not configured, skipping logging")
            return
            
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
    except Exception as e:
        print(f"Logging failed (non-critical): {e}")
        # Don't raise the exception, just log it
