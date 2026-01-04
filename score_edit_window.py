"""
成绩编辑窗口模块
用于添加和编辑学生成绩
"""
import tkinter as tk
from tkinter import ttk, messagebox


class ScoreEditWindow:
    """成绩编辑窗口类"""
    
    def __init__(self, parent, db, mode='add', score_data=None):
        """初始化成绩编辑窗口"""
        self.db = db
        self.mode = mode  # 'add' 或 'edit'
        self.score_data = score_data  # 编辑模式下的成绩数据
        
        self.window = tk.Toplevel(parent)
        self.window.title("添加成绩" if mode == 'add' else "编辑成绩")
        self.window.geometry("500x400")
        self.window.resizable(False, False)
        self.window.transient(parent)
        self.window.grab_set()
        
        self.create_interface()
        self.load_data()
    
    def create_interface(self):
        """创建界面"""
        # 标题
        title_label = tk.Label(
            self.window,
            text="添加成绩" if self.mode == 'add' else "编辑成绩",
            font=("微软雅黑", 16, "bold"),
            pady=15
        )
        title_label.pack()
        
        # 输入区域
        input_frame = tk.Frame(self.window)
        input_frame.pack(pady=20, padx=30, fill=tk.BOTH, expand=True)
        
        # 学生选择
        tk.Label(input_frame, text="学生 *:", font=("微软雅黑", 11)).grid(row=0, column=0, sticky=tk.W, pady=10)
        self.student_combo = ttk.Combobox(input_frame, font=("微软雅黑", 11), width=25, state="readonly")
        self.student_combo.grid(row=0, column=1, pady=10, padx=10)
        
        # 课程选择
        tk.Label(input_frame, text="课程 *:", font=("微软雅黑", 11)).grid(row=1, column=0, sticky=tk.W, pady=10)
        self.course_combo = ttk.Combobox(input_frame, font=("微软雅黑", 11), width=25, state="readonly")
        self.course_combo.grid(row=1, column=1, pady=10, padx=10)
        
        # 成绩类型选择
        tk.Label(input_frame, text="成绩类型 *:", font=("微软雅黑", 11)).grid(row=2, column=0, sticky=tk.W, pady=10)
        self.kind_combo = ttk.Combobox(input_frame, font=("微软雅黑", 11), width=25, state="readonly")
        self.kind_combo.grid(row=2, column=1, pady=10, padx=10)
        
        # 分数输入
        tk.Label(input_frame, text="分数 *:", font=("微软雅黑", 11)).grid(row=3, column=0, sticky=tk.W, pady=10)
        self.score_entry = tk.Entry(input_frame, font=("微软雅黑", 11), width=25)
        self.score_entry.grid(row=3, column=1, pady=10, padx=10)
        
        # 按钮区域
        button_frame = tk.Frame(self.window)
        button_frame.pack(pady=20)
        
        save_btn = tk.Button(
            button_frame,
            text="保存",
            command=self.save_score,
            bg="#2ecc71",
            fg="white",
            font=("微软雅黑", 12, "bold"),
            width=12,
            height=2,
            cursor="hand2"
        )
        save_btn.pack(side=tk.LEFT, padx=10)
        
        cancel_btn = tk.Button(
            button_frame,
            text="取消",
            command=self.window.destroy,
            bg="#95a5a6",
            fg="white",
            font=("微软雅黑", 12),
            width=12,
            height=2,
            cursor="hand2"
        )
        cancel_btn.pack(side=tk.LEFT, padx=10)
    
    def load_data(self):
        """加载数据"""
        # 加载学生列表
        sql = "SELECT DISTINCT stuID, stuName FROM v_studentInfo ORDER BY stuID"
        students = self.db.execute_query(sql)
        student_list = []
        self.student_dict = {}
        for row in students:
            stu_id = row.get('stuID', '')
            stu_name = row.get('stuName', '')
            display = f"{stu_id} - {stu_name}"
            student_list.append(display)
            self.student_dict[display] = stu_id
        self.student_combo['values'] = tuple(student_list)
        
        # 加载课程列表
        sql = "SELECT subID, subName FROM tb_subject ORDER BY subID"
        courses = self.db.execute_query(sql)
        course_list = []
        self.course_dict = {}
        for row in courses:
            sub_id = row.get('subID', 0)
            sub_name = row.get('subName', '')
            course_list.append(sub_name)
            self.course_dict[sub_name] = sub_id
        self.course_combo['values'] = tuple(course_list)
        
        # 加载成绩类型列表
        sql = "SELECT kindID, kindName FROM tb_examkinds ORDER BY kindID"
        kinds = self.db.execute_query(sql)
        kind_list = []
        self.kind_dict = {}
        for row in kinds:
            kind_id = row.get('kindID', 0)
            kind_name = row.get('kindName', '')
            kind_list.append(kind_name)
            self.kind_dict[kind_name] = kind_id
        self.kind_combo['values'] = tuple(kind_list)
        
        # 如果是编辑模式，填充数据
        if self.mode == 'edit' and self.score_data:
            # 查询学生信息
            stu_id = self.score_data.get('stuID', '')
            sql = "SELECT stuName FROM tb_student WHERE stuID = %s"
            stu_info = self.db.execute_query(sql, (stu_id,))
            if stu_info:
                stu_name = stu_info[0].get('stuName', '')
                student_display = f"{stu_id} - {stu_name}"
                if student_display in student_list:
                    self.student_combo.set(student_display)
                    self.student_combo.config(state="disabled")  # 编辑时不允许修改学生
            
            # 设置课程
            sub_id = self.score_data.get('subID', 0)
            for sub_name, sid in self.course_dict.items():
                if sid == sub_id:
                    self.course_combo.set(sub_name)
                    self.course_combo.config(state="disabled")  # 编辑时不允许修改课程
                    break
            
            # 设置成绩类型
            kind_id = self.score_data.get('kindID', 0)
            for kind_name, kid in self.kind_dict.items():
                if kid == kind_id:
                    self.kind_combo.set(kind_name)
                    self.kind_combo.config(state="disabled")  # 编辑时不允许修改成绩类型
                    break
            
            # 设置分数
            score = self.score_data.get('result', '')
            self.score_entry.insert(0, str(score))
    
    def save_score(self):
        """保存成绩"""
        # 获取输入数据
        if self.mode == 'add':
            student_display = self.student_combo.get()
            if not student_display:
                messagebox.showwarning("警告", "请选择学生")
                return
            stu_id = self.student_dict.get(student_display)
        else:
            stu_id = self.score_data.get('stuID', '')
        
        course_name = self.course_combo.get()
        if not course_name:
            messagebox.showwarning("警告", "请选择课程")
            return
        sub_id = self.course_dict.get(course_name)
        
        kind_name = self.kind_combo.get()
        if not kind_name:
            messagebox.showwarning("警告", "请选择成绩类型")
            return
        kind_id = self.kind_dict.get(kind_name)
        
        score_str = self.score_entry.get().strip()
        if not score_str:
            messagebox.showwarning("警告", "请输入分数")
            return
        
        try:
            score = float(score_str)
            if score < 0 or score > 100:
                messagebox.showwarning("警告", "分数必须在0-100之间")
                return
        except ValueError:
            messagebox.showerror("错误", "分数必须是数字")
            return
        
        if self.mode == 'add':
            # 检查是否已存在相同的成绩记录
            check_sql = "SELECT * FROM tb_result WHERE stuID = %s AND subID = %s AND kindID = %s"
            existing = self.db.execute_query(check_sql, (stu_id, sub_id, kind_id))
            if existing:
                messagebox.showerror("错误", "该学生该课程该类型的成绩已存在，请使用编辑功能修改")
                return
            
            # 插入新成绩
            insert_sql = "INSERT INTO tb_result (stuID, subID, kindID, result) VALUES (%s, %s, %s, %s)"
            success = self.db.execute_update(insert_sql, (stu_id, sub_id, kind_id, score))
            
            if success:
                messagebox.showinfo("成功", "成绩添加成功！")
                self.window.destroy()
            else:
                messagebox.showerror("错误", "添加失败，请检查数据")
        else:
            # 更新成绩
            score_id = self.score_data.get('ID', 0)
            update_sql = "UPDATE tb_result SET result = %s WHERE ID = %s"
            success = self.db.execute_update(update_sql, (score, score_id))
            
            if success:
                messagebox.showinfo("成功", "成绩修改成功！")
                self.window.destroy()
            else:
                messagebox.showerror("错误", "修改失败，请检查数据")

