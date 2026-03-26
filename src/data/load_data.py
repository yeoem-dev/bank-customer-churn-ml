import requests
import zipfile
import os
import logging

logger = logging.getLogger(__name__)

def load_bank_cust_churn():
    logging.basicConfig(level=logging.INFO)
    url = "https://www.kaggle.com/api/v1/datasets/download/radheshyamkollipara/bank-customer-churn"
    zip_path = "../../data/raw/bank-customer-churn.zip"
    extract_path = "../../data/raw"

    # Download
    response = requests.get(url)
    with open(zip_path, "wb") as f:
        f.write(response.content)
    logger.info('Download Success')

    # Unzip
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(extract_path)
    logger.info('Unzip Success')


    # Delete zip
    os.remove(zip_path)
    logger.info('Deletion Success')



if __name__ == '__main__':
    load_bank_cust_churn()