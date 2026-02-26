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


def verify_expected_result_as_database_to_actual_database_table(test_case_name, expected_query, connect_to_mysql_db,
                                                                actual_query, connect_to_mysql_db1):
    pass


class TestDataTransformation:
 def test_data_transformation_filter_sales(self,connect_to_mysql_db):
     try:
         test_case_name = inspect.currentframe().f_code.co_name
         actual_query = """select * from filtered_sale"""
         expected_query = """select * from stag_sales where sale_date > '2023-09-03"""
         verify_expected_result_as_database_to_actual_database_table(test_case_name, expected_query,connect_to_mysql_db,
                                                                     actual_query,connect_to_mysql_db)
     except Exception as e:
         logger.error(f"error while stage extraction")

 def test_data_transformation_filter_Hihg_sales(self,connect_to_mysql_db):
     try:
         test_case_name = inspect.currentframe().f_code.co_name
         actual_query = """select * from filtered_sale where region='High'"""
         expected_query = """select * from filtered_sale"""
         verify_expected_result_as_database_to_actual_database_table(test_case_name, expected_query,connect_to_mysql_db,
                                                                     actual_query,connect_to_mysql_db)
     except Exception as e:
         logger.error(f"error while stage extraction")