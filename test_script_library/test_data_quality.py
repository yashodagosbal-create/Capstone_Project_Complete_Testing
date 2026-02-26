import inspect
import pytest
import pandas as pd
from sqlalchemy import create_engine
import logging
import oracledb
import pymysql

from common_utilities.utilities import *

from config.etl_configuration import *
from conftest import connect_to_mysql_db

# logging configuration
logging.basicConfig(
    filename="logs/etl_process.log",
    filemode='a',
    format='%(asctime)s-%(levelname)s-%(message)s',
    level =logging.INFO
)
logger = logging.getLogger(__name__)

class TestDataQuality():

#foreign key check
    def test_check_foreign_key(self):
        try:
            test_case_name = inspect.currentframe().f_code.co_name
            logger.info(f"checking refrential intergrity")
            df_source = """select * from fact_sales"""
            df_target = """select * from stag_product"""
            df_not_matched = check_refrential_intergrity(
                source_db_conn: connect_to_mysql_db(),
                target_db_conn:connect_to_mysql_db(),
                source_query:df_source,
                target_query:df_target,
                key_columns:"product_id",
                csv_path: "csv_path/not_matching.csv")
            assert df_not_matched.empty() == True
        except Exception as e:
            logger.error(f"error occur while checking null values in column")
            pytest.fail()




