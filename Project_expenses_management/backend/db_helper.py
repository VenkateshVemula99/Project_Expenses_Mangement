import mysql.connector
from contextlib import contextmanager

from logging_setup import setup_logging
logger = setup_logging('db_helper')






@contextmanager
def get_db_connect(commit=False):
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="expense_manager"
    )

    cursor = connection.cursor(dictionary=True)
    yield cursor

    if commit:
        connection.commit()

    cursor.close()
    connection.close()





def fetch_expenses_for_date(expense_date):
    logger.info(f"Fetching expenses for date: {expense_date}")
    with get_db_connect() as cursor:
        cursor.execute(
            "select * from expenses where expense_date=%s",
            (expense_date,)
        )
        expense = cursor.fetchall()
        
    return expense        
def expenses_summary_for_date_range(start_date, end_date):
    logger.info(f"Fetching expenses summary for date range: {start_date} to {end_date}")
    with get_db_connect() as cursor:
        cursor.execute(
            "select category, sum(amount) as total_amount from expenses where expense_date between %s and %s group by category",
            (start_date, end_date)
        )
        summary = cursor.fetchall()
        
    return summary


def insert_data(expense_date, amt, category, note):
    logger.info(f"Inserting data for date: {expense_date}")
    with get_db_connect(True) as cursor:
        cursor.execute(
            "insert into expenses(expense_date,amount,category,notes) values (%s,%s,%s,%s)",
            (expense_date, amt, category, note)
        )


def delete_data(expense_date):
    logger.info(f"Deleting data for date: {expense_date}")
    with get_db_connect(True) as cursor:
        
        cursor.execute(
            "delete from expenses where expense_date=%s",
            (expense_date,)
        )


if __name__ == "__main__":
    insert_data("2024-08-12", "5000", "food", "panipuri")
    
    res=fetch_expenses_for_date("2024-08-12")
    for item in res:
        print(item)
    delete_data("2024-08-04")
    summary=expenses_summary_for_date_range("2024-08-01", "2024-08-31")
    for item in summary:
        print(item)