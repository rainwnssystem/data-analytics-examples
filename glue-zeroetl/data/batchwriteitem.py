import boto3
import uuid
import json

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('users')

data = open('users.json')
users = json.load(data)

with table.batch_writer() as batch:
    for user in users:
        batch.put_item(
            Item={
                'user_id': user['user_id'],
                'username': user['name'],
                'email': user['email']
            }
        )