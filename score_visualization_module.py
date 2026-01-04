"""
成绩可视化展示模块
使用 Matplotlib 绘制各种图表
"""
import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib
import numpy as np
import warnings

# 抑制 libpng 警告
warnings.filterwarnings('ignore', category=UserWarning, message='.*iCCP.*')

# 配置 matplotlib 中文字体支持
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'Arial Unicode MS']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号


class ScoreVisualizationModule:
    """成绩可视化展示模块类"""
    
    def __init__(self, parent, db):
        """初始化可视化窗口"""
        self.db = db
        self.window = tk.Toplevel(parent)
        self.window.title("成绩可视化展示")
        self.window.geometry("1200x700")
        self.window.resizable(True, True)
        
        self.create_interface()
        self.load_default_chart()
    
    def create_interface(self):
        """创建界面"""
        # 标题
        title_label = tk.Label(
            self.window,
            text="成绩可视化展示",
            font=("微软雅黑", 18, "bold"),
            pady=10
        )
        title_label.pack()
        
        # 图表选择区域
        chart_frame = tk.Frame(self.window)
        chart_frame.pack(pady=10, padx=20, fill=tk.X)
        
        tk.Label(chart_frame, text="图表类型:", font=("微软雅黑", 10)).pack(side=tk.LEFT, padx=5)
        self.chart_type_combo = ttk.Combobox(chart_frame, font=("微软雅黑", 10), width=20, state="readonly")
        self.chart_type_combo['values'] = (
            '各学生平均成绩对比（柱状图）',
            '学生不同课程成绩（折线图）',
            '成绩区间分布（饼图）'
        )
        self.chart_type_combo.current(0)
        self.chart_type_combo.pack(side=tk.LEFT, padx=5)
        
        # 班级选择
        tk.Label(chart_frame, text="班级:", font=("微软雅黑", 10)).pack(side=tk.LEFT, padx=5)
        self.class_combo = ttk.Combobox(chart_frame, font=("微软雅黑", 10), width=15, state="readonly")
        self.class_combo.pack(side=tk.LEFT, padx=5)
        self.load_class_list()
        
        # 课程选择
        tk.Label(chart_frame, text="课程:", font=("微软雅黑", 10)).pack(side=tk.LEFT, padx=5)
        self.course_combo = ttk.Combobox(chart_frame, font=("微软雅黑", 10), width=15, state="readonly")
        self.course_combo['values'] = ('全部', '数据库原理', '计算机网络', 'PCB设计')
        self.course_combo.current(0)
        self.course_combo.pack(side=tk.LEFT, padx=5)
        
        # 学生选择（用于折线图）
        tk.Label(chart_frame, text="学生姓名:", font=("微软雅黑", 10)).pack(side=tk.LEFT, padx=5)
        self.student_entry = tk.Entry(chart_frame, font=("微软雅黑", 10), width=15)
        self.student_entry.pack(side=tk.LEFT, padx=5)
        
        # 生成图表按钮
        generate_btn = tk.Button(
            chart_frame,
            text="生成图表",
            command=self.generate_chart,
            bg="#3498db",
            fg="white",
            font=("微软雅黑", 10),
            width=12
        )
        generate_btn.pack(side=tk.LEFT, padx=5)
        
        # 图表显示区域
        self.chart_frame = tk.Frame(self.window)
        self.chart_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
    
    def load_class_list(self):
        """加载班级列表"""
        sql = "SELECT DISTINCT className FROM v_resultInfo ORDER BY className"
        results = self.db.execute_query(sql)
        class_list = ['全部']
        for row in results:
            class_list.append(row.get('className', ''))
        self.class_combo['values'] = tuple(class_list)
        self.class_combo.current(0)
    
    def load_default_chart(self):
        """加载默认图表（柱状图）"""
        self.generate_student_average_bar_chart()
    
    def generate_chart(self):
        """根据选择生成图表"""
        chart_type = self.chart_type_combo.get()
        
        # 清除现有图表
        for widget in self.chart_frame.winfo_children():
            widget.destroy()
        
        selected_class = self.class_combo.get()
        course = self.course_combo.get()
        
        if chart_type == '各学生平均成绩对比（柱状图）':
            self.generate_student_average_bar_chart(selected_class, course)
        elif chart_type == '学生不同课程成绩（折线图）':
            student_name = self.student_entry.get().strip()
            if not student_name:
                messagebox.showwarning("警告", "请输入学生姓名")
                return
            self.generate_student_course_line_chart(student_name, selected_class)
        elif chart_type == '成绩区间分布（饼图）':
            self.generate_score_distribution_pie_chart(selected_class, course)
    
    def generate_student_average_bar_chart(self, class_name=None, course=None):
        """生成各学生平均成绩对比柱状图"""
        # 构建查询条件
        conditions = []
        params = []
        
        if class_name and class_name != '全部':
            conditions.append("className = %s")
            params.append(class_name)
        
        if course and course != '全部':
            conditions.append("subName = %s")
            params.append(course)
        
        where_clause = "WHERE " + " AND ".join(conditions) if conditions else ""
        
        # 查询数据
        sql = f"""
            SELECT stuName, AVG(result) as avg_score
            FROM v_resultInfo
            {where_clause}
            GROUP BY stuName
            ORDER BY avg_score DESC
            LIMIT 15
        """
        results = self.db.execute_query(sql, tuple(params) if params else None)
        
        if not results:
            messagebox.showinfo("提示", "未找到成绩数据")
            return
        
        # 提取数据
        students = [row.get('stuName', '') for row in results]
        scores = [float(row.get('avg_score', 0)) for row in results]
        
        # 创建图表
        fig, ax = plt.subplots(figsize=(12, 6))
        bars = ax.bar(range(len(students)), scores, color='#3498db', alpha=0.7)
        
        # 设置标题和标签
        title = '各学生平均成绩对比'
        if class_name and class_name != '全部':
            title += f'（{class_name}）'
        if course and course != '全部':
            title += f' - {course}'
        ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('学生姓名', fontsize=12)
        ax.set_ylabel('平均成绩', fontsize=12)
        ax.set_xticks(range(len(students)))
        ax.set_xticklabels(students, rotation=45, ha='right')
        ax.grid(axis='y', alpha=0.3)
        
        # 在柱状图上显示数值
        for i, (bar, score) in enumerate(zip(bars, scores)):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{score:.1f}',
                   ha='center', va='bottom', fontsize=9)
        
        plt.tight_layout()
        
        # 嵌入到Tkinter窗口
        canvas = FigureCanvasTkAgg(fig, self.chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
    
    def generate_student_course_line_chart(self, student_name, class_name=None):
        """生成学生不同课程成绩折线图"""
        # 构建查询条件
        conditions = ["stuName = %s"]
        params = [student_name]
        
        if class_name and class_name != '全部':
            conditions.append("className = %s")
            params.append(class_name)
        
        where_clause = "WHERE " + " AND ".join(conditions)
        
        # 查询数据
        sql = f"""
            SELECT subName, kindName, result
            FROM v_resultInfo
            {where_clause}
            ORDER BY subName, kindName
        """
        results = self.db.execute_query(sql, tuple(params))
        
        if not results:
            messagebox.showinfo("提示", f"未找到学生 '{student_name}' 的成绩数据")
            return
        
        # 组织数据
        courses = {}
        for row in results:
            course = row.get('subName', '')
            kind = row.get('kindName', '')
            score = float(row.get('result', 0))
            
            if course not in courses:
                courses[course] = {}
            courses[course][kind] = score
        
        # 创建图表
        fig, ax = plt.subplots(figsize=(10, 6))
        
        # 准备数据
        course_names = list(courses.keys())
        x_pos = np.arange(len(course_names))
        width = 0.35
        
        # 获取成绩类型
        kinds = ['平时成绩', '期末成绩']
        kind_data = {kind: [] for kind in kinds}
        
        for course in course_names:
            for kind in kinds:
                kind_data[kind].append(courses[course].get(kind, 0))
        
        # 绘制折线图
        for i, kind in enumerate(kinds):
            ax.plot(x_pos, kind_data[kind], marker='o', linewidth=2, 
                   markersize=8, label=kind)
        
        # 设置标题和标签
        title = f'{student_name} 不同课程成绩'
        if class_name and class_name != '全部':
            title += f'（{class_name}）'
        ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('课程名称', fontsize=12)
        ax.set_ylabel('成绩', fontsize=12)
        ax.set_xticks(x_pos)
        ax.set_xticklabels(course_names, rotation=15, ha='right')
        ax.legend()
        ax.grid(True, alpha=0.3)
        ax.set_ylim([0, 100])
        
        plt.tight_layout()
        
        # 嵌入到Tkinter窗口
        canvas = FigureCanvasTkAgg(fig, self.chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
    
    def generate_score_distribution_pie_chart(self, class_name=None, course=None):
        """生成成绩区间分布饼图"""
        # 构建查询条件
        conditions = []
        params = []
        
        if class_name and class_name != '全部':
            conditions.append("className = %s")
            params.append(class_name)
        
        if course and course != '全部':
            conditions.append("subName = %s")
            params.append(course)
        
        where_clause = "WHERE " + " AND ".join(conditions) if conditions else ""
        
        # 查询数据并分类
        sql = f"SELECT result FROM v_resultInfo {where_clause}"
        results = self.db.execute_query(sql, tuple(params) if params else None)
        
        if not results:
            messagebox.showinfo("提示", "未找到成绩数据")
            return
        
        # 统计成绩区间
        excellent = 0  # 优秀 (90-100)
        good = 0       # 良好 (80-89)
        medium = 0     # 中等 (70-79)
        pass_score = 0 # 及格 (60-69)
        fail = 0       # 不及格 (<60)
        
        for row in results:
            score = float(row.get('result', 0))
            if score >= 90:
                excellent += 1
            elif score >= 80:
                good += 1
            elif score >= 70:
                medium += 1
            elif score >= 60:
                pass_score += 1
            else:
                fail += 1
        
        # 准备数据
        labels = ['优秀 (90-100)', '良好 (80-89)', '中等 (70-79)', '及格 (60-69)', '不及格 (<60)']
        sizes = [excellent, good, medium, pass_score, fail]
        colors = ['#2ecc71', '#3498db', '#f39c12', '#e67e22', '#e74c3c']
        explode = (0.05, 0, 0, 0, 0)  # 突出显示优秀
        
        # 创建图表
        fig, ax = plt.subplots(figsize=(10, 8))
        ax.pie(sizes, explode=explode, labels=labels, colors=colors, autopct='%1.1f%%',
               shadow=True, startangle=90, textprops={'fontsize': 11})
        title = '成绩区间分布'
        if class_name and class_name != '全部':
            title += f'（{class_name}）'
        if course and course != '全部':
            title += f' - {course}'
        ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
        
        plt.tight_layout()
        
        # 嵌入到Tkinter窗口
        canvas = FigureCanvasTkAgg(fig, self.chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

