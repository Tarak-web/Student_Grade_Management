"""
学生信息导入模块
支持手动添加和Excel批量导入学生信息
"""
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import pandas as pd
import os


class StudentImportModule:
    """学生信息导入模块类"""

    def __init__(self, parent, db):
        """初始化学生信息导入窗口"""
        self.db = db
        self.window = tk.Toplevel(parent)
        self.window.title("学生信息导入")
        self.window.geometry("800x700")
        self.window.resizable(True, True)

        self.create_interface()
        self.load_class_and_grade_data()

    def create_interface(self):
        """创建界面"""
        # 标题
        title_label = tk.Label(
            self.window,
            text="学生信息导入",
            font=("微软雅黑", 18, "bold"),
            pady=10
        )
        title_label.pack()

        # 创建选项卡
        notebook = ttk.Notebook(self.window)
        notebook.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        # 手动添加选项卡
        manual_frame = tk.Frame(notebook)
        notebook.add(manual_frame, text="手动添加")
        self.create_manual_add_interface(manual_frame)

        # Excel导入选项卡
        excel_frame = tk.Frame(notebook)
        notebook.add(excel_frame, text="Excel批量导入")
        self.create_excel_import_interface(excel_frame)

    def create_manual_add_interface(self, parent):
        """创建手动添加界面"""
        # 输入区域
        input_frame = tk.Frame(parent)
        input_frame.pack(pady=20, padx=30, fill=tk.BOTH, expand=True)

        # 学号
        tk.Label(input_frame, text="学号 *:", font=("微软雅黑", 11)).grid(row=0, column=0, sticky=tk.W, pady=8)
        self.stu_id_entry = tk.Entry(input_frame, font=("微软雅黑", 11), width=25)
        self.stu_id_entry.grid(row=0, column=1, pady=8, padx=10)

        # 姓名
        tk.Label(input_frame, text="姓名 *:", font=("微软雅黑", 11)).grid(row=1, column=0, sticky=tk.W, pady=8)
        self.stu_name_entry = tk.Entry(input_frame, font=("微软雅黑", 11), width=25)
        self.stu_name_entry.grid(row=1, column=1, pady=8, padx=10)

        # 性别
        tk.Label(input_frame, text="性别 *:", font=("微软雅黑", 11)).grid(row=2, column=0, sticky=tk.W, pady=8)
        self.sex_combo = ttk.Combobox(input_frame, font=("微软雅黑", 11), width=22, state="readonly")
        self.sex_combo['values'] = ('男', '女')
        self.sex_combo.current(0)
        self.sex_combo.grid(row=2, column=1, pady=8, padx=10)

        # 年级
        tk.Label(input_frame, text="年级 *:", font=("微软雅黑", 11)).grid(row=3, column=0, sticky=tk.W, pady=8)
        self.grade_combo = ttk.Combobox(input_frame, font=("微软雅黑", 11), width=22, state="readonly")
        self.grade_combo.grid(row=3, column=1, pady=8, padx=10)

        # 班级
        tk.Label(input_frame, text="班级 *:", font=("微软雅黑", 11)).grid(row=4, column=0, sticky=tk.W, pady=8)
        self.class_combo = ttk.Combobox(input_frame, font=("微软雅黑", 11), width=22, state="readonly")
        self.class_combo.grid(row=4, column=1, pady=8, padx=10)

        # 年龄
        tk.Label(input_frame, text="年龄:", font=("微软雅黑", 11)).grid(row=5, column=0, sticky=tk.W, pady=8)
        self.age_entry = tk.Entry(input_frame, font=("微软雅黑", 11), width=25)
        self.age_entry.grid(row=5, column=1, pady=8, padx=10)

        # 联系方式
        tk.Label(input_frame, text="联系方式:", font=("微软雅黑", 11)).grid(row=6, column=0, sticky=tk.W, pady=8)
        self.phone_entry = tk.Entry(input_frame, font=("微软雅黑", 11), width=25)
        self.phone_entry.grid(row=6, column=1, pady=8, padx=10)

        # 地址
        tk.Label(input_frame, text="地址:", font=("微软雅黑", 11)).grid(row=7, column=0, sticky=tk.W, pady=8)
        self.address_entry = tk.Entry(input_frame, font=("微软雅黑", 11), width=25)
        self.address_entry.grid(row=7, column=1, pady=8, padx=10)

        # 按钮区域
        button_frame = tk.Frame(parent)
        button_frame.pack(pady=20)

        add_btn = tk.Button(
            button_frame,
            text="添加学生",
            command=self.add_student_manual,
            bg="#2ecc71",
            fg="white",
            font=("微软雅黑", 12, "bold"),
            width=15,
            height=2,
            cursor="hand2"
        )
        add_btn.pack(side=tk.LEFT, padx=10)

        clear_btn = tk.Button(
            button_frame,
            text="清空表单",
            command=self.clear_form,
            bg="#95a5a6",
            fg="white",
            font=("微软雅黑", 12),
            width=15,
            height=2,
            cursor="hand2"
        )
        clear_btn.pack(side=tk.LEFT, padx=10)

    def create_excel_import_interface(self, parent):
        """创建Excel导入界面"""
        # 说明区域
        info_frame = tk.Frame(parent, bg="#ecf0f1")
        info_frame.pack(fill=tk.X, padx=20, pady=10)

        info_text = """
Excel文件格式要求：
1. 文件格式：.xlsx 或 .xls
2. 第一行必须包含表头，列名如下（顺序可调整）：
   - 学号（必填）
   - 姓名（必填）
   - 性别（必填，男/女）
   - 年级（必填，如：大一、大二、大三、大四）
   - 班级（必填）
   - 年龄（可选）
   - 联系方式（可选）
   - 地址（可选）
3. 从第二行开始为数据
        """
        info_label = tk.Label(
            info_frame,
            text=info_text.strip(),
            font=("微软雅黑", 10),
            bg="#ecf0f1",
            justify=tk.LEFT,
            anchor=tk.W
        )
        info_label.pack(padx=15, pady=10)

        # 文件选择区域
        file_frame = tk.Frame(parent)
        file_frame.pack(pady=20, padx=30, fill=tk.X)

        tk.Label(file_frame, text="选择Excel文件:", font=("微软雅黑", 11)).pack(side=tk.LEFT, padx=5)
        self.file_path_var = tk.StringVar()
        file_entry = tk.Entry(file_frame, textvariable=self.file_path_var, font=("微软雅黑", 10), width=40,
                              state="readonly")
        file_entry.pack(side=tk.LEFT, padx=5)

        browse_btn = tk.Button(
            file_frame,
            text="浏览",
            command=self.browse_file,
            bg="#3498db",
            fg="white",
            font=("微软雅黑", 10),
            width=10,
            cursor="hand2"
        )
        browse_btn.pack(side=tk.LEFT, padx=5)

        # 导入按钮
        import_frame = tk.Frame(parent)
        import_frame.pack(pady=20)

        import_btn = tk.Button(
            import_frame,
            text="开始导入",
            command=self.import_from_excel,
            bg="#2ecc71",
            fg="white",
            font=("微软雅黑", 12, "bold"),
            width=15,
            height=2,
            cursor="hand2"
        )
        import_btn.pack()

        # 结果显示区域
        result_frame = tk.Frame(parent)
        result_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        self.result_text = tk.Text(
            result_frame,
            font=("微软雅黑", 10),
            wrap=tk.WORD,
            bg="#f8f9fa",
            height=10
        )
        self.result_text.pack(fill=tk.BOTH, expand=True)

    def load_class_and_grade_data(self):
        """加载年级和班级数据"""
        # 加载年级
        sql = "SELECT gradeID, gradeName FROM tb_grade ORDER BY gradeID"
        grades = self.db.execute_query(sql)
        grade_list = []
        self.grade_dict = {}
        for row in grades:
            grade_name = row.get('gradeName', '')
            grade_id = row.get('gradeID', 0)
            grade_list.append(grade_name)
            self.grade_dict[grade_name] = grade_id
        self.grade_combo['values'] = tuple(grade_list)
        if grade_list:
            self.grade_combo.current(0)
            self.on_grade_change()

        # 绑定年级变化事件
        self.grade_combo.bind('<<ComboboxSelected>>', lambda e: self.on_grade_change())

    def on_grade_change(self):
        """年级选择变化时更新班级列表"""
        selected_grade = self.grade_combo.get()
        if not selected_grade:
            return

        grade_id = self.grade_dict.get(selected_grade)
        if not grade_id:
            return

        sql = "SELECT classID, className FROM tb_class WHERE gradeID = %s ORDER BY classID"
        classes = self.db.execute_query(sql, (grade_id,))
        class_list = []
        self.class_dict = {}
        for row in classes:
            class_name = row.get('className', '')
            class_id = row.get('classID', 0)
            class_list.append(class_name)
            self.class_dict[class_name] = class_id

        self.class_combo['values'] = tuple(class_list)
        if class_list:
            self.class_combo.current(0)
        else:
            # 如果没有班级，清空选择
            self.class_combo.set('')

    def add_student_manual(self):
        """手动添加学生"""
        # 获取输入数据
        stu_id = self.stu_id_entry.get().strip()
        stu_name = self.stu_name_entry.get().strip()
        sex = self.sex_combo.get()
        grade_name = self.grade_combo.get()
        class_name = self.class_combo.get()
        age = self.age_entry.get().strip()
        phone = self.phone_entry.get().strip()
        address = self.address_entry.get().strip()

        # 验证必填项
        if not stu_id or not stu_name or not sex or not grade_name or not class_name:
            messagebox.showwarning("警告", "请填写所有必填项（标有*的字段）")
            return

        # 检查学号是否已存在
        check_sql = "SELECT * FROM tb_student WHERE stuID = %s"
        existing = self.db.execute_query(check_sql, (stu_id,))
        if existing:
            messagebox.showerror("错误", f"学号 {stu_id} 已存在！")
            return

        # 获取年级和班级ID
        grade_id = self.grade_dict.get(grade_name)
        class_id = self.class_dict.get(class_name)

        if not grade_id or not class_id:
            messagebox.showerror("错误", "年级或班级信息无效")
            return

        # 插入数据
        insert_sql = """
            INSERT INTO tb_student (stuID, stuName, classID, gradeID, age, sex, phone, address)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        age_value = int(age) if age and age.isdigit() else None

        success = self.db.execute_update(
            insert_sql,
            (stu_id, stu_name, class_id, grade_id, age_value, sex, phone or None, address or None)
        )

        if success:
            messagebox.showinfo("成功", f"学生 {stu_name}（学号：{stu_id}）添加成功！")
            self.clear_form()
        else:
            messagebox.showerror("错误", "添加失败，请检查数据格式")

    def clear_form(self):
        """清空表单"""
        self.stu_id_entry.delete(0, tk.END)
        self.stu_name_entry.delete(0, tk.END)
        self.sex_combo.current(0)
        self.age_entry.delete(0, tk.END)
        self.phone_entry.delete(0, tk.END)
        self.address_entry.delete(0, tk.END)
        if self.grade_combo['values']:
            self.grade_combo.current(0)
            self.on_grade_change()

    def browse_file(self):
        """浏览文件"""
        file_path = filedialog.askopenfilename(
            title="选择Excel文件",
            filetypes=[("Excel文件", "*.xlsx *.xls"), ("所有文件", "*.*")]
        )
        if file_path:
            self.file_path_var.set(file_path)

    def import_from_excel(self):
        """从Excel导入学生信息"""
        file_path = self.file_path_var.get().strip()

        if not file_path:
            messagebox.showwarning("警告", "请先选择Excel文件")
            return

        if not os.path.exists(file_path):
            messagebox.showerror("错误", "文件不存在")
            return

        try:
            # 读取Excel文件
            df = pd.read_excel(file_path)

            # 检查必要的列
            required_columns = ['学号', '姓名', '性别', '年级', '班级']
            missing_columns = [col for col in required_columns if col not in df.columns]

            if missing_columns:
                messagebox.showerror("错误", f"Excel文件缺少必要的列：{', '.join(missing_columns)}")
                return

            # 获取年级和班级映射
            grade_sql = "SELECT gradeID, gradeName FROM tb_grade"
            grades = self.db.execute_query(grade_sql)
            grade_map = {row.get('gradeName', ''): row.get('gradeID', 0) for row in grades}

            class_sql = "SELECT classID, className, gradeID FROM tb_class"
            classes = self.db.execute_query(class_sql)
            class_map = {}
            for row in classes:
                class_name = row.get('className', '')
                class_id = row.get('classID', 0)
                grade_id = row.get('gradeID', 0)
                class_map[class_name] = (class_id, grade_id)

            # 处理数据
            success_count = 0
            fail_count = 0
            fail_list = []

            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(tk.END, "开始导入...\n\n")

            for index, row in df.iterrows():
                try:
                    stu_id = str(row['学号']).strip()
                    stu_name = str(row['姓名']).strip()
                    sex = str(row['性别']).strip()
                    grade_name = str(row['年级']).strip()
                    class_name = str(row['班级']).strip()

                    # 验证必填项
                    if not all([stu_id, stu_name, sex, grade_name, class_name]):
                        fail_count += 1
                        fail_list.append(f"第{index + 2}行：必填项为空")
                        continue

                    # 检查学号是否已存在
                    check_sql = "SELECT * FROM tb_student WHERE stuID = %s"
                    existing = self.db.execute_query(check_sql, (stu_id,))
                    if existing:
                        fail_count += 1
                        fail_list.append(f"第{index + 2}行：学号 {stu_id} 已存在")
                        continue

                    # 获取年级和班级ID
                    grade_id = grade_map.get(grade_name)
                    if not grade_id:
                        fail_count += 1
                        fail_list.append(f"第{index + 2}行：年级 '{grade_name}' 不存在")
                        continue

                    class_info = class_map.get(class_name)
                    if not class_info or class_info[1] != grade_id:
                        fail_count += 1
                        fail_list.append(f"第{index + 2}行：班级 '{class_name}' 不存在或不属于该年级")
                        continue

                    class_id = class_info[0]

                    # 获取可选字段
                    age = None
                    if '年龄' in df.columns:
                        age_val = row['年龄']
                        if pd.notna(age_val):
                            try:
                                age = int(float(age_val))
                            except:
                                pass

                    phone = None
                    if '联系方式' in df.columns:
                        phone_val = row['联系方式']
                        if pd.notna(phone_val):
                            phone = str(phone_val).strip() or None

                    address = None
                    if '地址' in df.columns:
                        address_val = row['地址']
                        if pd.notna(address_val):
                            address = str(address_val).strip() or None

                    # 插入数据
                    insert_sql = """
                        INSERT INTO tb_student (stuID, stuName, classID, gradeID, age, sex, phone, address)
                        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                    """

                    if self.db.execute_update(
                            insert_sql,
                            (stu_id, stu_name, class_id, grade_id, age, sex, phone, address)
                    ):
                        success_count += 1
                        self.result_text.insert(tk.END, f"✓ 第{index + 2}行：{stu_name}（{stu_id}）导入成功\n")
                    else:
                        fail_count += 1
                        fail_list.append(f"第{index + 2}行：数据库插入失败")
                
                except Exception as e:
                    fail_count += 1
                    fail_list.append(f"第{index + 2}行：{str(e)}")
            
            # 显示结果
            self.result_text.insert(tk.END, f"\n导入完成！\n")
            self.result_text.insert(tk.END, f"成功：{success_count} 条\n")
            self.result_text.insert(tk.END, f"失败：{fail_count} 条\n")
            
            if fail_list:
                self.result_text.insert(tk.END, f"\n失败详情：\n")
                for fail_item in fail_list:
                    self.result_text.insert(tk.END, f"  - {fail_item}\n")
            
            messagebox.showinfo("导入完成", f"成功导入 {success_count} 条记录，失败 {fail_count} 条")
            
        except Exception as e:
            messagebox.showerror("错误", f"导入失败：{str(e)}")
            self.result_text.insert(tk.END, f"错误：{str(e)}\n")
