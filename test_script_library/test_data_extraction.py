import inspect
import pytest
import pandas as pd
from sqlalchemy import create_engine
import logging
import oracledb
import pymysql

from common_utilities.utilities import *

from config.etl_configuration import *
# logging configuration
logging.basicConfig(
    filename="logs/etl_process.log",
    filemode='a',
    format='%(asctime)s-%(levelname)s-%(message)s',
    level =logging.INFO
)
logger = logging.getLogger(__name__)
# database connection
oracle_conn = create_engine(f"oracle+oracledb://{ORACLE_USER}:{ORACLE_PASSWORD}@{ORACLE_HOST}:{ORACLE_PORT}/{ORACLE_SERVICE}")
mysql_conn = create_engine(f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DATABASE}")




        @pytest.mark.skip
        def test_data_extraction_from_store_data_to_stage(self):
            try:
                test_case_name = inspect.currentframe().f_code.co_name
                actual_query = """select * from PROJECT.stag_stores"""
                expected_query = """select * from stores"""
                verify_expected_result_as_database_to_actual_database_table(test_case_name, expected_query, oracle_conn,
                                                                            actual_query, mysql_conn)
            except Exception as e:
                logger.error(f"error while store extraction")

    '''''''''''
    @pytest.mark.skip(Traditional method for testing each file)
    def test_data_extraction_from_product_data_to_stage(self):
        df_expected = pd.read_csv("test_data/product_data.csv")
        df_actual = pd.read_sql("select * from edw_retail_reporting.stag_product",mysql_conn)
        assert df_expected.equals(df_actual),"product_data extrac not happened correctly"
        pass
    '''''''''''