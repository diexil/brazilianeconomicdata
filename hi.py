import sys
import json
from google.cloud import storage
from csv import DictReader
from io import StringIO

def create_storage_client():

    try:
        client = storage.Client()
        print("Connection established successfully.")
        return client
    except Exception as e:
        print(f"Error establishing connection: {e}")
        return None

def read_blob(blob_name, bucket_name):
    client = create_storage_client()
    bucket = client.bucket(bucket_name)
    blob = bucket.blob(blob_name)
    content = blob.download_as_text()
    return content

def parse_indicators(content):

    try:
        csv_data = StringIO(content)
        reader = DictReader(csv_data)
        data_list = list(reader)
        #json_data = json.dumps(data_list, indent=2)
        print("Indicators parsed successfully.")
        return data_list
    except Exception as e:
        print(f"Error parsing indicators: {e}")
        sys.exit(1)

def main():

    if len(sys.argv) < 3:
        print("Usage: python hi.py bucket_name blob_name")
        sys.exit(1)

    content = read_blob(sys.argv[2], sys.argv[1])

    print("Blob content read successfully.")
    print(content)

    indicators = parse_indicators(content)
    print(indicators)

if __name__ == "__main__":
    main()