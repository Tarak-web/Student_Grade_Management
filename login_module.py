"""
登录/注册模块
提供教师账号的登录和注册功能
"""
import tkinter as tk
from tkinter import ttk, messagebox
from user_manager import UserManager


class LoginWindow:
    """登录窗口类"""
    
    def __init__(self, db):
        """初始化登录窗口"""
        self.db = db
        self.user_manager = UserManager(db)
        self.current_user = None
        self.login_success = False
        
        self.window = tk.Tk()
        self.window.title("学生成绩管理系统 - 登录")
        self.window.geometry("450x500")
        self.window.resizable(False, False)
        
        # 居中显示
        self.center_window()
        
        self.create_login_interface()
    
    def center_window(self):
        """窗口居中显示"""
        self.window.update_idletasks()
        width = self.window.winfo_width()
        height = self.window.winfo_height()
        x = (self.window.winfo_screenwidth() // 2) - (width // 2)
        y = (self.window.winfo_screenheight() // 2) - (height // 2)
        self.window.geometry(f'{width}x{height}+{x}+{y}')
    
    def create_login_interface(self):
        """创建登录界面"""
        # 标题
        title_label = tk.Label(
            self.window,
            text="学生成绩管理系统",
            font=("微软雅黑", 24, "bold"),
            fg="#2c3e50",
            pady=30
        )
        title_label.pack()
        
        # 登录框架
        login_frame = tk.Frame(self.window, bg="white")
        login_frame.pack(pady=20, padx=40, fill=tk.BOTH, expand=True)
        
        # 用户名
        tk.Label(
            login_frame,
            text="用户名:",
            font=("微软雅黑", 12),
            bg="white"
        ).pack(anchor=tk.W, pady=(10, 5))
        
        self.username_entry = tk.Entry(
            login_frame,
            font=("微软雅黑", 12),
            width=25
        )
        self.username_entry.pack(pady=(0, 15))
        self.username_entry.focus()
        
        # 密码
        tk.Label(
            login_frame,
            text="密码:",
            font=("微软雅黑", 12),
            bg="white"
        ).pack(anchor=tk.W, pady=(0, 5))
        
        self.password_entry = tk.Entry(
            login_frame,
            font=("微软雅黑", 12),
            width=25,
            show="*"
        )
        self.password_entry.pack(pady=(0, 20))
        
        # 绑定回车键
        self.password_entry.bind('<Return>', lambda e: self.login())
        
        # 按钮框架
        button_frame = tk.Frame(login_frame, bg="white")
        button_frame.pack(fill=tk.X, pady=10)
        
        # 登录按钮
        login_btn = tk.Button(
            button_frame,
            text="登录",
            command=self.login,
            bg="#3498db",
            fg="white",
            font=("微软雅黑", 12, "bold"),
            width=12,
            height=2,
            cursor="hand2"
        )
        login_btn.pack(side=tk.LEFT, padx=5)
        
        # 注册按钮
        register_btn = tk.Button(
            button_frame,
            text="注册",
            command=self.show_register,
            bg="#2ecc71",
            fg="white",
            font=("微软雅黑", 12, "bold"),
            width=12,
            height=2,
            cursor="hand2"
        )
        register_btn.pack(side=tk.LEFT, padx=5)
        
        # 提示信息
        info_label = tk.Label(
            self.window,
            text="首次使用请先注册账号",
            font=("微软雅黑", 9),
            fg="#7f8c8d"
        )
        info_label.pack(pady=10)
    
    def login(self):
        """登录处理"""
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        
        if not username or not password:
            messagebox.showwarning("警告", "请输入用户名和密码")
            return
        
        success, result = self.user_manager.login(username, password)
        
        if success:
            self.current_user = result
            self.login_success = True
            self.window.destroy()
        else:
            messagebox.showerror("登录失败", result)
            self.password_entry.delete(0, tk.END)
    
    def show_register(self):
        """显示注册窗口"""
        RegisterWindow(self.window, self.user_manager)
    
    def run(self):
        """运行登录窗口"""
        self.window.mainloop()
        return self.login_success, self.current_user


class RegisterWindow:
    """注册窗口类"""
    
    def __init__(self, parent, user_manager):
        """初始化注册窗口"""
        self.user_manager = user_manager
        self.window = tk.Toplevel(parent)
        self.window.title("注册新账号")
        self.window.geometry("400x450")
        self.window.resizable(False, False)
        self.window.transient(parent)
        self.window.grab_set()
        
        self.create_register_interface()
    
    def create_register_interface(self):
        """创建注册界面"""
        # 标题
        title_label = tk.Label(
            self.window,
            text="注册新账号",
            font=("微软雅黑", 18, "bold"),
            pady=15
        )
        title_label.pack()
        
        # 注册框架
        register_frame = tk.Frame(self.window)
        register_frame.pack(pady=10, padx=40, fill=tk.BOTH, expand=True)
        
        # 用户名
        tk.Label(register_frame, text="用户名:", font=("微软雅黑", 11)).pack(anchor=tk.W, pady=(5, 2))
        self.username_entry = tk.Entry(register_frame, font=("微软雅黑", 11), width=25)
        self.username_entry.pack(pady=(0, 8))
        self.username_entry.focus()
        
        # 密码
        tk.Label(register_frame, text="密码:", font=("微软雅黑", 11)).pack(anchor=tk.W, pady=(0, 2))
        self.password_entry = tk.Entry(register_frame, font=("微软雅黑", 11), width=25, show="*")
        self.password_entry.pack(pady=(0, 8))
        
        # 确认密码
        tk.Label(register_frame, text="确认密码:", font=("微软雅黑", 11)).pack(anchor=tk.W, pady=(0, 2))
        self.confirm_password_entry = tk.Entry(register_frame, font=("微软雅黑", 11), width=25, show="*")
        self.confirm_password_entry.pack(pady=(0, 8))
        
        # 真实姓名（可选）
        tk.Label(register_frame, text="真实姓名（可选）:", font=("微软雅黑", 11)).pack(anchor=tk.W, pady=(0, 2))
        self.realname_entry = tk.Entry(register_frame, font=("微软雅黑", 11), width=25)
        self.realname_entry.pack(pady=(0, 8))
        
        # 邮箱（可选）
        tk.Label(register_frame, text="邮箱（可选）:", font=("微软雅黑", 11)).pack(anchor=tk.W, pady=(0, 2))
        self.email_entry = tk.Entry(register_frame, font=("微软雅黑", 11), width=25)
        self.email_entry.pack(pady=(0, 15))
        
        # 按钮
        button_frame = tk.Frame(register_frame)
        button_frame.pack(pady=5)
        
        register_btn = tk.Button(
            button_frame,
            text="注册",
            command=self.register,
            bg="#2ecc71",
            fg="white",
            font=("微软雅黑", 13, "bold"),
            width=18,
            height=2,
            cursor="hand2"
        )
        register_btn.pack(side=tk.LEFT, padx=8)
        
        cancel_btn = tk.Button(
            button_frame,
            text="取消",
            command=self.window.destroy,
            bg="#95a5a6",
            fg="white",
            font=("微软雅黑", 13),
            width=18,
            height=2,
            cursor="hand2"
        )
        cancel_btn.pack(side=tk.LEFT, padx=8)
    
    def register(self):
        """注册处理"""
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        confirm_password = self.confirm_password_entry.get().strip()
        real_name = self.realname_entry.get().strip()
        email = self.email_entry.get().strip()
        
        # 验证输入
        if not username or not password:
            messagebox.showwarning("警告", "用户名和密码不能为空")
            return
        
        if len(username) < 3:
            messagebox.showwarning("警告", "用户名至少需要3个字符")
            return
        
        if len(password) < 6:
            messagebox.showwarning("警告", "密码至少需要6个字符")
            return
        
        if password != confirm_password:
            messagebox.showerror("错误", "两次输入的密码不一致")
            return
        
        # 执行注册
        success, message = self.user_manager.register(username, password, real_name, email)
        
        if success:
            messagebox.showinfo("成功", message)
            self.window.destroy()
        else:
            messagebox.showerror("注册失败", message)

