"""
数据库连接模块
用于连接 MySQL 数据库 student_score_db
"""
import pymysql
from pymysql.cursors import DictCursor
from config import DB_CONFIG


class DatabaseConnection:
    """数据库连接类"""
    
    def __init__(self):
        """初始化数据库连接参数"""
        self.host = DB_CONFIG['host']
        self.port = DB_CONFIG['port']
        self.user = DB_CONFIG['user']
        self.password = DB_CONFIG['password']
        self.database = DB_CONFIG['database']
        self.charset = DB_CONFIG['charset']
        self.connection = None
    
    def connect(self):
        """建立数据库连接"""
        try:
            self.connection = pymysql.connect(
                host=self.host,
                port=self.port,
                user=self.user,
                password=self.password,
                database=self.database,
                charset=self.charset,
                cursorclass=DictCursor
            )
            return True
        except Exception as e:
            print(f"数据库连接失败: {e}")
            return False
    
    def close(self):
        """关闭数据库连接"""
        if self.connection:
            self.connection.close()
    
    def execute_query(self, sql, params=None):
        """执行查询语句，返回结果列表"""
        try:
            if not self.connection:
                if not self.connect():
                    return []
            
            with self.connection.cursor() as cursor:
                cursor.execute(sql, params)
                results = cursor.fetchall()
                return results
        except Exception as e:
            print(f"查询执行失败: {e}")
            return []
    
    def execute_update(self, sql, params=None):
        """执行更新语句（INSERT, UPDATE, DELETE）"""
        try:
            if not self.connection:
                if not self.connect():
                    return False
            
            with self.connection.cursor() as cursor:
                cursor.execute(sql, params)
                self.connection.commit()
                return True
        except Exception as e:
            print(f"更新执行失败: {e}")
            if self.connection:
                self.connection.rollback()
            return False

