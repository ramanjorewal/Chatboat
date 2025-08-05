import boto3
import hashlib
import os

USER_TABLE = os.environ.get("USER_TABLE", "rag_users")


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def create_user(username, email, password):
    client = boto3.resource("dynamodb")
    table = client.Table(USER_TABLE)
    table.put_item(
        Item={
            "username": username,
            "email": email,
            "password_hash": hash_password(password),
        }
    )


def authenticate_user(username, password):
    client = boto3.resource("dynamodb")
    table = client.Table(USER_TABLE)
    resp = table.get_item(Key={"username": username})
    user = resp.get("Item")
    if user and user["password_hash"] == hash_password(password):
        return user
    return None


def get_current_user():
    return {"username": "anonymous", "email": ""}
