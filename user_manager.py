"""
用户管理模块
处理教师账号的注册、登录和用户表管理
"""
from db_connection import DatabaseConnection


class UserManager:
    """用户管理类"""
    
    def __init__(self, db):
        """初始化用户管理器"""
        self.db = db
        self.init_user_table()
    
    def init_user_table(self):
        """初始化用户表（如果不存在则创建）"""
        create_table_sql = """
        CREATE TABLE IF NOT EXISTS tb_teacher (
            teacherID INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(50) UNIQUE NOT NULL COMMENT '用户名',
            password VARCHAR(100) NOT NULL COMMENT '密码（存储加密后的）',
            realName VARCHAR(50) COMMENT '真实姓名',
            email VARCHAR(100) COMMENT '邮箱',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='教师账号表';
        """
        try:
            self.db.execute_update(create_table_sql)
        except Exception as e:
            print(f"初始化用户表失败: {e}")
    
    def register(self, username, password, real_name='', email=''):
        """注册新用户"""
        # 检查用户名是否已存在
        check_sql = "SELECT * FROM tb_teacher WHERE username = %s"
        existing = self.db.execute_query(check_sql, (username,))
        
        if existing:
            return False, "用户名已存在"
        
        # 简单的密码加密（实际项目中应使用更安全的方法，如 bcrypt）
        # 这里为了简化，直接存储（实际应用中应该加密）
        encrypted_password = password  # 实际应该加密
        
        # 插入新用户
        insert_sql = """
            INSERT INTO tb_teacher (username, password, realName, email)
            VALUES (%s, %s, %s, %s)
        """
        success = self.db.execute_update(
            insert_sql,
            (username, encrypted_password, real_name, email)
        )
        
        if success:
            return True, "注册成功"
        else:
            return False, "注册失败，请重试"
    
    def login(self, username, password):
        """用户登录验证"""
        sql = "SELECT * FROM tb_teacher WHERE username = %s AND password = %s"
        result = self.db.execute_query(sql, (username, password))
        
        if result and len(result) > 0:
            user_info = result[0]
            return True, user_info
        else:
            return False, "用户名或密码错误"
    
    def get_user_info(self, username):
        """获取用户信息"""
        sql = "SELECT * FROM tb_teacher WHERE username = %s"
        result = self.db.execute_query(sql, (username,))
        
        if result and len(result) > 0:
            return result[0]
        return None

