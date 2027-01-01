"""第 7、10、11 章原生 SVG 图表（含 UML 9 图、等价类、逻辑覆盖、流图映射）。"""
from figures import (
    FIGURES, BLUE, TEAL, RED, AMBER, PURPLE, INK, GRAY,
    wrap, text, line, path, rect, box, circle, actor, dot, titlebar, register, flow, tree, grid,
)

# ---------- 第 7 章（UML 9 种图，非特别重点，标注要点） ----------
grid(
    'oo-pillars',
    '面向对象核心特性与 4 大优势（第 7 章）',
    [
        ('抽象 & 封装', '聚焦本质特征忽略细节；\n属性与方法封装在类内部保护'),
        ('继承 & 多态', '父类一般、子类特殊；\n同名方法不同行为（重写外壳不变）'),
        ('4 大优势', '符合人类思维习惯 · 可复用性好\n稳定性好 · 可维护性好'),
        ('实施 4 阶段', 'OOA 分析 → OOD 设计\n→ OOP 实现 → OOT 测试'),
    ],
    cols=2, cell_h=112, accent=PURPLE,
)

grid(
    'uml-9-taxonomy',
    '本课件 UML 9 种图体系（静态 5 图 + 动态 4 图）',
    [
        ('静态建模机制（5 图）', '• 用例图（需求功能）　• 类图（含包图）\n• 对象图（实例快照）　• 组件图（物理代码）\n• 部署图（软硬件结点）'),
        ('动态建模机制（4 图）', '• 顺序图（时间顺序交互）　• 协作图（上下文交互）\n• 状态图（对象生命周期）　• 活动图（工作流并发）'),
        ('物理架构 vs 逻辑架构', '物理架构（实现图）：组件图 + 部署图\n逻辑架构：其余 7 种图'),
    ],
    cols=3, cell_h=136, accent=BLUE,
)

# 机票预订用例图（严格还原 Slide 23：清晰间距 + 空心三角泛化 + 无箭头外部系统关联）
b = titlebar('UML 用例图示例：机票预订系统（考试重点 · 还原 Slide 23）', '参与者位于系统边界外；游客与注册用户以实线空心三角泛化自“用户”；信用评价系统用关联线连接')
b += rect(235, 88, 630, 384, 'white', BLUE, 10, dash=True) + text(550, 114, '机票预订系统（系统边界）', 14, color=BLUE, weight='600')
b += actor(90, 96, '游客')
b += actor(90, 238, '用户')
b += actor(90, 380, '注册用户')
b += actor(995, 166, '信用评价系统')
b += actor(995, 344, '管理员')
# 泛化：游客 ──▷ 用户；注册用户 ──▷ 用户（游客标签在 y=191，用户头顶在 y=226，用户标签在 y=333，注册用户头顶在 y=368）
b += line(90, 200, 90, 223, INK, marker='triangle')
b += line(90, 364, 90, 342, INK, marker='triangle')
for y, lbl in [(142, '注册'), (206, '查询航班'), (270, '购买机票'), (332, '查看行程'), (394, '退订机票')]:
    b += box(285, y - 19, 150, 38, lbl, 'ellipse', TEAL, 14)
for y, lbl in [(152, '检查信用等级'), (218, '修改信用等级'), (332, '登录'), (394, '设定航班安排')]:
    b += box(620, y - 19, 170, 38, lbl, 'ellipse', AMBER, 14)
# 参与者到用例
b += line(122, 126, 285, 142, INK)
b += line(122, 264, 285, 206, INK)
b += line(122, 398, 285, 270, INK)
b += line(122, 404, 285, 332, INK)
b += line(122, 412, 285, 394, INK)
b += line(126, 422, 620, 332, BLUE)
# 外部信用评价系统（无箭头关联线）
b += line(952, 192, 790, 152, INK, marker='')
b += line(952, 204, 790, 218, INK, marker='')
# 管理员
b += line(960, 368, 790, 332, INK)
b += line(960, 380, 790, 394, INK)
# <<include>> 示意
b += line(435, 270, 620, 152, TEAL, True) + text(524, 196, '<<include>>', 12, color=TEAL)
register('uml-usecase-ticket', '机票预订系统 UML 用例图', 'UML用例图', b, 1100, 502)

# 图书管理类图（还原 Slide 29-30）
b = titlebar('UML 类图示例：图书管理系统（本章要点）', '三栏矩形：类名 / 属性 / 操作；可见性：+ 公有 # 受保护 - 私有 ~ 包')
def uclass(x, y, w, name, attrs, ops, col=BLUE):
    h1, h2, h3 = 38, len(attrs) * 24 + 16, len(ops) * 24 + 16
    s = rect(x, y, w, h1 + h2 + h3, 'white', col, 0)
    s += line(x, y + h1, x + w, y + h1, col, marker='') + line(x, y + h1 + h2, x + w, y + h1 + h2, col, marker='')
    s += rect(x, y, w, h1, '#eef4fc' if col == BLUE else '#eef8f5', col, 0)
    s += text(x + w / 2, y + 25, name, 16, weight='650', color=INK)
    for i, a in enumerate(attrs):
        s += text(x + 12, y + h1 + 22 + i * 24, a, 13, 'start', width=28)
    for i, o in enumerate(ops):
        s += text(x + 12, y + h1 + h2 + 22 + i * 24, o, 13, 'start', width=28)
    return s
b += uclass(50, 130, 240, 'Student', ['- id: int', '- name: string'], ['+ borrowBook()', '+ returnBook()'], BLUE)
b += uclass(420, 120, 260, 'Book', ['- id: int', '- name: string', '- author: string'], ['+ getInfo()', '+ edit()'], TEAL)
b += uclass(810, 130, 240, 'Librarian', ['- id: int', '- name: string'], ['+ manageBook()', '+ checkStudent()'], PURPLE)
b += line(290, 200, 420, 200, INK, marker='') + text(355, 190, '借阅 1 — *', 13, color=BLUE)
b += line(680, 200, 810, 200, INK, marker='') + text(745, 190, '管理 * — 1', 13, color=PURPLE)
register('uml-class-lib', '图书管理系统 UML 类图', 'UML类图', b, 1100, 326)

# UML 类间 7 种关系符号对照（清理重复路径，补齐导航性）
b = titlebar('UML 类图常见关系符号对照（考试重点）', '掌握线型与箭头：空心菱形聚合、实心菱形组合、实线三角泛化、虚线三角实现、单向箭头导航')
rels = [
    (102, '关联（Association）', 'solid', '语义连接，两端可标重数 0/1/*'),
    (148, '导航性（Navigability）', 'nav', '单向实线箭头：订单→产品（反向不可查）'),
    (194, '聚合（Aggregation）', 'diamond-open', '弱整体—部分，部分可脱离整体（目录与文件）'),
    (240, '组合（Composition）', 'diamond-fill', '强整体—部分，整体管理部分生命周期（窗口与菜单）'),
    (286, '依赖（Dependency）', 'dep', '虚线箭头指向提供者（参数/属性/发消息）'),
    (332, '泛化（Generalization）', 'tri-solid', '实线空心三角指向父类（一般—特殊）'),
    (378, '实现（Realization）', 'tri-dash', '虚线空心三角指向接口（圆实现图形接口）'),
]
for y, lbl, kind, note_t in rels:
    b += text(40, y + 6, lbl, 15, 'start', weight='650', color=INK, width=22)
    b += rect(270, y - 16, 70, 32, '#eef4fc', BLUE, 0) + rect(490, y - 16, 70, 32, '#eef8f5', TEAL, 0)
    if kind == 'solid':
        b += line(340, y, 490, y, INK, marker='') + text(355, y - 8, '1', 12) + text(475, y - 8, '*', 12)
    elif kind == 'nav':
        b += line(340, y, 490, y, BLUE, False, marker='arrow')
    elif kind == 'diamond-open':
        b += f'<path d="M340,{y} L490,{y}" fill="none" stroke="{INK}" stroke-width="2" marker-start="url(#diamond-open)"/>'
    elif kind == 'diamond-fill':
        b += f'<path d="M340,{y} L490,{y}" fill="none" stroke="{INK}" stroke-width="2" marker-start="url(#diamond-fill)"/>'
    elif kind == 'dep':
        b += line(340, y, 490, y, BLUE, True, marker='arrow')
    elif kind == 'tri-solid':
        b += line(340, y, 490, y, INK, False, marker='triangle')
    elif kind == 'tri-dash':
        b += line(340, y, 490, y, TEAL, True, marker='triangle')
    b += text(585, y + 6, note_t, 14, 'start', GRAY, width=38)
register('uml-relations-full', 'UML 类图 7 种关系符号对照', 'UML类图', b, 1100, 424)

# 对象图（还原 Slides 29-30）
b = titlebar('UML 对象图示例：某一时刻实例快照（本章要点）', '对象名带下划线，格式为 对象名: 类名；通常只含名称和属性取值两栏')
def uobj(x, y, w, title, attrs, col=BLUE):
    h1, h2 = 38, len(attrs) * 24 + 16
    s = rect(x, y, w, h1 + h2, 'white', col, 0) + rect(x, y, w, h1, '#eef4fc', col, 0)
    s += text(x + w / 2, y + 25, title, 15, weight='650', underline=True, color=INK)
    for i, a in enumerate(attrs):
        s += text(x + 12, y + h1 + 22 + i * 24, a, 13, 'start', width=30)
    return s
b += uobj(45, 130, 220, 'john: Student', ['id: int = 1', 'name: string = John'], BLUE)
b += uobj(375, 118, 350, 'se: Book', ['id: int = 17', 'name: string = software engineering', 'author: string = Dbernd'], TEAL)
b += uobj(835, 130, 220, 'jim: Librarian', ['id: int = 13', 'name: string = Jim'], PURPLE)
b += line(265, 178, 375, 178, INK, marker='') + line(725, 178, 835, 178, INK, marker='')
register('uml-object-lib', '图书管理系统 UML 对象图快照', 'UML对象图', b, 1100, 276)

# 用户登录顺序图（还原 Slide 45）
b = titlebar('UML 顺序图示例：用户登录（强调时间顺序）', '生命线为垂直虚线，细长矩形为控制焦点，水平箭头传递消息')
objs = [(130, '操作者: User'), (405, '用户登录界面'), (685, '用户登录控制类'), (960, '用户登录实体类')]
for x, lbl in objs:
    b += box(x - 82, 92, 164, 42, lbl, 'sharp', BLUE, 13) + line(x, 134, x, 354, GRAY, True, marker='')
b += rect(124, 150, 12, 188, 'white', INK, 0)
b += rect(399, 150, 12, 188, 'white', INK, 0)
b += rect(679, 182, 12, 122, 'white', INK, 0)
b += rect(954, 214, 12, 58, 'white', INK, 0)
b += line(136, 156, 399, 156, INK) + text(267, 146, '1: 登录系统', 13)
b += line(411, 188, 679, 188, INK) + text(545, 178, '2: 验证用户身份', 13)
b += line(691, 220, 954, 220, INK) + text(822, 210, '3: 查找用户记录', 13)
b += line(954, 266, 691, 266, TEAL, True) + text(822, 256, '4: 返回查询结果', 13, color=TEAL)
b += line(679, 298, 411, 298, TEAL, True) + text(545, 288, '5: 为用户授权', 13, color=TEAL)
b += line(399, 330, 136, 330, TEAL, True) + text(267, 320, '6: 显示登录信息', 13, color=TEAL)
register('uml-seq-login', '用户登录 UML 顺序图', 'UML顺序图', b, 1100, 384)

# 协作图（Slide 47）
b = titlebar('UML 协作图（通信图）示例：用户登录（强调上下文关系）', '与顺序图语义对应，但侧重显示对象链接关系，消息以序号标明顺序')
b += box(70, 165, 170, 56, ':User', 'sharp', BLUE, 15)
b += box(455, 165, 190, 56, '登录界面', 'sharp', TEAL, 15)
b += box(850, 165, 170, 56, '用户数据', 'sharp', PURPLE, 15)
b += line(240, 193, 455, 193, INK, marker='') + line(645, 193, 850, 193, INK, marker='')
b += text(347, 156, '1: 输入用户信息 →', 13, color=BLUE) + text(347, 232, '← 4: 反馈登录结果', 13, color=TEAL)
b += text(747, 156, '2: 请求验证 →', 13, color=BLUE) + text(747, 232, '← 3: 返回验证结果', 13, color=TEAL)
register('uml-collab-login', '用户登录 UML 协作图', 'UML协作图', b, 1100, 276)

# 订单状态图（还原 Slide 49）
b = titlebar('UML 状态图示例：网上购物订单（还原第 7 章 Slide 49）', '仅需为具有明确多状态、受外部事件影响行为的类画状态图')
b += dot(80, 195)
b += box(140, 165, 150, 60, '审核中', color=BLUE, size=15)
b += box(350, 175, 40, 40, '', 'decision', AMBER)
b += box(490, 115, 150, 56, '等待支付', color=AMBER, size=15)
b += box(700, 123, 40, 40, '', 'decision', AMBER)
b += box(490, 255, 150, 56, '审核完成', color=TEAL, size=15)
b += box(825, 255, 150, 56, '审核失败', color=RED, size=15)
b += dot(565, 360, final=True) + dot(900, 360, final=True)
b += line(87, 195, 140, 195, INK) + line(290, 195, 350, 195, INK)
b += path('M370,175 V143 H490', AMBER) + text(428, 132, '[未立即支付]', 12, color=AMBER)
b += path('M370,215 V283 H490', TEAL) + text(425, 272, '[立即支付]', 12, color=TEAL)
b += line(640, 143, 700, 143, INK)
b += path('M720,163 V215 H565 V255', TEAL) + text(645, 206, '[及时支付]', 12, color=TEAL)
b += path('M740,143 H900 V255', RED) + text(820, 132, '[超出支付时限]', 12, color=RED)
b += line(565, 311, 565, 348, INK) + line(900, 311, 900, 348, INK)
register('uml-state-order', '网上购物订单 UML 状态图', 'UML状态图', b, 1100, 396)

# 活动图（分叉/结合 + 泳道示意）
b = titlebar('UML 活动图：并发分叉/结合与泳道示意', '粗黑条为分叉/结合（并发，须全部到达才继续）；泳道标明执行者')
b += rect(45, 92, 330, 260, 'white', '#cbd7e3', 4) + text(210, 116, '泳道：学生', 14, weight='650', color=BLUE)
b += rect(375, 92, 350, 260, 'white', '#cbd7e3', 4) + text(550, 116, '泳道：系统', 14, weight='650', color=TEAL)
b += rect(725, 92, 330, 260, 'white', '#cbd7e3', 4) + text(890, 116, '泳道：管理员', 14, weight='650', color=PURPLE)
b += dot(120, 165) + line(127, 165, 165, 165, INK) + box(165, 143, 145, 44, '提交申请', color=BLUE, size=14)
b += line(310, 165, 415, 165, INK)
b += rect(415, 140, 8, 52, INK, INK, 0)  # 分叉条
b += path('M423,152 H460 V146 H490', TEAL) + box(490, 130, 130, 36, '并发任务 A', color=TEAL, size=13)
b += path('M423,180 H460 V214 H490', TEAL) + box(490, 196, 130, 36, '并发任务 B', color=TEAL, size=13)
b += path('M620,148 H660 V168', TEAL, marker='') + path('M620,214 H660 V192', TEAL, marker='')
b += rect(660, 140, 8, 66, INK, INK, 0)  # 结合条
b += line(668, 173, 795, 173, INK) + box(795, 151, 145, 44, '审核归档', color=PURPLE, size=14)
b += line(940, 173, 980, 173, INK) + dot(992, 173, final=True)
b += text(550, 312, '分叉节点 → 多条并发流执行 → 结合节点（等待全部到达后继续）', 13, color=GRAY, width=48)
register('uml-activity-swim', 'UML 活动图：泳道与分叉/结合', 'UML活动图', b, 1100, 376)

b = titlebar('UML 组件图示例：图书管理系统（物理代码结构）', '依赖具有传递性：Student/Librarian → Common → DataBase')
b += box(120, 108, 220, 74, 'Student\n组件', 'component', BLUE, 15)
b += box(760, 108, 220, 74, 'Librarian\n组件', 'component', PURPLE, 15)
b += box(440, 190, 220, 74, 'Common\n公共组件', 'component', TEAL, 15)
b += box(440, 306, 220, 74, 'DataBase\n数据库组件', 'component', AMBER, 15)
b += line(340, 160, 440, 212, BLUE, True) + line(760, 160, 660, 212, PURPLE, True) + line(550, 264, 550, 306, TEAL, True)
register('uml-component-lib', '图书管理系统 UML 组件图', 'UML组件图', b, 1100, 408)

b = titlebar('UML 部署图示例：图书管理系统（软硬件物理分布）', '立方体结点表示计算机设备，结点内部放置运行其上的可执行组件')
def node3d(x, y, w, h, title, comp, col=BLUE):
    d = 16
    s = path(f'M{x},{y} L{x+d},{y-d} H{x+w+d} L{x+w},{y} Z', col, marker='', fill='#eef4fc', width=1.6)
    s += path(f'M{x+w},{y} L{x+w+d},{y-d} V{y+h-d} L{x+w},{y+h} Z', col, marker='', fill='#dce7f5', width=1.6)
    s += rect(x, y, w, h, 'white', col, 0) + text(x + w / 2, y + 30, title, 15, weight='650', color=col)
    s += box(x + 26, y + 54, w - 52, 54, comp, 'component', col, 13)
    return s
b += node3d(55, 130, 260, 140, '<<客户机>> 读者终端', 'Student 组件', BLUE)
b += node3d(420, 130, 260, 140, '<<应用服务器>>', 'Common / Librarian', TEAL)
b += node3d(785, 130, 260, 140, '<<数据库服务器>>', 'DataBase 组件', AMBER)
b += line(315, 200, 420, 200, INK, marker='') + text(367, 186, 'HTTP/TCP', 13, color=GRAY)
b += line(680, 200, 785, 200, INK, marker='') + text(732, 186, 'JDBC', 13, color=GRAY)
register('uml-deployment-lib', '图书管理系统 UML 部署图', 'UML部署图', b, 1100, 310)

# ---------- 第 10 章 ----------
flow(
    'lang-evolution',
    '编程语言发展与分类（第 10 章）',
    ['机器语言\n0/1 不可移植', '汇编语言\n助记符/需汇编', '高级语言\n面向过程/对象', '超高级语言\n如查询语言'],
    sub='流行代表：Python（胶水/原型） · C（高效底层） · Java（虚拟机跨平台） · C++（高性能原生）',
    color=BLUE,
)

grid(
    'coding-style-8',
    '良好编程风格与编码规范 8 大要素',
    [
        ('1. 版权与版本声明', '文件头信息与修订历史'),
        ('2. 程序版式', '缩进/空行/一行一事/加{}'),
        ('3. 注释', '内容、格式与位置规范'),
        ('4. 命名规则', '项目内统一并贯彻实施'),
        ('5. 数据说明', '说明次序与注释清楚'),
        ('6. 语句构造', '结构清晰简洁易读'),
        ('7. 输入输出', '直接影响用户满意度'),
        ('8. 效率', '运行时间 + 存储器容量'),
    ],
    cols=4, cell_h=96, accent=TEAL,
)

grid(
    'code-reuse-quality',
    '代码重用 3 方式与代码质量 7 评价指标',
    [
        ('软件重用 3 层次', '知识重用 · 方法和标准重用\n软件成分重用（含代码重用）'),
        ('代码重用 3 方式', '源代码剪贴（最原始易错）\n源代码包含（需重编译）\n继承（几乎无配置管理问题）'),
        ('代码质量 7 指标', '可读性 · 可维护性 · 可扩展性\n灵活性 · 简洁性 · 可测试性 · 可重用性'),
    ],
    cols=3, cell_h=130, accent=PURPLE,
)

# ---------- 第 11 章 ----------
# V / W / H 模型
b = titlebar('软件测试常用过程模型：V / W / H 模型对比', 'V 模型编码后才测；W 模型开发与测试并行；H 模型测试完全独立随时就绪执行')
b += rect(35, 92, 330, 210, 'white', '#cbd7e3', 8) + text(200, 120, 'V 模型（对应关系明确）', 15, weight='650', color=BLUE)
for x, y, lbl in [(58, 144, '需求'), (98, 188, '设计'), (148, 236, '编码'), (228, 188, '集成/系'), (268, 144, '验收')]:
    b += box(x, y, 76, 30, lbl, color=BLUE, size=12)
b += line(134, 159, 268, 159, TEAL, True, marker='') + line(174, 203, 228, 203, TEAL, True, marker='')

b += rect(385, 92, 330, 210, 'white', '#cbd7e3', 8) + text(550, 120, 'W 模型（双 V 并行）', 15, weight='650', color=TEAL)
b += path('M415,155 L495,248 L575,155', BLUE, marker='arrow', width=2.2)
b += path('M505,155 L585,248 L685,155', TEAL, marker='arrow', width=2.2)
b += text(455, 278, '开发 V：需求→设计→编码', 12, color=BLUE) + text(618, 278, '测试 V 同步进行', 12, color=TEAL)

b += rect(735, 92, 330, 210, 'white', '#cbd7e3', 8) + text(900, 120, 'H 模型（完全独立）', 15, weight='650', color=PURPLE)
b += box(760, 178, 108, 44, '测试准备', color=PURPLE, size=13) + line(868, 200, 916, 200, PURPLE, width=2.4)
b += box(916, 178, 118, 44, '测试执行', color=TEAL, size=13)
b += text(900, 264, '某个测试点准备就绪即可独立执行', 12, color=GRAY, width=24)
register('vwh-models', 'V / W / H 软件测试模型对比', '测试模型', b, 1100, 326)

grid(
    'test-taxonomy',
    '按质量因素与常见目标划分的软件测试分类',
    [
        ('功能测试', '依据 SRS 验证全部功能需求'),
        ('性能测试', '细分：负载测试、容量测试、压力测试'),
        ('可靠性测试', '持续运行并给出准确输出的能力'),
        ('可用性测试', '可用频率与最短时间故障恢复'),
        ('安全性测试', '访问控制、备份恢复、防入侵'),
        ('其他常见类型', '配置、兼容、安装/卸载、文档、国际化/本地化、α/β'),
    ],
    cols=3, cell_h=102, accent=TEAL,
)

grid(
    'static-dynamic-test',
    '静态测试 vs 动态测试',
    [
        ('静态测试（不运行程序）', '人工阅读文档和代码（检出 >80% 错误）\n• 审查：设计文档 + 源代码（独自或开会）\n• 走查：仅限代码（小组会议模拟执行）'),
        ('动态测试（运行程序）', '输入用例比对实际与预期输出\n• 黑盒测试：不看内部（大功能模块常用）\n• 白盒测试：透明盒子看逻辑（小构件常用）'),
    ],
    cols=2, cell_h=136, accent=BLUE,
)

# ★ 核心：等价类划分（6 位报表日期）
b = titlebar('等价类划分例图（# 核心）：2001~2005 年 6 位数字报表日期', '3 个有效等价类 ①②③ 合并 1 条用例（200105）；7 个无效等价类 ④~⑩ 各单独 1 条（共 8 条）')
b += rect(40, 96, 320, 210, '#eef4fc', BLUE, 8) + text(200, 126, '类型及长度（6 位数字）', 15, weight='650', color=BLUE)
b += rect(60, 146, 280, 36, '#edf7f2', TEAL, 5) + text(200, 170, '✓ ① 6 位数字字符', 14, color=TEAL, weight='600')
for i, s in enumerate(['✗ ④ 非数字字符 (001MAY)', '✗ ⑤ 少于 6 位 (20015)', '✗ ⑥ 多于 6 位 (2001001)']):
    b += rect(60, 192 + i * 34, 280, 28, '#fff2ee', RED, 5) + text(200, 211 + i * 34, s, 13, color=RED)

b += rect(390, 96, 320, 210, '#eef4fc', BLUE, 8) + text(550, 126, '年份范围（2001~2005）', 15, weight='650', color=BLUE)
b += rect(410, 146, 280, 36, '#edf7f2', TEAL, 5) + text(550, 170, '✓ ② 2001 ≤ 年 ≤ 2005', 14, color=TEAL, weight='600')
for i, s in enumerate(['✗ ⑦ 小于 2001 (200001)', '✗ ⑧ 大于 2005 (200802)']):
    b += rect(410, 198 + i * 42, 280, 32, '#fff2ee', RED, 5) + text(550, 219 + i * 42, s, 13, color=RED)

b += rect(740, 96, 320, 210, '#eef4fc', BLUE, 8) + text(900, 126, '月份范围（1~12）', 15, weight='650', color=BLUE)
b += rect(760, 146, 280, 36, '#edf7f2', TEAL, 5) + text(900, 170, '✓ ③ 1 ≤ 月 ≤ 12', 14, color=TEAL, weight='600')
for i, s in enumerate(['✗ ⑨ 小于 1 (200100)', '✗ ⑩ 大于 12 (200113)']):
    b += rect(760, 198 + i * 42, 280, 32, '#fff2ee', RED, 5) + text(900, 219 + i * 42, s, 13, color=RED)
b += rect(40, 324, 1020, 44, '#fff8ea', AMBER, 6) + text(550, 352, '考场红线：无效类用例每次只违反 1 个条件，避免首个错误掩盖其余错误！至少需要 1 + 7 = 8 条不重复用例。', 14, color=INK, weight='600', width=62)
register('eq-date-partition', '6 位报表日期等价类划分图', '等价类划分', b, 1100, 392)

# 边界值数轴
b = titlebar('边界值分析数轴示例：记录个数 1~300', '不仅测边界内 [1, 300]，还要测刚刚超界的 0 与 301；输出条件同样适用')
b += line(60, 185, 1040, 185, INK, marker='arrow', width=2.2)
b += rect(290, 172, 520, 26, '#edf7f2', TEAL, 4)
pts_bv = [(120, '0', '无效(下越界)', RED), (290, '1', '有效(最小边界)', TEAL), (550, '150', '内部代表', GRAY), (810, '300', '有效(最大边界)', TEAL), (980, '301', '无效(上越界)', RED)]
for x, v, lbl, col in pts_bv:
    b += f'<circle cx="{x}" cy="185" r="8" fill="{col}"/>' + text(x, 152, v, 16, weight='650', color=col) + text(x, 224, lbl, 13, color=col, width=12)
register('boundary-values', '边界值分析法数轴示意', '数轴图', b, 1100, 268)

grid(
    'cause-effect-symbols',
    '因果图：4 种关系符号与 5 种约束符号（Slides 46–47）',
    [
        ('4 种逻辑关系', '恒等（C→E） · 非（¬C）\n或（∨） · 与（∧）'),
        ('E 互斥 / I 包含 / O 唯一', 'E：最多 1 个成立\nI：至少 1 个成立\nO：有且仅 1 个成立'),
        ('R 要求 / M 强制', 'R：a 出现则 b 必须出现\nM：a=1 时 b 必须为 0'),
    ],
    cols=3, cell_h=126, accent=PURPLE,
)

b = titlebar('场景法：基本流与备选流示意（还原 Slide 53）', '遍历所有基本流和备选流形成不同场景，再针对每个场景生成用例')
b += box(40, 145, 120, 48, '开始用例', 'terminal', BLUE, 14)
b += box(920, 145, 120, 48, '结束用例', 'terminal', BLUE, 14)
b += line(160, 169, 920, 169, INK, width=2.8) + text(540, 156, '基本流（黑直线：无差错最简路径）', 14, weight='650')
b += path('M270,169 Q340,98 440,169', TEAL, width=2) + text(355, 118, '备选流 1（返回基本流）', 13, color=TEAL, width=18)
b += path('M510,169 Q610,260 760,260', RED, width=2) + box(760, 240, 130, 40, '异常结束', 'terminal', RED, 13) + text(625, 246, '备选流 2（终止）', 13, color=RED)
register('scenario-flows', '场景法基本流与备选流', '场景流程', b, 1100, 312)

grid(
    'whitebox-overview',
    '白盒测试基础 3 项技术（Slides 58–63）',
    [
        ('代码检查法', '桌面检查、审查、走查\n编译前发现 30%~70% 缺陷'),
        ('静态结构分析法', '调用图、控制流/数据流/\n信息流/接口/表达式分析'),
        ('程序插桩技术', '插入监测/打印语句\n观测覆盖情况与变量变化'),
    ],
    cols=3, cell_h=126, accent=BLUE,
)

# ★ 核心：逻辑覆盖双判定例图（完整还原 Slide 67）
b = titlebar('逻辑覆盖法核心例图（# 核心 · 还原第 11 章 Slide 67）', '注意语句 c 会修改 X 的值，手算第二个判定 b 时务必使用更新后的 X！')
b += box(220, 88, 160, 42, '入口 s', 'terminal', BLUE, 15) + line(300, 130, 300, 158)
b += box(190, 158, 220, 84, 'a: A>1 AND B=0?', 'decision', AMBER, 14)
b += line(410, 200, 515, 200, TEAL, width=2.2) + text(460, 188, 'T', 14, weight='650', color=TEAL)
b += box(515, 174, 170, 52, 'c: X = X / A', 'sharp', TEAL, 15)
b += path('M600,226 V264 H300', TEAL, width=2)
b += line(300, 242, 300, 294, RED, width=2.2) + text(280, 272, 'F', 14, weight='650', color=RED)
b += box(190, 294, 220, 84, 'b: A=2 OR X>1?', 'decision', AMBER, 14)
b += line(410, 336, 515, 336, TEAL, width=2.2) + text(460, 324, 'T', 14, weight='650', color=TEAL)
b += box(515, 310, 170, 52, 'e: X = X + 1', 'sharp', TEAL, 15)
b += path('M600,362 V400 H300', TEAL, width=2)
b += line(300, 378, 300, 430, RED, width=2.2) + text(280, 408, 'F', 14, weight='650', color=RED)
b += box(220, 430, 160, 42, '返回 d', 'terminal', BLUE, 15)
# 右侧要点卡片
b += rect(740, 118, 325, 320, 'white', '#cbd7e3', 8)
b += text(902, 150, '4 条可能路径速查', 16, weight='650', color=BLUE)
for i, (pth, res, ex) in enumerate([
    ('sacbed (TT)', '两判定皆真', '(2, 0, 4)'),
    ('sacbd  (TF)', 'a真 b假', '(3, 0, 3)'),
    ('sabed  (FT)', 'a假 b真', '(2, 1, 1)'),
    ('sabd   (FF)', '两判定皆假', '(1, 1, 1)'),
]):
    b += text(762, 196 + i * 38, f'• {pth}：{res}  例{ex}', 13, 'start', width=28)
b += rect(760, 352, 285, 66, '#fff2ee', RED, 6)
b += text(902, 379, '反例：条件覆盖 ≠ 判定覆盖\n(2,0,1) 与 (1,1,2) 使 b 恒真', 13, color=RED, weight='600', width=22)
register('logic-cov-flow', 'Slide 67 逻辑覆盖双判定例图', '逻辑覆盖流程图', b, 1100, 498)

b = titlebar('6 种逻辑覆盖强弱与包含关系辨析', '实线箭头 = 严格蕴含；条件覆盖与判定覆盖互不包含，需特别警惕')
b += box(40, 150, 150, 56, '语句覆盖\n（最弱/点覆盖）', color=GRAY, size=13)
b += box(245, 98, 175, 56, '判定/分支覆盖\n（边覆盖）', color=BLUE, size=13)
b += box(245, 206, 175, 56, '条件覆盖\n（各条件 T/F）', color=AMBER, size=13)
b += box(480, 150, 165, 56, '判定/条件覆盖\n（两者同时满足）', color=TEAL, size=13)
b += box(700, 150, 165, 56, '条件组合覆盖\n（前述最强）', color=PURPLE, size=13)
b += box(920, 150, 145, 56, '路径覆盖\n（所有可能路径）', color=RED, size=13)
b += line(245, 126, 190, 166, BLUE) + line(480, 166, 420, 126, TEAL) + line(480, 190, 420, 234, TEAL)
b += line(700, 178, 645, 178, PURPLE)
b += line(332, 154, 332, 206, RED, True, marker='') + text(395, 184, '互不蕴含', 12, color=RED)
b += line(865, 178, 920, 178, RED, True, marker='') + text(892, 142, '不蕴含', 12, color=RED)
register('coverage-levels', '逻辑覆盖 6 级关系图', '覆盖关系图', b, 1100, 290)

import math
def edge_c(x1, y1, r1, x2, y2, r2, col=BLUE, w=2):
    d = math.hypot(x2 - x1, y2 - y1) or 1
    ux, uy = (x2 - x1) / d, (y2 - y1) / d
    return line(round(x1 + ux * r1, 1), round(y1 + uy * r1, 1), round(x2 - ux * r2, 1), round(y2 - uy * r2, 1), col, width=w)

# ★ 核心：Slide 85 流程图 → 流图（标出 R1-R4，还原原图）
b = titlebar('各图映射 ①（Slide 85）：程序流程图 → 控制流图', '顺序结构合并（2+3、4+5）；N=9，E=11，P=3，区域 R1~R4=4  ⇒  V(G)=4')
pos = {
    '1': (580, 112), '2,3': (580, 196), '6': (460, 272), '4,5': (725, 272),
    '7': (380, 352), '8': (535, 352), '9': (460, 424), '10': (635, 456), '11': (580, 524),
}
rad = {k: (25 if ',' in k else 22) for k in pos}
edges = [
    ('1', '2,3'), ('2,3', '6'), ('2,3', '4,5'), ('6', '7'), ('6', '8'),
    ('7', '9'), ('8', '9'), ('9', '10'), ('4,5', '10'),
]
for u, v in edges:
    b += edge_c(pos[u][0], pos[u][1], rad[u], pos[v][0], pos[v][1], rad[v], BLUE, 2)
# 10 -> 1 回边（绕右侧，不穿过任何结点）
b += path('M657,452 C875,380 865,165 602,114', TEAL, width=2.2)
# 1 -> 11 退出边（绕左侧，远离结点 7 与 9）
b += path('M558,112 C275,180 265,455 558,524', RED, width=2.2)
for k, (x, y) in pos.items():
    b += circle(x, y, rad[k], k, 'white', INK, 14, INK, 2)
# 区域标注
b += text(645, 366, 'R1', 15, weight='650', color=AMBER)
b += text(575, 290, 'R2', 15, weight='650', color=AMBER)
b += text(458, 352, 'R3', 15, weight='650', color=AMBER)
b += text(905, 290, 'R4（图外区域）', 14, weight='650', color=RED, width=14)
# 左侧校验公式卡片
b += rect(40, 128, 225, 210, 'white', '#cbd7e3', 8)
b += text(152, 158, 'McCabe 三公式核验', 15, weight='650', color=BLUE)
b += text(56, 198, '• 结点数 N = 9', 14, 'start')
b += text(56, 230, '• 边数 E = 11', 14, 'start')
b += text(56, 262, '• 判定结点 P = 3\n  （1, 2/3, 6）', 14, 'start', width=18)
b += text(56, 316, 'V(G)=11−9+2 = 3+1 = 4', 13, 'start', color=TEAL, weight='650', width=22)
register('cfg-from-flowchart', 'Slide 85 流程图映射控制流图（V(G)=4）', '控制流图', b, 1100, 566)

# ★ 核心：Slide 86 PDL → 流图（procedure:sort）
b = titlebar('各图映射 ②（Slide 86）：PDL（procedure:sort）→ 控制流图', 'N=9（1,2,3,4,5,6,7a,7b,8），E=11，P=3（1,2,4）  ⇒  V(G)=11−9+2=4')
b += rect(40, 102, 345, 360, '#f0f4f8', '#cbd7e3', 8)
pdl_lines = [
    '1:  do while records remain',
    '2:    read record;',
    '      if record field 1 = 0',
    '3:      then process; store; inc;',
    '4:    elseif record field 2 = 0',
    '5:      then reset counter;',
    '6:      else process; store file;',
    '7a:   endif',
    '      endif',
    '7b: enddo',
    '8:  end',
]
for i, ln in enumerate(pdl_lines):
    b += text(56, 140 + i * 28, ln, 13, 'start', INK, width=40)
pos2 = {
    '1': (715, 112), '2': (715, 184), '3': (875, 256), '4': (610, 256),
    '6': (535, 326), '5': (685, 326), '7a': (610, 396), '7b': (770, 444), '8': (715, 514),
}
for u, v in [('1', '2'), ('2', '3'), ('2', '4'), ('4', '6'), ('4', '5'), ('6', '7a'), ('5', '7a'), ('7a', '7b'), ('3', '7b')]:
    b += edge_c(pos2[u][0], pos2[u][1], 22, pos2[v][0], pos2[v][1], 22, BLUE, 2)
b += path('M792,442 C1000,360 990,165 737,114', TEAL, width=2.2)
b += path('M693,112 C425,180 415,450 693,514', RED, width=2.2)
for k, (x, y) in pos2.items():
    b += circle(x, y, 22, k, 'white', INK, 14, INK, 2)
register('cfg-from-pdl', 'Slide 86 PDL 映射控制流图（V(G)=4）', '控制流图', b, 1100, 556)

# ★ 核心：Slide 88 & 89 复合条件拆分双图（IF a OR b 与 IF a AND b 并排对照）
b = titlebar('各图映射 ③（Slides 88–89）：PDL 复合条件 OR / AND 拆分流图对照', '复合条件含 OR / AND / NAND / NOR 时，必须拆为多个简单条件判定结点（均 N=5, E=6, P=2, V(G)=3）')
# 左半：IF a OR b
b += rect(35, 92, 500, 316, 'white', '#cbd7e3', 8)
b += text(285, 120, 'Slide 88：IF a OR b then x else y', 15, weight='650', color=BLUE, width=34)
cp_or = {'a': (285, 162), 'b': (165, 240), 'x': (405, 240), 'y': (285, 318), 'm': (405, 376)}
b += edge_c(285, 162, 22, 165, 240, 22, RED, 2) + text(202, 190, 'a 假', 13, color=RED)
b += edge_c(285, 162, 22, 405, 240, 22, TEAL, 2) + text(364, 190, 'a 真', 13, color=TEAL)
b += edge_c(165, 240, 22, 405, 240, 22, TEAL, 2) + text(285, 228, 'b 真', 13, color=TEAL)
b += edge_c(165, 240, 22, 285, 318, 22, RED, 2) + text(202, 290, 'b 假', 13, color=RED)
b += edge_c(285, 318, 22, 405, 376, 22, BLUE, 2)
b += edge_c(405, 240, 22, 405, 376, 22, BLUE, 2)
for k, (x, y) in cp_or.items():
    col = AMBER if k in ('a', 'b') else (TEAL if k in ('x', 'y') else INK)
    b += circle(x, y, 22, '' if k == 'm' else k, 'white', col, 15, INK, 2.1)
b += text(100, 368, 'a 真直达 x\na 假再判 b', 13, color=GRAY, width=12)

# 右半：IF a AND b
b += rect(565, 92, 500, 316, 'white', '#cbd7e3', 8)
b += text(815, 120, 'Slide 89：IF a AND b then x else y', 15, weight='650', color=TEAL, width=34)
cp_and = {'a': (815, 162), 'b': (695, 240), 'y': (935, 240), 'x': (695, 326), 'm': (815, 376)}
b += edge_c(815, 162, 22, 695, 240, 22, TEAL, 2) + text(732, 190, 'a 真', 13, color=TEAL)
b += edge_c(815, 162, 22, 935, 240, 22, RED, 2) + text(894, 190, 'a 假', 13, color=RED)
b += edge_c(695, 240, 22, 935, 240, 22, RED, 2) + text(815, 228, 'b 假', 13, color=RED)
b += edge_c(695, 240, 22, 695, 326, 22, TEAL, 2) + text(666, 286, 'b 真', 13, color=TEAL)
b += edge_c(695, 326, 22, 815, 376, 22, BLUE, 2)
b += edge_c(935, 240, 22, 815, 376, 22, BLUE, 2)
for k, (x, y) in cp_and.items():
    col = AMBER if k in ('a', 'b') else (TEAL if k in ('x', 'y') else INK)
    b += circle(x, y, 22, '' if k == 'm' else k, 'white', col, 15, INK, 2.1)
b += text(996, 368, 'a 假直达 y\na 真再判 b', 13, color=GRAY, width=12)
register('cfg-compound-split', 'Slides 88–89 复合条件 OR / AND 拆分流图', '控制流图', b, 1100, 430)

flow(
    'test-4stages',
    '软件测试的 4 个一般步骤（回归测试贯穿全程）',
    ['1. 单元测试\n白盒/驱动+桩', '2. 集成测试\n接口/增量策略', '3. 系统测试\n功能+10类指标', '4. 验收测试\nα 测试 / β 测试'],
    loop_label='回归测试不是独立阶段，而是修改后在以上各阶段重复执行的测试技术',
    color=TEAL,
)

grid(
    'integration-strategies',
    '集成测试的 4 种策略（Slides 108–114）',
    [
        ('非增量式集成', '所有模块“一步到位”连接\n结果往往混乱，难以定位错误'),
        ('自顶向下增量集成', '从主控按深度/广度优先集成\n下级未完成 → 需要桩模块'),
        ('自底向上增量集成', '从最底层模块开始向上集成\n上级未完成 → 需要驱动模块，无需桩'),
        ('三明治集成', '结合自顶向下与自底向上\n持续集成，先期模块复用为驱动'),
    ],
    cols=2, cell_h=112, accent=BLUE,
)

grid(
    'debug-3ways',
    '软件调试的 3 种途径（调试 ≠ 测试）',
    [
        ('1. 强行排错法（蛮干法）', '设断点、程序暂停、\n观察状态、继续运行（最传统）'),
        ('2. 回溯法', '适合小规模程序；从最先\n发现症状的位置逆向追踪'),
        ('3. 原因排除法', '通过演绎、归纳与二分法\n假设并验证排除错误原因'),
    ],
    cols=3, cell_h=126, accent=RED,
)

grid(
    'maintenance-types',
    '软件维护的 4 种类型与工作量分布（Slides 151–155）',
    [
        ('纠错性维护', '识别并纠正潜藏错误\n投入前期大，随时间递减'),
        ('适应性维护', '适应软硬件环境变更\n（配置/格式/存储/接口）'),
        ('完善性维护（占比最大）', '响应用户新需求增改功能\n类似对原软件的“再开发”'),
        ('预防性维护（工作量最小）', '提高可维护性与可靠性\n“今日方法用于昨日系统”'),
    ],
    cols=2, cell_h=118, accent=TEAL,
)

tree(
    'maintainability-3',
    '影响软件可维护性的 3 大因素',
    '软件可维护性',
    ['可理解性\n一致风格/完整文档/清晰命名', '可测试性\n逻辑复杂度低/易于定位缺陷', '可修改性\n结构良好/编码规范易于改动'],
    sub='提升措施：明确质量目标 · 完整文档 · 阶段评审 · 先进工具技术',
)

flow(
    'reengineering-loop',
    '软件再工程：逆向工程、重构与正向工程',
    ['旧有软件系统', '逆向工程\n（设计恢复/抽取）', '重构\n（代码/数据优化）', '正向工程\n（改造重建加新功能）', '更易维护的新系统'],
    sub='逆向工程核心是抽取：处理抽取、界面抽取、数据抽取',
    color=PURPLE,
)
