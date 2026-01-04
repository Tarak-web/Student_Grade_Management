"""
学生成绩管理系统 - 主程序
基于 Python + Tkinter + MySQL 实现
"""
import tkinter as tk
from tkinter import ttk, messagebox
from db_connection import DatabaseConnection
from login_module import LoginWindow
from student_info_module import StudentInfoModule
from score_query_module import ScoreQueryModule
from score_statistics_module import ScoreStatisticsModule
from score_visualization_module import ScoreVisualizationModule
from student_import_module import StudentImportModule


class StudentScoreManagementSystem:
    """学生成绩管理系统主类"""
    
    def __init__(self, root, current_user):
        """初始化主窗口"""
        self.root = root
        self.current_user = current_user
        self.root.title("学生成绩管理系统")
        self.root.geometry("1000x700")
        self.root.resizable(True, True)
        
        # 初始化数据库连接
        self.db = DatabaseConnection()
        if not self.db.connect():
            messagebox.showerror("错误", "数据库连接失败！请检查数据库配置。")
            self.root.destroy()
            return
        
        # 创建主界面
        self.create_main_interface()
    
    def create_main_interface(self):
        """创建主界面"""
        # 标题区域
        title_frame = tk.Frame(self.root, bg="#2c3e50", height=100)
        title_frame.pack(fill=tk.X)
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(
            title_frame,
            text="学生成绩管理系统",
            font=("微软雅黑", 28, "bold"),
            fg="white",
            bg="#2c3e50"
        )
        title_label.pack(pady=30)
        
        # 说明信息区域
        info_frame = tk.Frame(self.root, bg="#ecf0f1", height=80)
        info_frame.pack(fill=tk.X, pady=(0, 20))
        info_frame.pack_propagate(False)
        
        # 用户信息显示
        user_info_frame = tk.Frame(info_frame, bg="#ecf0f1")
        user_info_frame.pack(side=tk.LEFT, padx=20, pady=15)
        
        user_label = tk.Label(
            user_info_frame,
            text=f"当前用户: {self.current_user.get('realName', self.current_user.get('username', '未知'))}",
            font=("微软雅黑", 11, "bold"),
            fg="#2c3e50",
            bg="#ecf0f1"
        )
        user_label.pack(side=tk.LEFT, padx=10)
        
        logout_btn = tk.Button(
            user_info_frame,
            text="退出登录",
            command=self.logout,
            bg="#e74c3c",
            fg="white",
            font=("微软雅黑", 9),
            width=10,
            cursor="hand2"
        )
        logout_btn.pack(side=tk.LEFT, padx=5)
        
        info_label = tk.Label(
            info_frame,
            text="基于 MySQL 数据库的学生成绩查询、统计与可视化系统",
            font=("微软雅黑", 12),
            fg="#34495e",
            bg="#ecf0f1"
        )
        info_label.pack(side=tk.RIGHT, padx=20, pady=25)
        
        # 功能按钮区域
        button_frame = tk.Frame(self.root, bg="white")
        button_frame.pack(fill=tk.BOTH, expand=True, padx=50, pady=20)
        
        # 按钮样式配置
        button_config = {
            "font": ("微软雅黑", 14),
            "width": 25,
            "height": 3,
            "relief": tk.RAISED,
            "cursor": "hand2"
        }
        
        # 学生信息管理按钮
        btn_student_info = tk.Button(
            button_frame,
            text="📋 学生信息管理",
            bg="#3498db",
            fg="white",
            command=self.open_student_info,
            **button_config
        )
        btn_student_info.pack(pady=15)
        
        # 学生成绩查询按钮
        btn_score_query = tk.Button(
            button_frame,
            text="📊 学生成绩查询",
            bg="#2ecc71",
            fg="white",
            command=self.open_score_query,
            **button_config
        )
        btn_score_query.pack(pady=15)
        
        # 成绩统计分析按钮
        btn_statistics = tk.Button(
            button_frame,
            text="📈 成绩统计分析",
            bg="#f39c12",
            fg="white",
            command=self.open_statistics,
            **button_config
        )
        btn_statistics.pack(pady=15)
        
        # 成绩可视化展示按钮
        btn_visualization = tk.Button(
            button_frame,
            text="📉 成绩可视化展示",
            bg="#e74c3c",
            fg="white",
            command=self.open_visualization,
            **button_config
        )
        btn_visualization.pack(pady=15)
        
        # 底部状态栏
        status_frame = tk.Frame(self.root, bg="#34495e", height=30)
        status_frame.pack(fill=tk.X, side=tk.BOTTOM)
        status_frame.pack_propagate(False)
        
        status_label = tk.Label(
            status_frame,
            text="数据库: student_score_db | 状态: 已连接",
            font=("微软雅黑", 9),
            fg="white",
            bg="#34495e"
        )
        status_label.pack(pady=5)
    
    def logout(self):
        """退出登录"""
        if messagebox.askyesno("确认", "确定要退出登录吗？"):
            self.root.destroy()
            # 重新显示登录窗口
            root = tk.Tk()
            db = DatabaseConnection()
            if db.connect():
                login_window = LoginWindow(db)
                success, user = login_window.run()
                if success:
                    app = StudentScoreManagementSystem(root, user)
                    root.mainloop()
            db.close()
    
    def open_student_info(self):
        """打开学生信息管理模块"""
        StudentInfoModule(self.root, self.db)
    
    def open_score_query(self):
        """打开学生成绩查询模块"""
        ScoreQueryModule(self.root, self.db)
    
    def open_statistics(self):
        """打开成绩统计分析模块"""
        ScoreStatisticsModule(self.root, self.db)
    
    def open_visualization(self):
        """打开成绩可视化展示模块"""
        ScoreVisualizationModule(self.root, self.db)
    
    def __del__(self):
        """析构函数，关闭数据库连接"""
        if hasattr(self, 'db'):
            self.db.close()


def main():
    """主函数"""
    # 初始化数据库连接
    db = DatabaseConnection()
    if not db.connect():
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror("错误", "数据库连接失败！请检查数据库配置。")
        root.destroy()
        return
    
    # 显示登录窗口
    login_window = LoginWindow(db)
    success, current_user = login_window.run()
    
    if success:
        # 登录成功，显示主界面
        root = tk.Tk()
        app = StudentScoreManagementSystem(root, current_user)
        root.mainloop()
    
    # 关闭数据库连接
    db.close()


if __name__ == "__main__":
    main()

