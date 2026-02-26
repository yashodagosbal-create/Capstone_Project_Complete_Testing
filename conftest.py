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
@pytest.fixture()
def connect_to_oracle_db():
    logger.info("oracle db connection is being established")
    oracle_conn = create_engine(
        f"oracle+oracledb://{ORACLE_USER}:{ORACLE_PASSWORD}@{ORACLE_HOST}:{ORACLE_PORT}/{ORACLE_SERVICE}").connect()
    logger.info("oracle db connection has established")
    yield oracle_conn
    oracle_conn.close()
    logger.info("oracle db connection has closed")
@pytest.fixture()
def connect_to_mysql_db():
    logger.info("mysql db connection is being established")
    mysql_conn = create_engine(
        f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DATABASE}").connect()
    logger.info("mysql db connection has established")
    yield mysql_conn
    mysql_conn.close()
    logger.info("mysql db connection has closed")




