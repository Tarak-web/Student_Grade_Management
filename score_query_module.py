"""
学生成绩查询模块
用于查询和显示学生各科成绩
"""
import tkinter as tk
from tkinter import ttk, messagebox
from score_edit_window import ScoreEditWindow


class ScoreQueryModule:
    """学生成绩查询模块类"""
    
    def __init__(self, parent, db):
        """初始化成绩查询窗口"""
        self.db = db
        self.window = tk.Toplevel(parent)
        self.window.title("学生成绩查询")
        self.window.geometry("1000x600")
        self.window.resizable(True, True)
        
        self.create_interface()
        self.load_score_data()
    
    def create_interface(self):
        """创建界面"""
        # 标题
        title_label = tk.Label(
            self.window,
            text="学生成绩查询",
            font=("微软雅黑", 18, "bold"),
            pady=10
        )
        title_label.pack()
        
        # 查询区域
        search_frame = tk.Frame(self.window)
        search_frame.pack(pady=10, padx=20, fill=tk.X)
        
        tk.Label(search_frame, text="学生姓名:", font=("微软雅黑", 10)).pack(side=tk.LEFT, padx=5)
        self.search_entry = tk.Entry(search_frame, font=("微软雅黑", 10), width=15)
        self.search_entry.pack(side=tk.LEFT, padx=5)
        
        tk.Label(search_frame, text="班级:", font=("微软雅黑", 10)).pack(side=tk.LEFT, padx=5)
        self.class_combo = ttk.Combobox(search_frame, font=("微软雅黑", 10), width=15, state="readonly")
        self.class_combo.pack(side=tk.LEFT, padx=5)
        self.load_class_list()
        
        tk.Label(search_frame, text="课程:", font=("微软雅黑", 10)).pack(side=tk.LEFT, padx=5)
        self.course_combo = ttk.Combobox(search_frame, font=("微软雅黑", 10), width=15, state="readonly")
        self.course_combo['values'] = ('全部', '数据库原理', '计算机网络', 'PCB设计')
        self.course_combo.current(0)
        self.course_combo.pack(side=tk.LEFT, padx=5)
        
        search_btn = tk.Button(
            search_frame,
            text="查询",
            command=self.search_score,
            bg="#3498db",
            fg="white",
            font=("微软雅黑", 10),
            width=10
        )
        search_btn.pack(side=tk.LEFT, padx=5)
        
        refresh_btn = tk.Button(
            search_frame,
            text="刷新",
            command=self.load_score_data,
            bg="#2ecc71",
            fg="white",
            font=("微软雅黑", 10),
            width=10
        )
        refresh_btn.pack(side=tk.LEFT, padx=5)
        
        # 表格区域
        table_frame = tk.Frame(self.window)
        table_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # 创建表格
        columns = ("学生姓名", "年级", "班级", "课程名称", "成绩类型", "分数")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=20)
        
        # 设置列标题和宽度
        self.tree.heading("学生姓名", text="学生姓名")
        self.tree.heading("年级", text="年级")
        self.tree.heading("班级", text="班级")
        self.tree.heading("课程名称", text="课程名称")
        self.tree.heading("成绩类型", text="成绩类型")
        self.tree.heading("分数", text="分数")
        
        self.tree.column("学生姓名", width=100, anchor=tk.CENTER)
        self.tree.column("年级", width=100, anchor=tk.CENTER)
        self.tree.column("班级", width=120, anchor=tk.CENTER)
        self.tree.column("课程名称", width=120, anchor=tk.CENTER)
        self.tree.column("成绩类型", width=100, anchor=tk.CENTER)
        self.tree.column("分数", width=80, anchor=tk.CENTER)
        
        # 滚动条
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # 操作按钮区域
        action_frame = tk.Frame(self.window)
        action_frame.pack(pady=10, padx=20, fill=tk.X)
        
        add_btn = tk.Button(
            action_frame,
            text="添加成绩",
            command=self.add_score,
            bg="#2ecc71",
            fg="white",
            font=("微软雅黑", 11, "bold"),
            width=15,
            height=2,
            cursor="hand2"
        )
        add_btn.pack(side=tk.LEFT, padx=5)
        
        edit_btn = tk.Button(
            action_frame,
            text="编辑成绩",
            command=self.edit_score,
            bg="#f39c12",
            fg="white",
            font=("微软雅黑", 11, "bold"),
            width=15,
            height=2,
            cursor="hand2"
        )
        edit_btn.pack(side=tk.LEFT, padx=5)
        
        # 提示信息
        tip_label = tk.Label(
            action_frame,
            text="提示：添加成绩请点击'添加成绩'，编辑成绩请先选择表格中的记录",
            font=("微软雅黑", 9),
            fg="#7f8c8d"
        )
        tip_label.pack(side=tk.LEFT, padx=20)
    
    def load_class_list(self):
        """加载班级列表"""
        sql = "SELECT DISTINCT className FROM v_resultInfo ORDER BY className"
        results = self.db.execute_query(sql)
        class_list = ['全部']
        for row in results:
            class_list.append(row.get('className', ''))
        self.class_combo['values'] = tuple(class_list)
        self.class_combo.current(0)
    
    def load_score_data(self):
        """加载成绩数据"""
        # 清空现有数据
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # 从视图查询数据
        sql = "SELECT * FROM v_resultInfo ORDER BY className, stuName, subName, kindName"
        results = self.db.execute_query(sql)
        
        if not results:
            messagebox.showinfo("提示", "未找到成绩信息")
            return
        
        # 插入数据到表格
        for row in results:
            self.tree.insert("", tk.END, values=(
                row.get('stuName', ''),
                row.get('gradeName', ''),
                row.get('className', ''),
                row.get('subName', ''),
                row.get('kindName', ''),
                row.get('result', '')
            ))
    
    def search_score(self):
        """搜索成绩"""
        student_name = self.search_entry.get().strip()
        selected_class = self.class_combo.get()
        course = self.course_combo.get()
        
        # 清空现有数据
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # 构建查询条件
        conditions = []
        params = []
        
        if student_name:
            conditions.append("stuName LIKE %s")
            params.append(f"%{student_name}%")
        
        if selected_class and selected_class != '全部':
            conditions.append("className = %s")
            params.append(selected_class)
        
        if course and course != '全部':
            conditions.append("subName = %s")
            params.append(course)
        
        # 构建SQL语句
        if conditions:
            where_clause = "WHERE " + " AND ".join(conditions)
            sql = f"SELECT * FROM v_resultInfo {where_clause} ORDER BY className, stuName, subName, kindName"
        else:
            sql = "SELECT * FROM v_resultInfo ORDER BY className, stuName, subName, kindName"
            params = None
        
        results = self.db.execute_query(sql, params if params else None)
        
        if not results:
            messagebox.showinfo("提示", "未找到符合条件的成绩信息")
            return
        
        # 插入数据到表格
        for row in results:
            self.tree.insert("", tk.END, values=(
                row.get('stuName', ''),
                row.get('gradeName', ''),
                row.get('className', ''),
                row.get('subName', ''),
                row.get('kindName', ''),
                row.get('result', '')
            ))
    
    def add_score(self):
        """添加成绩"""
        ScoreEditWindow(self.window, self.db, mode='add')
        # 添加完成后刷新数据
        self.window.after(1000, self.load_score_data)
    
    def edit_score(self):
        """编辑成绩"""
        selected_items = self.tree.selection()
        
        if not selected_items:
            messagebox.showwarning("警告", "请先选择要编辑的成绩记录")
            return
        
        if len(selected_items) > 1:
            messagebox.showwarning("警告", "请只选择一条记录进行编辑")
            return
        
        # 获取选中记录的信息
        item = selected_items[0]
        values = self.tree.item(item, 'values')
        
        if not values or len(values) < 6:
            messagebox.showerror("错误", "无法获取成绩信息")
            return
        
        # 从视图查询完整的成绩信息（包括ID等）
        stu_name = values[0]
        course_name = values[3]
        kind_name = values[4]
        
        # 查询成绩ID
        sql = """
            SELECT r.ID, r.stuID, r.subID, r.kindID, r.result
            FROM v_resultInfo v
            JOIN tb_result r ON v.stuID = r.stuID AND v.subID = r.subID AND v.kindID = r.kindID
            WHERE v.stuName = %s AND v.subName = %s AND v.kindName = %s
            LIMIT 1
        """
        result = self.db.execute_query(sql, (stu_name, course_name, kind_name))
        
        if not result:
            messagebox.showerror("错误", "无法找到成绩记录")
            return
        
        score_info = result[0]
        ScoreEditWindow(self.window, self.db, mode='edit', score_data=score_info)
        # 编辑完成后刷新数据
        self.window.after(1000, self.load_score_data)


