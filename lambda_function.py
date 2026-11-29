import boto3
import urllib.parse
from io import BytesIO
from PIL import Image

s3 = boto3.client('s3')
DEST_BUCKET = 'avelyk-image-thumbnails-demo'

def lambda_handler(event, context):
    source_bucket = event['Records'][0]['s3']['bucket']['name']
    raw_key = event['Records'][0]['s3']['object']['key']
    file_key = urllib.parse.unquote_plus(raw_key)
    
    print(f"New image detected: {file_key} in {source_bucket}")
    
    response = s3.get_object(Bucket=source_bucket, Key=file_key)
    image_data = response['Body'].read()
    
    with Image.open(BytesIO(image_data)) as img:
        img.thumbnail((300, 300))
        
        buffer = BytesIO()
        img_format = img.format if img.format else 'JPEG'
        img.save(buffer, format=img_format)
        buffer.seek(0)
        
        new_key = f"thumb-{file_key}"
        s3.put_object(
            Bucket=DEST_BUCKET,
            Key=new_key,
            Body=buffer,
            ContentType=response['ContentType']
        )
        
    print(f"Success! Saved {new_key} to {DEST_BUCKET}")
    return {'statusCode': 200, 'body': f"Resized {file_key}"}
