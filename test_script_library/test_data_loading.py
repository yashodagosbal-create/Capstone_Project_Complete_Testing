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

class TestDataLoading:
 ''''''''
 def test_data_transformation_filter_sales(self,connect_to_mysql_db):
     try:
         test_case_name = inspect.currentframe().f_code.co_name
         actual_query = """select product_id,month,year from edw_retail_reporting.monthly_sales_summary order by product_id"""
         expected_query = """select product_id,month,year from edw_retail_reporting.monthly_sale_summary order by product_id"""
         verify_expected_result_as_database_to_actual_database_table(test_case_name, expected_query,connect_to_mysql_db,
                                                                     actual_query,connect_to_mysql_db)
     except Exception as e:
         logger.error(f"error while stage extraction")
'''''
 def test_data_transforamtion_fact_sales(self,connect_to_mysql_db):
     try:
         test_case_name = inspect.currentframe().f_code.co_name
         actual_query = """select fs.sales_id,fs.sale_date,
                      p.product_id from edw_retail_reporting.filtered_sale as fs
                     inner join edw_retail_reporting.stag_product as p on fs.product_id=p.product_id """
         expected_query ="""select sales_id,sale_date,product_id from edw_retail_reporting.fact_sales"""
         verify_expected_result_as_database_to_actual_database_table(test_case_name, expected_query,connect_to_mysql_db,actual_query,connect_to_mysql_db)
     except Exception as e:
       logger.error(f"error while stage extraction")
'''''