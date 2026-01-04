"""
成绩统计分析模块
用于统计平均成绩等数据
"""
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext


class ScoreStatisticsModule:
    """成绩统计分析模块类"""
    
    def __init__(self, parent, db):
        """初始化统计分析窗口"""
        self.db = db
        self.window = tk.Toplevel(parent)
        self.window.title("成绩统计分析")
        self.window.geometry("800x600")
        self.window.resizable(True, True)
        
        self.create_interface()
        self.load_statistics()
    
    def create_interface(self):
        """创建界面"""
        # 标题
        title_label = tk.Label(
            self.window,
            text="成绩统计分析",
            font=("微软雅黑", 18, "bold"),
            pady=10
        )
        title_label.pack()
        
        # 统计选项区域
        option_frame = tk.Frame(self.window)
        option_frame.pack(pady=10, padx=20, fill=tk.X)
        
        tk.Label(option_frame, text="统计类型:", font=("微软雅黑", 10)).pack(side=tk.LEFT, padx=5)
        self.stat_type_combo = ttk.Combobox(option_frame, font=("微软雅黑", 10), width=20, state="readonly")
        self.stat_type_combo['values'] = (
            '全部统计',
            '课程平均分统计',
            '学生个人平均分统计',
            '班级平均分统计'
        )
        self.stat_type_combo.current(0)
        self.stat_type_combo.pack(side=tk.LEFT, padx=5)
        
        # 班级选择
        tk.Label(option_frame, text="班级:", font=("微软雅黑", 10)).pack(side=tk.LEFT, padx=5)
        self.class_combo = ttk.Combobox(option_frame, font=("微软雅黑", 10), width=15, state="readonly")
        self.class_combo.pack(side=tk.LEFT, padx=5)
        self.load_class_list()
        
        # 课程选择（用于课程平均分）
        tk.Label(option_frame, text="课程:", font=("微软雅黑", 10)).pack(side=tk.LEFT, padx=5)
        self.course_combo = ttk.Combobox(option_frame, font=("微软雅黑", 10), width=15, state="readonly")
        self.course_combo['values'] = ('全部', '数据库原理', '计算机网络', 'PCB设计')
        self.course_combo.current(0)
        self.course_combo.pack(side=tk.LEFT, padx=5)
        
        # 学生选择（用于学生个人平均分）
        tk.Label(option_frame, text="学生姓名:", font=("微软雅黑", 10)).pack(side=tk.LEFT, padx=5)
        self.student_entry = tk.Entry(option_frame, font=("微软雅黑", 10), width=15)
        self.student_entry.pack(side=tk.LEFT, padx=5)
        
        # 查询按钮
        query_btn = tk.Button(
            option_frame,
            text="查询统计",
            command=self.query_statistics,
            bg="#3498db",
            fg="white",
            font=("微软雅黑", 10),
            width=12
        )
        query_btn.pack(side=tk.LEFT, padx=5)
        
        refresh_btn = tk.Button(
            option_frame,
            text="刷新全部",
            command=self.load_statistics,
            bg="#2ecc71",
            fg="white",
            font=("微软雅黑", 10),
            width=12
        )
        refresh_btn.pack(side=tk.LEFT, padx=5)
        
        # 结果显示区域
        result_frame = tk.Frame(self.window)
        result_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        self.result_text = scrolledtext.ScrolledText(
            result_frame,
            font=("微软雅黑", 11),
            wrap=tk.WORD,
            bg="#f8f9fa"
        )
        self.result_text.pack(fill=tk.BOTH, expand=True)
    
    def load_class_list(self):
        """加载班级列表"""
        sql = "SELECT DISTINCT className FROM v_resultInfo ORDER BY className"
        results = self.db.execute_query(sql)
        class_list = ['全部']
        for row in results:
            class_list.append(row.get('className', ''))
        self.class_combo['values'] = tuple(class_list)
        self.class_combo.current(0)
    
    def load_statistics(self):
        """加载全部统计信息"""
        self.result_text.delete(1.0, tk.END)
        
        # 1. 课程平均分统计
        self.result_text.insert(tk.END, "=" * 60 + "\n")
        self.result_text.insert(tk.END, "【课程平均分统计】\n")
        self.result_text.insert(tk.END, "=" * 60 + "\n\n")
        
        courses = ['数据库原理', '计算机网络', 'PCB设计']
        for course in courses:
            avg_score = self.get_course_average(course)
            if avg_score is not None:
                self.result_text.insert(tk.END, f"《{course}》课程平均分: {avg_score:.2f} 分\n")
        
        self.result_text.insert(tk.END, "\n")
        
        # 2. 学生个人平均分统计（示例：马少宣）
        self.result_text.insert(tk.END, "=" * 60 + "\n")
        self.result_text.insert(tk.END, "【学生个人平均分统计（示例）】\n")
        self.result_text.insert(tk.END, "=" * 60 + "\n\n")
        
        # 获取所有学生
        sql = "SELECT DISTINCT stuName FROM v_resultInfo ORDER BY stuName"
        students = self.db.execute_query(sql)
        
        for student in students[:10]:  # 显示前10个学生
            stu_name = student.get('stuName', '')
            avg_score = self.get_student_average(stu_name)
            if avg_score is not None:
                self.result_text.insert(tk.END, f"{stu_name} 的三门课平均成绩: {avg_score:.2f} 分\n")
        
        self.result_text.insert(tk.END, "\n")
        
        # 3. 班级平均分统计
        self.result_text.insert(tk.END, "=" * 60 + "\n")
        self.result_text.insert(tk.END, "【班级平均分统计】\n")
        self.result_text.insert(tk.END, "=" * 60 + "\n\n")
        
        sql = """
            SELECT className, AVG(result) as avg_score
            FROM v_resultInfo
            GROUP BY className
            ORDER BY className
        """
        class_results = self.db.execute_query(sql)
        
        for row in class_results:
            class_name = row.get('className', '')
            avg_score = row.get('avg_score', 0)
            self.result_text.insert(tk.END, f"{class_name} 平均分: {avg_score:.2f} 分\n")
    
    def query_statistics(self):
        """根据选择查询统计"""
        stat_type = self.stat_type_combo.get()
        
        self.result_text.delete(1.0, tk.END)
        
        if stat_type == '全部统计':
            self.load_statistics()
        elif stat_type == '课程平均分统计':
            course = self.course_combo.get()
            selected_class = self.class_combo.get()
            if course == '全部':
                courses = ['数据库原理', '计算机网络', 'PCB设计']
                for c in courses:
                    avg_score = self.get_course_average(c, selected_class)
                    if avg_score is not None:
                        class_info = f"（{selected_class}）" if selected_class != '全部' else ""
                        self.result_text.insert(tk.END, f"《{c}》{class_info} 课程平均分: {avg_score:.2f} 分\n")
            else:
                avg_score = self.get_course_average(course, selected_class)
                if avg_score is not None:
                    class_info = f"（{selected_class}）" if selected_class != '全部' else ""
                    self.result_text.insert(tk.END, f"《{course}》{class_info} 课程平均分: {avg_score:.2f} 分\n")
                else:
                    self.result_text.insert(tk.END, f"未找到《{course}》课程的成绩数据\n")
        elif stat_type == '学生个人平均分统计':
            student_name = self.student_entry.get().strip()
            if not student_name:
                messagebox.showwarning("警告", "请输入学生姓名")
                return
            avg_score = self.get_student_average(student_name)
            if avg_score is not None:
                self.result_text.insert(tk.END, f"{student_name} 的三门课平均成绩: {avg_score:.2f} 分\n")
            else:
                self.result_text.insert(tk.END, f"未找到学生 '{student_name}' 的成绩数据\n")
        elif stat_type == '班级平均分统计':
            selected_class = self.class_combo.get()
            course = self.course_combo.get()
            
            conditions = []
            params = []
            
            if selected_class and selected_class != '全部':
                conditions.append("className = %s")
                params.append(selected_class)
            
            if course and course != '全部':
                conditions.append("subName = %s")
                params.append(course)
            
            if conditions:
                where_clause = "WHERE " + " AND ".join(conditions)
                sql = f"""
                    SELECT className, AVG(result) as avg_score
                    FROM v_resultInfo
                    {where_clause}
                    GROUP BY className
                    ORDER BY className
                """
            else:
                sql = """
                    SELECT className, AVG(result) as avg_score
                    FROM v_resultInfo
                    GROUP BY className
                    ORDER BY className
                """
                params = None
            
            class_results = self.db.execute_query(sql, tuple(params) if params else None)
            
            if class_results:
                self.result_text.insert(tk.END, "【班级平均分统计】\n")
                self.result_text.insert(tk.END, "-" * 40 + "\n\n")
                for row in class_results:
                    class_name = row.get('className', '')
                    avg_score = row.get('avg_score', 0)
                    course_info = f"（{course}）" if course != '全部' else ""
                    self.result_text.insert(tk.END, f"{class_name}{course_info} 平均分: {avg_score:.2f} 分\n")
            else:
                self.result_text.insert(tk.END, "未找到班级成绩数据\n")
    
    def get_course_average(self, course_name, class_name=None):
        """获取课程平均分"""
        conditions = ["subName = %s"]
        params = [course_name]
        
        if class_name and class_name != '全部':
            conditions.append("className = %s")
            params.append(class_name)
        
        where_clause = "WHERE " + " AND ".join(conditions)
        sql = f"""
            SELECT AVG(result) as avg_score
            FROM v_resultInfo
            {where_clause}
        """
        results = self.db.execute_query(sql, tuple(params))
        if results and results[0].get('avg_score'):
            return float(results[0].get('avg_score'))
        return None
    
    def get_student_average(self, student_name):
        """获取学生个人平均分"""
        sql = """
            SELECT AVG(result) as avg_score
            FROM v_resultInfo
            WHERE stuName = %s
        """
        results = self.db.execute_query(sql, (student_name,))
        if results and results[0].get('avg_score'):
            return float(results[0].get('avg_score'))
        return None

