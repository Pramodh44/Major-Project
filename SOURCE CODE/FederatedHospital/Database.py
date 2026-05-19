import pymysql

def getConnection():
    con=pymysql.connect(host='localhost', user='root', password='9346', database='federated_learning', charset='utf8')
    return con
