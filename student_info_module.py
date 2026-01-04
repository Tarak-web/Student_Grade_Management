"""
学生信息管理模块
用于查询和显示学生基本信息
"""
import tkinter as tk
from tkinter import ttk, messagebox
from student_import_module import StudentImportModule


class StudentInfoModule:
    """学生信息管理模块类"""
    
    def __init__(self, parent, db):
        """初始化学生信息管理窗口"""
        self.db = db
        self.window = tk.Toplevel(parent)
        self.window.title("学生信息管理")
        self.window.geometry("900x600")
        self.window.resizable(True, True)
        
        self.create_interface()
        self.load_student_data()
    
    def create_interface(self):
        """创建界面"""
        # 标题
        title_label = tk.Label(
            self.window,
            text="学生信息查询",
            font=("微软雅黑", 18, "bold"),
            pady=10
        )
        title_label.pack()
        
        # 查询区域
        search_frame = tk.Frame(self.window)
        search_frame.pack(pady=10, padx=20, fill=tk.X)
        
        tk.Label(search_frame, text="学号/姓名:", font=("微软雅黑", 10)).pack(side=tk.LEFT, padx=5)
        self.search_entry = tk.Entry(search_frame, font=("微软雅黑", 10), width=15)
        self.search_entry.pack(side=tk.LEFT, padx=5)
        
        tk.Label(search_frame, text="班级:", font=("微软雅黑", 10)).pack(side=tk.LEFT, padx=5)
        self.class_combo = ttk.Combobox(search_frame, font=("微软雅黑", 10), width=15, state="readonly")
        self.class_combo.pack(side=tk.LEFT, padx=5)
        self.load_class_list()
        
        search_btn = tk.Button(
            search_frame,
            text="查询",
            command=self.search_student,
            bg="#3498db",
            fg="white",
            font=("微软雅黑", 10),
            width=10
        )
        search_btn.pack(side=tk.LEFT, padx=5)
        
        refresh_btn = tk.Button(
            search_frame,
            text="刷新",
            command=self.load_student_data,
            bg="#2ecc71",
            fg="white",
            font=("微软雅黑", 10),
            width=10
        )
        refresh_btn.pack(side=tk.LEFT, padx=5)
        
        import_btn = tk.Button(
            search_frame,
            text="导入学生",
            command=self.open_import_module,
            bg="#f39c12",
            fg="white",
            font=("微软雅黑", 10),
            width=10,
            cursor="hand2"
        )
        import_btn.pack(side=tk.LEFT, padx=5)
        
        # 表格区域
        table_frame = tk.Frame(self.window)
        table_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # 创建表格
        columns = ("学号", "姓名", "性别", "年级", "班级")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=20)
        
        # 设置列标题和宽度
        self.tree.heading("学号", text="学号")
        self.tree.heading("姓名", text="姓名")
        self.tree.heading("性别", text="性别")
        self.tree.heading("年级", text="年级")
        self.tree.heading("班级", text="班级")
        
        self.tree.column("学号", width=120, anchor=tk.CENTER)
        self.tree.column("姓名", width=120, anchor=tk.CENTER)
        self.tree.column("性别", width=80, anchor=tk.CENTER)
        self.tree.column("年级", width=120, anchor=tk.CENTER)
        self.tree.column("班级", width=150, anchor=tk.CENTER)
        
        # 滚动条
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # 操作按钮区域
        action_frame = tk.Frame(self.window)
        action_frame.pack(pady=10, padx=20, fill=tk.X)
        
        delete_btn = tk.Button(
            action_frame,
            text="删除选中学生",
            command=self.delete_student,
            bg="#e74c3c",
            fg="white",
            font=("微软雅黑", 11, "bold"),
            width=15,
            height=2,
            cursor="hand2"
        )
        delete_btn.pack(side=tk.LEFT, padx=5)
        
        # 提示信息
        tip_label = tk.Label(
            action_frame,
            text="提示：请在表格中选择要删除的学生，然后点击删除按钮",
            font=("微软雅黑", 9),
            fg="#7f8c8d"
        )
        tip_label.pack(side=tk.LEFT, padx=20)
    
    def load_class_list(self):
        """加载班级列表"""
        sql = "SELECT DISTINCT className FROM v_studentInfo ORDER BY className"
        results = self.db.execute_query(sql)
        class_list = ['全部']
        for row in results:
            class_list.append(row.get('className', ''))
        self.class_combo['values'] = tuple(class_list)
        self.class_combo.current(0)
    
    def load_student_data(self):
        """加载学生数据"""
        # 清空现有数据
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # 从视图查询数据
        sql = "SELECT * FROM v_studentInfo ORDER BY className, stuID"
        results = self.db.execute_query(sql)
        
        if not results:
            messagebox.showinfo("提示", "未找到学生信息")
            return
        
        # 插入数据到表格
        for row in results:
            self.tree.insert("", tk.END, values=(
                row.get('stuID', ''),
                row.get('stuName', ''),
                row.get('sex', ''),
                row.get('gradeName', ''),
                row.get('className', '')
            ))
    
    def search_student(self):
        """搜索学生"""
        keyword = self.search_entry.get().strip()
        selected_class = self.class_combo.get()
        
        # 清空现有数据
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # 构建查询条件
        conditions = []
        params = []
        
        if keyword:
            conditions.append("(stuID LIKE %s OR stuName LIKE %s)")
            params.extend([f"%{keyword}%", f"%{keyword}%"])
        
        if selected_class and selected_class != '全部':
            conditions.append("className = %s")
            params.append(selected_class)
        
        # 构建SQL语句
        if conditions:
            where_clause = "WHERE " + " AND ".join(conditions)
            sql = f"SELECT * FROM v_studentInfo {where_clause} ORDER BY className, stuID"
        else:
            sql = "SELECT * FROM v_studentInfo ORDER BY className, stuID"
            params = None
        
        results = self.db.execute_query(sql, params if params else None)
        
        if not results:
            messagebox.showinfo("提示", "未找到符合条件的学生信息")
            return
        
        # 插入数据到表格
        for row in results:
            self.tree.insert("", tk.END, values=(
                row.get('stuID', ''),
                row.get('stuName', ''),
                row.get('sex', ''),
                row.get('gradeName', ''),
                row.get('className', '')
            ))
    
    def open_import_module(self):
        """打开学生信息导入模块"""
        StudentImportModule(self.window, self.db)
    
    def delete_student(self):
        """删除选中的学生"""
        # 获取选中的项目
        selected_items = self.tree.selection()
        
        if not selected_items:
            messagebox.showwarning("警告", "请先选择要删除的学生")
            return
        
        # 获取选中学生的信息
        selected_students = []
        for item in selected_items:
            values = self.tree.item(item, 'values')
            if values:
                stu_id = values[0]
                stu_name = values[1]
                selected_students.append((stu_id, stu_name))
        
        if not selected_students:
            messagebox.showwarning("警告", "未选择有效的学生信息")
            return
        
        # 确认删除
        if len(selected_students) == 1:
            stu_id, stu_name = selected_students[0]
            confirm_msg = f"确定要删除学生 {stu_name}（学号：{stu_id}）吗？\n\n注意：删除学生将同时删除该学生的所有成绩记录！"
        else:
            confirm_msg = f"确定要删除选中的 {len(selected_students)} 个学生吗？\n\n注意：删除学生将同时删除这些学生的所有成绩记录！"
        
        if not messagebox.askyesno("确认删除", confirm_msg):
            return
        
        # 执行删除
        success_count = 0
        fail_count = 0
        fail_list = []
        
        for stu_id, stu_name in selected_students:
            try:
                # 先删除该学生的成绩记录（如果有外键约束）
                delete_scores_sql = "DELETE FROM tb_result WHERE stuID = %s"
                self.db.execute_update(delete_scores_sql, (stu_id,))
                
                # 删除学生记录
                delete_student_sql = "DELETE FROM tb_student WHERE stuID = %s"
                if self.db.execute_update(delete_student_sql, (stu_id,)):
                    success_count += 1
                else:
                    fail_count += 1
                    fail_list.append(f"{stu_name}（{stu_id}）：删除失败")
            except Exception as e:
                fail_count += 1
                fail_list.append(f"{stu_name}（{stu_id}）：{str(e)}")
        
        # 显示结果
        if success_count > 0:
            if fail_count == 0:
                messagebox.showinfo("成功", f"成功删除 {success_count} 个学生")
            else:
                message = f"成功删除 {success_count} 个学生\n失败 {fail_count} 个：\n"
                message += "\n".join(fail_list)
                messagebox.showwarning("部分成功", message)
            
            # 刷新表格
            self.load_student_data()
        else:
            message = f"删除失败：\n" + "\n".join(fail_list)
            messagebox.showerror("删除失败", message)

