# 学生成绩管理系统

基于 Python + Tkinter + MySQL 的可视化学生成绩管理系统

## 功能特性

- 📋 **学生信息管理**：查询和显示学生基本信息（学号、姓名、性别、年级、班级）
- 📊 **学生成绩查询**：查询和显示学生各科成绩（平时成绩、期末成绩）
- 📈 **成绩统计分析**：统计课程平均分、学生个人平均分、班级平均分
- 📉 **成绩可视化展示**：使用 Matplotlib 绘制柱状图、折线图、饼图

## 系统要求

- Python 3.7+
- MySQL 5.7+ 或 MySQL 8.0+
- 数据库：`student_score_db`

## 安装步骤

### 1. 安装 Python 依赖

```bash
pip install -r requirements.txt
```

### 2. 配置数据库连接

编辑 `db_connection.py` 文件，修改数据库连接参数：

```python
self.host = 'localhost'      # 数据库主机地址
self.port = 3306             # 数据库端口
self.user = 'root'           # 数据库用户名
self.password = 'root'       # 数据库密码（请修改为实际密码）
self.database = 'student_score_db'  # 数据库名称
```

### 3. 确保数据库已创建

确保 MySQL 数据库中已创建 `student_score_db` 数据库，并包含以下表和视图：

- **表**：`tb_grade`, `tb_class`, `tb_student`, `tb_subject`, `tb_examkinds`, `tb_result`
- **视图**：`v_studentInfo`, `v_resultInfo`

## 运行方式

### 方式一：在 PyCharm 中运行

1. 打开 PyCharm
2. 打开项目文件夹
3. 右键点击 `main.py` 文件
4. 选择 "Run 'main'"

### 方式二：命令行运行

```bash
python main.py
```

## 使用说明

### 主界面

系统启动后，会显示主界面，包含四个功能模块入口：

1. **学生信息管理**：点击进入学生信息查询界面
2. **学生成绩查询**：点击进入成绩查询界面
3. **成绩统计分析**：点击进入统计分析界面
4. **成绩可视化展示**：点击进入可视化图表界面

### 学生信息管理

- 显示所有学生的基本信息
- 支持按学号或姓名搜索
- 点击"刷新"按钮可重新加载所有数据

### 学生成绩查询

- 显示所有学生的成绩信息
- 支持按学生姓名和课程名称筛选
- 显示成绩类型（平时成绩、期末成绩）

### 成绩统计分析

- **课程平均分统计**：统计各门课程的平均分
- **学生个人平均分统计**：统计指定学生的平均成绩
- **班级平均分统计**：统计各班级的平均分
- 支持选择统计类型进行单独查询

### 成绩可视化展示

提供三种图表类型：

1. **柱状图**：各学生平均成绩对比（显示前15名学生）
2. **折线图**：某学生不同课程成绩趋势（需输入学生姓名）
3. **饼图**：成绩区间分布（优秀/良好/中等/及格/不及格）

## 项目结构

```
学生成绩管理系统/
├── main.py                      # 主程序入口
├── db_connection.py             # 数据库连接模块
├── student_info_module.py       # 学生信息管理模块
├── score_query_module.py        # 成绩查询模块
├── score_statistics_module.py   # 成绩统计分析模块
├── score_visualization_module.py # 成绩可视化模块
├── requirements.txt             # Python 依赖包
├── README.md                    # 项目说明文档
└── info.md                      # 需求文档
```

## 技术栈

- **GUI 框架**：Tkinter（Python 标准库）
- **数据库**：MySQL + PyMySQL
- **数据可视化**：Matplotlib
- **数据处理**：NumPy

## 注意事项

1. 首次运行前，请确保已正确配置数据库连接参数
2. 确保 MySQL 服务已启动
3. 确保数据库中存在必要的数据表和视图
4. 如果遇到中文显示问题，请确保数据库字符集为 `utf8mb4`

## 常见问题

### Q: 数据库连接失败？

A: 请检查：
- MySQL 服务是否启动
- 数据库连接参数是否正确
- 数据库 `student_score_db` 是否存在
- 用户名和密码是否正确

### Q: 图表无法显示？

A: 请确保已安装 matplotlib：
```bash
pip install matplotlib
```

### Q: 中文显示乱码？

A: 确保数据库字符集为 `utf8mb4`，并且数据库连接时指定了正确的字符集。

## 后续扩展

- [ ] 添加登录模块
- [ ] 添加成绩录入功能
- [ ] 添加成绩修改和删除功能
- [ ] 导出成绩报表（Excel/PDF）
- [ ] Web 化应用（Flask/Django）

## 作者

物联网工程专业 - 课程设计项目

## 许可证

本项目仅用于学习和教学目的。

