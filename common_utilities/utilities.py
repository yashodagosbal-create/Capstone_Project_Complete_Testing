import os
import unittest
import pytest
import pandas as pd
from sqlalchemy import create_engine
import logging
import oracledb
import pymysql
from config.etl_configuration import *
from conftest import *
from common_utilities.utilities import *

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


'''''''''
def verify_expected_result_as_file_to_actual_result_as_database_table(file_path,file_type,db_conn,table_name,test_case_name):
    try:
        if file_type == "csv":
            df_expected = pd.read_csv(file_path)
        elif file_type == "json":
            df_expected = pd.read_json(file_path)
        elif file_type == "xml":
            df_expected = pd.read_xml(file_path,xpath=".//item")
        else:
            raise ValueError(f"File type {file_type} is not supported")
        logger.info(f"expected_result_as_file_to_actual_result_as_database_table:{test_case_name}")

        query_actual = f"select * from {table_name}"
        df_actual = pd.read_sql(query_actual, mysql_conn)
        logger.info(f"actual_result_as_database_table:{df_actual}")

        assert df_actual.equals(df_expected), "actual_result_as_database_table not happened correctly"
    except Exception as e:
        logger.error(f"file path/file type not valid ")

def verify_expected_result_as_database_to_actual_database_table(test_case_name,  query_actual, db_conn, query_expected=None,
                                                                      db_expected=None):
    try:
        df_expected = pd.read_sql(query_expected, mysql_conn).astype(str)
        logger.info(f"expected_result_as_Database :{df_expected}")

        df_actual = pd.read_sql(query_actual, mysql_conn).astype(str)
        logger.info(f"actual_result_as_database_table:{df_actual}")

        assert df_actual.equals(df_expected), "actual_result_as_database_table not happened correctly"
    except Exception as e:
        logger.error(f"file path/file type not valid ")
        pytest.fail()

# DB mysql to DB oracle compare for store table
def verify_expected_result_as_database_to_actual_database_table(test_case_name,query_expected,db_expected,
                                                                query_actual,db_actual):
    try:
        df_expected = pd.read_sql(query_expected, db_expected)
        logger.info(f"expected_result_as_Database :{df_expected}")

        df_actual = pd.read_sql(query_actual, db_actual)
        logger.info(f"actual_result_as_database_table:{df_actual}")

        assert df_actual.equals(df_expected), "actual_result_as_database_table not happened correctly"
    except Exception as e:
        logger.error(f"file path/file type not valid ")
        pytest.fail()
        
'''''
#Utilies for schema validation

def database_table_exist(db_conn,expected_table_list,db_name):
    query = f"""select TABLE_NAME FROM INFORMATION_SCHEMA.TABLES where TABLE_SCHEMA = '{db_name}';"""
    df=pd.read_sql(query,db_conn)
    actual_table_list = df['TABLE_NAME'].tolist()
    logger.info(f"actual_table_list:{actual_table_list}")
    missing_table_list = []
    for tbl in expected_table_list:
        if tbl not in actual_table_list:
            missing_table_list.append(tbl)
    return missing_table_list

#Utilies for column name validation

def column_name_exist(db_conn,expected_column_name_list,table_name):
    query = f"""select COLUMN_NAME FROM INFORMATION_SCHEMA.COLUMNS where TABLE_SCHEMA = '{table_name}';"""
    df=pd.read_sql(query,db_conn)
    actual_column_name_list = df['COLUMN_NAME'].tolist()
    logger.info(f"actual_column_name_list:{actual_column_name_list}")
    missing_column_name_list = []
    for col in expected_column_name_list:
        if col not in actual_column_name_list:
            missing_column_name_list.append(col)
    return missing_column_name_list

#Data quality check for duplicate check

def check_for_duplicates_specific_in_file(file_path,file_type,column_name):
    try:
        if file_type == "csv":
            df = pd.read_csv(file_path)
        elif file_type == "json":
            df = pd.read_json(file_path)
        elif file_type == "xml":
            df = pd.read_xml(file_path, xpath=".//item")
        else:
            raise ValueError(f"File type {file_type} is not supported")
        logger.info(f"the data in the fileis {df}")

        if df[column_name].duplicated().any() == True:
            return False
        else:
            return True
    except Exception as e:
        logger.error(f"file path/file type not valid ")
        pytest.fail()

def check_for_duplicates_across_file(file_path, file_type):
        try:
            if file_type == "csv":
                df = pd.read_csv(file_path)
            elif file_type == "json":
                df = pd.read_json(file_path)
            elif file_type == "xml":
                df = pd.read_xml(file_path, xpath=".//item")
            else:
                raise ValueError(f"File type {file_type} is not supported")
            logger.info(f"the data in the fileis {df}")

            if df.duplicated().any() == True:
                return False
            else:
                return True
        except Exception as e:
            logger.error(f"file path/file type not valid ")
            pytest.fail()


def check_for_duplicates_across_tables(db_conn,table_name):

    try:
        logger.info(f"table_name:{table_name}")
        query = f"""select * from {table_name}; """
        df=pd.read_sql(query,connect_to_mysql_db)
        logger.info(f"actual_result_as_database_table:{df}")
        if df.duplicated().any() == True:
            return True
        else:
            return False
    except Exception as e:
        logger.error(f"file path/file type not valid ")
        pytest.fail()
#File existance check

def check_for_file_exist(file_path):
    try:
        logger.info(f"file_path:{file_path}")
        if os.path.isfile(file_path)== True:
            return False

    except Exception as e:
        logger.error(f"file path/file type not valid ")
        pytest.fail()


def check_for_file_size(file_size):
    try:
        logger.info(f"file_path:{file_size}")
        if os.path.getsize(file_size) != 0:
            return True
        else:
            return False

    except Exception as e:
        logger.error(f"file exist but no data ")
        pytest.fail()

#Check fro null values

def check_for_null_values_for_column(file_path, file_type,column_name):
        try:
            if file_type == "csv":
                df = pd.read_csv(file_path)
            elif file_type == "json":
                df = pd.read_json(file_path)
            elif file_type == "xml":
                df = pd.read_xml(file_path, xpath=".//item")
            else:
                raise ValueError(f"File type {file_type} is not supported")
            logger.info(f"the data in the fileis {df}")
            if df[column_name].isnull().values.any() == True:
                return False
        except Exception as e:
         logger.error(f"file path/file type not valid ")
         pytest.fail()


def check_for_null_values_for_files(file_path, file_type):
    try:
        if file_type == "csv":
            df = pd.read_csv(file_path)
        elif file_type == "json":
            df = pd.read_json(file_path)
        elif file_type == "xml":
            df = pd.read_xml(file_path, xpath=".//item")
        else:
            raise ValueError(f"File type {file_type} is not supported")

        logger.info(f"The data in the file is:\n{df}")

        # Check for null values
        if df.isnull().values.any():
            return False
        else:
            return True

    except Exception as e:
        logger.error(f"File path or file type not valid: {e}")
        pytest.fail(str(e))

#Foreign key check utility

def check_refrential_intergrity(source_db_conn,target_db_conn,source_query,target_query,key_columns,csv_path):
        try:
            df_source = pd.read_sql_query(source_query,source_db_conn)
            df_target = pd.read_sql_query(target_query,target_db_conn)
            df_not_matching = df_source[~df_source['key_columns'].isin(df_target['key_columns'])]
            df_not_matching.to_csv("csv_path/not_matching.csv",index=False)
            return df_not_matching

        except Exception as e:
            logger.error(f"error occur while checking null values in column")
            pytest.fail()

