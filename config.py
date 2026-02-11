#!/usr/local/bin/python3
import pymysql

def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="Wasim",
        cursorclass=pymysql.cursors.DictCursor
    )
