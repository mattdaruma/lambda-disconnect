import boto3
import json

TABLE_NAME = 'moyabe-connections'
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table(TABLE_NAME)

def lambda_handler(event, context):
    print("disconnect event:", event)
    connection_id = event.get('requestContext', {}).get('connectionId')

    if connection_id:
        try:
            table.delete_item(Key={'connectionId': connection_id})
            print(f"Successfully deleted connection {connection_id}")
        except Exception as e:
            print(f"Error deleting connection: {e}")
            return {'statusCode': 500, 'body': 'Internal server error'}

    return {
        'statusCode': 200,
        'body': json.dumps('Disconnected.')
    }