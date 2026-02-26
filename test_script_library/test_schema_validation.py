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

class TestSchemaValidation:
 '''''''''
    def test_schema_validation(self, connect_to_mysql_db):

        expected_table_list = [
            "fact_sales",
            "filtered_sale",
            "monthly_sale_summary",
            "sales_with_details"
        ]
        try:
          missing_tables_list = database_table_exist(
            connect_to_mysql_db,
            expected_table_list,
            "edw_retail_reporting"
             )

          assert len(missing_tables_list) == 0, f"Missing tables: {missing_tables_list}"
        except Exception as e:
            logger.error(e)
            pytest.fail("Schema validation failed")
    '''''

 class TestSchemaValidation:

     def test_table_columns(self, connect_to_mysql_db):
         query = "SHOW COLUMNS FROM stag_sales"

         df = pd.read_sql(query, connect_to_mysql_db)

         actual_columns = list(df["Field"])

         expected_columns = [
             "sales_id",
             "product_id",
             "sale_date"
         ]

         assert set(actual_columns) == set(expected_columns)

