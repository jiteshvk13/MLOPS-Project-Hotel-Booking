import os
import pandas as pd
from sklearn.model_selection import train_test_split
from src.logger import get_logger
from src.custom_exception import CustomException
from utils.common_functions import read_yaml

from config.paths_config import *

logger = get_logger(__name__)


class DataIngestion:
    def __init__(self):
        self.raw_input_path = os.path.join("notebook", "data.csv")
        self.config = read_yaml(CONFIG_PATH)

    def initiate_data_ingestion(self):
        logger.info("Starting Data Ingestion")

        try:
            # Read Raw Input Data
            if not os.path.exists(self.raw_input_path):
                raise FileNotFoundError(f"Raw Data not Found at {self.raw_input_path}")

            df = pd.read_csv(self.raw_input_path)
            logger.info("Raw Data Loaded Succesfully")

            # Create Artifacts Directory
            os.makedirs(RAW_DIR, exist_ok=True)

            # Save Raw Data
            df.to_csv(RAW_FILE_PATH, index=False)
            logger.info(f"Raw data saved at {RAW_FILE_PATH}")

            # Read Parameter from yaml
            test_size = self.config["data_ingestion"]["test_size"]
            random_state = self.config["data_ingestion"]["random_state"]

            # Train_test_Split

            train_data, test_data = train_test_split(
                df, test_size=test_size, random_state=random_state
            )

            # Save Train and the test Data
            train_data.to_csv(TRAIN_FILE_PATH, index=False)
            test_data.to_csv(TEST_FILE_PATH, index=False)

            logger.info("Train and test data saved successfully")
            logger.info("Data Ingestion completed")

            return TRAIN_FILE_PATH, TEST_FILE_PATH

        except Exception as e:
            logger.error("Error Occured During Data Ingestion")
            raise CustomException("Data Ingestion Failed", e)


if __name__ == "__main__":
    ingestion = DataIngestion()
    ingestion.initiate_data_ingestion()
