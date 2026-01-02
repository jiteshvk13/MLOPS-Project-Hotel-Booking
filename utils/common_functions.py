import os
import yaml
from src.logger import get_logger
from src.custom_exception import CustomException
import yaml
import pandas as pd


logger = get_logger(__name__)


def read_yaml(file_path: str) -> dict:
    """
    Reads a YAML file and returns its content as a dictionary.
    """
    try:
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"YAML file not found: {file_path}")

        with open(file_path, "r") as yaml_file:
            config = yaml.safe_load(yaml_file)

        logger.info("YAML file read successfully")
        return config

    except Exception as e:
        logger.error("Error while reading YAML file")
        raise CustomException("Failed to Read Yaml File", e)


def load_data(path):
    try:
        logger.info("Loading the Data")
        return pd.read_csv(path)
    except Exception as e:
        logger.error(f"Error Loading the Data {e}")
        raise CustomException("Failed to Load the Data")
