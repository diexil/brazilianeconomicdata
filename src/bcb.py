import sys
import requests

# this file is responsible for extracting data from the bcb's public api

def get_series_data(series_id, initial_date, final_date):
    url = f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{series_id}/dados?formato=json&dataInicial={initial_date}&dataFinal={final_date}"

    try:
        response = requests.get(url, timeout = 10)
        response.raise_for_status() 
        data = response.json()
        return data
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data for series_id {series_id}: {e}")
        raise

def main():

    if len(sys.argv) < 4:
            print("Usage: python bcb.py code inital_date(dd/mm/yyyy) final_date(dd/mm/yyyy)")
            sys.exit(1)


    series_id = sys.argv[1]
    initial_date = sys.argv[2]
    final_date = sys.argv[3]

    data = get_series_data(series_id, initial_date, final_date)
    print(data)

if __name__ == "__main__":
    main()
