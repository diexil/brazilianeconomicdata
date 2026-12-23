import sys
from google.cloud import storage
from csv import DictReader
from io import StringIO

frequency_list = ['daily', 'business_day', 'weekly', 'monthly', 'quarterly', 'semiannual', 'annual']
unit_list = ['percent_year', 'percent_day', 'percent_month']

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

def is_integer_and_positive(valor):
    try:
        return int(valor) > 0
    except (ValueError, TypeError):
        return False

def check_indicators(indicators):

    print("Checking indicators...\n")

    for line in indicators:

        if(not line['series_id'] or not line['name'] or not line['frequency'] or not line['unit'] or not line['active']):
            print(f"Missing data in line: {line}")
            return False

        if(not is_integer_and_positive(line['series_id'])):
            print(f"Invalid series_id: {line}")
            return False

        if(line['frequency'] not in frequency_list):
            print(f"Invalid frequency: {line}")
            return False

        if(line['unit'] not in unit_list):
            print(f"Invalid unit: {line}")
            return False

        if(line['active'].lower() not in ['true', 'false']):
            print(f"Invalid active value: {line}")    
            return False

    print("\nIndicator checked successfully.\nChecking duplicates...\n")

    seen_ids = set()

    for line in indicators:
        series_id = int(line['series_id'])

        if series_id in seen_ids:
            print(f"Duplicate series_id: {series_id}")
            return False

        seen_ids.add(series_id)

    print("No duplicate indicators found.")
    return True

def main():

    if len(sys.argv) < 3:
        print("Usage: python config.py bucket_name blob_name")
        sys.exit(1)

    content = read_blob(sys.argv[2], sys.argv[1])

    print("Blob content read successfully.")
    print(content)

    indicators = parse_indicators(content)
    print(indicators)

    if not check_indicators(indicators):
        sys.exit(1)

if __name__ == "__main__":
    main()