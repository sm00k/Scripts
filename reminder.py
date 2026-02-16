#sends an email message using data from a database table

import getpass
import mysql.connector
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import csv
import datetime

def sendMail(connData, msg):
    try:
        server = smtplib.SMTP(connData[0], connData[1])
        server.starttls()
        server.login(connData[2], connData[3])
        server.sendmail(connData[4], connData[5], msg.as_string())
        server.quit()
        print("send message is succesfull")
    except Exception as err:
        print(f"error: {err}")

def createMail(sendData, subject, contents):
    msg = MIMEMultipart()
    msg["From"] = sendData[4]
    msg["To"] = sendData[5]
    msg["Subject"] = subject
    msg.attach(MIMEText(contents, "plain"))
    return msg

def connectionDB(connectionData):
    mydb = mysql.connector.connect(
        host = connectionData[0],
        user = connectionData[1],
        password = connectionData[2],
        database = connectionData[3]
    )
    return mydb
     
def getTable(ptr, query):
    ptr.execute(query)
    return ptr.fetchall()
        
def getData(line, filePath):
    with open(filePath, "r", encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        for i, row in enumerate(reader):
            if i == line:
                return row
    return None

def main():
    tableGetRequest = "SELECT *, DATEDIFF(column, now()) FROM table"
    sqlDeleteQuery = "DELETE FROM table WHERE column = %s"
    fPath = "~/.key.csv"
    subject = "msg text"
    try:
        mailConnData = getData(1, fPath)
        DB = connectionDB(getData(0, fPath))
        DBCursor = DB.cursor()
        Table = getTable(DBCursor, tableGetRequest)
        for row in Table:
            match row[3]:
                case 7:
                    sendMail(mailConnData, createMail(mailConnData,
                                                      subject,
                                                      f"text: {row[0]}; text: {row[1]};"))
                case 14:
                    sendMail(mailConnData, createMail(mailConnData,
                                                      subject,
                                                      f"text: {row[0]}; text: {row[1]};"))
                case 30:
                    sendMail(mailConnData, createMail(mailConnData,
                                                      subject,
                                                      f"text: {row[0]}; text: {row[1]};"))
                case 0:
                    print(f"The following entries have been deleted: {row}")
                    crtDBCursor.execute(sqlDeleteQuery, (row[2],))
                    crtDB.commit()

    except mysql.connector.Error as err:
        print(f"Error: {err}")
        DB.rollback()
    except Exception as err:
        print(f"Error get table: {err}")
    finally:
        if 'DBCursor' in locals() and DBCursor is not None:
            DBCursor.close()
        if 'DB' in locals() and DB.is_connected():
            DB.close()
            print(f"Connetcion closed. {datetime.datetime.now()}")
        
if __name__ == "__main__":
    main()
