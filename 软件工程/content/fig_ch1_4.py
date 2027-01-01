"""第 1—4 章原生 SVG 图表。"""
import math
from figures import (
    FIGURES, BLUE, TEAL, RED, AMBER, PURPLE, INK, GRAY,
    wrap, text, line, path, rect, box, circle, dot, titlebar, register, flow, tree, grid,
)

# ---------- 第 1 章 ----------
b = titlebar('硬件与软件失效曲线对比（课件 Slide 28）', '硬件呈浴盆曲线（磨损）；软件无机械磨损，但修改变更可能引入缺陷导致退化')
# 左：硬件
b += rect(35, 92, 490, 270, 'white', '#cbd7e3')
b += text(280, 122, '硬件失效曲线（浴盆曲线）', 16, color=BLUE, weight='650')
b += line(85, 315, 485, 315, INK, marker='arrow') + line(85, 315, 85, 145, INK, marker='arrow')
b += text(480, 340, '时间', 14, 'end', GRAY) + text(75, 155, '失效率', 13, 'end', GRAY, width=6)
b += path('M92,180 Q135,285 200,285 L345,285 Q425,285 460,175', BLUE, marker='', width=3)
b += text(140, 232, '早期故障', 13, color=GRAY) + text(272, 268, '偶然故障期', 13, color=GRAY) + text(412, 215, '磨损期', 13, color=RED)
# 右：软件
b += rect(575, 92, 490, 270, 'white', '#cbd7e3')
b += text(820, 122, '软件失效曲线（退化曲线）', 16, color=TEAL, weight='650')
b += line(625, 315, 1025, 315, INK, marker='arrow') + line(625, 315, 625, 145, INK, marker='arrow')
b += text(1020, 340, '时间', 14, 'end', GRAY) + text(615, 155, '失效率', 13, 'end', GRAY, width=6)
b += path('M632,175 Q665,280 725,280 L1005,280', GRAY, True, marker='', width=2)
b += path('M632,175 Q665,280 725,280 L765,280 L772,225 L808,266 L855,266 L863,206 L902,250 L945,250 L955,190 L998,236', TEAL, marker='', width=3)
b += text(825, 299, '理想化曲线（虚线）', 13, color=GRAY)
b += text(865, 182, '每次变更引发尖峰并退化', 13, color=RED, width=18)
register('software-bathtub', '硬件与软件失效曲线对比', '对比曲线图', b, 1100, 392, '软件无机械磨损，但每次修改/维护均可能引入副作用导致失效率升高。')

grid(
    'software-taxonomy',
    '软件分类的 4 个维度（第 1 章 SmartArt）',
    [
        ('基于功能的不同', '系统软件\n支撑软件\n应用软件'),
        ('根据服务对象的不同', '通用软件\n定制软件'),
        ('按照产品规模的不同', '小型软件\n中型软件\n大型软件'),
        ('根据工作方式的不同', '实时软件\n分时软件\n交互式软件\n批处理软件'),
    ],
    cols=4, cell_h=148, caption='软件 = 程序 + 数据 + 文档；按 4 个维度可进行正交分类。',
)

grid(
    'crisis-insights',
    '软件危机的启示与“人月神话”',
    [
        ('软件本质特征', '复杂的人造系统：\n复杂性、不可见性、易变性'),
        ('艺术与工程之间', '小型个人技巧难以放大到\n大型复杂系统的开发中'),
        ('需求持续演变', '项目总是新的且在变化，\n适当调整设计实现不可避免'),
        ('人月神话现象', '生产力与人数并不成正比，\n盲目加人反而增加沟通代价'),
    ],
    cols=2, cell_h=118, accent=RED,
)

b = titlebar('软件工程层次化技术与三要素', '根基是对质量的关注；工程学/计算机/管理/经济/心理/数学构成交叉学科')
layers = [
    (110, 310, 560, 54, '质量保证层（根基：关注质量）', '#edf7f2', TEAL),
    (150, 250, 480, 54, '过程层（管理与控制框架）', '#eef4fc', BLUE),
    (190, 190, 400, 54, '方法层（技术上“做什么”）', '#fff8ea', AMBER),
    (230, 130, 320, 54, '工具层（自动/半自动支持）', '#f3effa', PURPLE),
]
for x, y, w, h, lbl, fill, col in layers:
    b += rect(x, y, w, h, fill, col, 8) + text(x + w / 2, y + 33, lbl, 16, weight='600', color=INK, width=28)
b += rect(720, 130, 340, 234, 'white', '#cbd7e3', 8)
b += text(890, 164, '软件工程三要素与交叉学科', 16, weight='650', color=BLUE)
for i, s in enumerate(['• 三要素：过程、方法、工具', '• 交叉学科（6 门）：', '   工程学 / 计算机科学 / 管理学', '   经济学 / 心理学 / 数学', '• 研究内容：开发技术 + 过程管理']):
    b += text(742, 200 + i * 31, s, 14, 'start', width=26)
register('se-layers', '软件工程层次化技术与三要素', '层次图', b, 1100, 398)

grid(
    'swebok-18',
    'IEEE 2022 SWEBOK 18 个知识领域',
    [
        ('01–06 核心工程', '1.软件需求　2.体系结构\n3.软件设计　4.软件构建\n5.软件测试　6.运维'),
        ('07–12 维护与过程', '7.软件维护　8.配置管理\n9.工程管理　10.工程过程\n11.模型和方法　12.质量'),
        ('13–18 保障与基础', '13.软件安全　14.职业实践\n15.工程经济学　16.计算基础\n17.数学基础　18.工程基础'),
    ],
    cols=3, cell_h=128,
)

tree(
    'case-tools',
    'CASE 工具按支持范围划分的 3 个层次',
    'CASE 计算机辅助软件工程工具',
    [
        '窄支持：工具\n支持特定任务\n（如画图/单测工具）',
        '较宽支持：工作台\n多个工具集合\n支持特定过程阶段',
        '一般支持：环境\n含多个工作台\n覆盖全部或大部分阶段',
    ],
    color=TEAL,
)

grid(
    'se-ethics-grid',
    '软件工程人员职业道德全景',
    [
        ('4 项基本问题', '保密、能力\n知识产权、计算机滥用'),
        ('ACM/IEEE 8 项原则', '公众、客户和雇主、产品、判断力\n管理、职业、同事、自我'),
        ('开发与择业 5 注意', '保护客户数据、知识产权\n版权拥有权、许可协议、道德问题'),
    ],
    cols=3, cell_h=126, accent=PURPLE,
)

# ---------- 第 2 章 ----------
flow(
    'lifecycle-6stages',
    '传统软件生命周期的 6 个阶段（第 2 章）',
    ['1. 可行性研究\n可行性分析报告', '2. 需求分析\nSRS 规格说明书', '3. 软件设计\n概要 + 详细设计', '4. 编码\n规范程序代码', '5. 软件测试\n单/集/系/验', '6. 软件维护\n排错与演化'],
    sub='从时间角度将复杂开发与维护过程分解为 6 个相对独立的阶段',
    loop_label='交付后生命周期继续：隐藏错误修正、需求增长与环境变更',
)

b = titlebar('瀑布模型（带反馈环）', '文档驱动、线性推进；后期发现前期错误须沿反馈线返回修正')
stages = ['可行性研究', '需求分析', '概要设计', '详细设计', '编码', '测试', '维护']
for i, s in enumerate(stages):
    x = 55 + i * 140
    y = 95 + i * 44
    b += box(x, y, 128, 42, s, color=BLUE, size=14)
    if i < len(stages) - 1:
        b += path(f'M{x+128},{y+21} H{x+135} V{y+65} H{x+140}', BLUE)
        b += path(f'M{x+140},{y+65} H{x+120} V{y+42}', TEAL, True)
b += path('M959,401 V438 H119 V137', RED, True) + text(520, 429, '反馈环：后期发现前期错误须返回前阶段修正', 14, color=RED, width=38)
register('waterfall', '瀑布模型与反馈环', '过程模型', b, 1100, 464)

flow(
    'prototype-model',
    '快速原型模型基本流程',
    ['收集基本需求', '快速建造原型', '用户试用评价', '按意见修改原型', '开发正式产品'],
    loop_label='反复改进直到原型满足用户要求',
    color=TEAL,
)

b = titlebar('增量模型：分批交付增量组件', '宏观上是增量交付，微观上每个组件都执行瀑布流程')
for i, (t, sub) in enumerate([('增量 1（核心）', '分析→设计→编码→测试'), ('增量 2（扩展）', '分析→设计→编码→测试'), ('增量 3（完善）', '分析→设计→编码→测试')]):
    x = 55 + i * 345
    b += rect(x, 108, 300, 146, '#eef4fc', BLUE, 10)
    b += text(x + 150, 145, t, 17, weight='650', color=BLUE)
    b += text(x + 150, 184, sub, 14, width=22)
    b += text(x + 150, 224, f'第 {i+1} 批交付用户', 14, color=TEAL, weight='600')
    if i < 2:
        b += line(x + 300, 181, x + 345, 181, BLUE)
register('incremental', '增量模型示意', '过程模型', b, 1100, 290)

b = titlebar('螺旋模型：四象限风险驱动迭代', '瀑布模型 + 快速原型模型 + 风险分析；适用于大型高风险项目')
cx, cy = 550, 285
b += line(90, cy, 1010, cy, GRAY, marker='', width=1.5) + line(cx, 88, cx, 480, GRAY, marker='', width=1.5)
pts = []
for i in range(421):
    ang = -math.pi / 2 + i / 420 * math.pi * 5.6
    r = 18 + i / 420 * 145
    pts.append((cx + r * 2.05 * math.cos(ang), cy + r * math.sin(ang)))
b += path('M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts), TEAL, marker='arrow', width=2.8)
for x, y, t in [(290, 112, '1. 制定计划\n（目标、方案与约束）'), (810, 112, '2. 风险分析\n（评估与化解风险）'), (810, 448, '3. 实施开发\n（原型/编码/验证）'), (290, 448, '4. 客户评估\n（评审并规划下轮）')]:
    b += text(x, y, t, 15, width=20, weight='600', color=INK)
register('spiral', '螺旋模型', '过程模型', b, 1100, 510)

b = titlebar('喷泉模型：迭代与无间隙性', '面向对象方法分析与设计采用统一符号体系，阶段交叉重叠、不断迭代')
b += path('M550,360 C550,240 240,260 220,160 C210,110 370,100 410,190', TEAL, True, width=2.2)
b += path('M550,360 C550,240 860,260 880,160 C890,110 730,100 690,190', TEAL, True, width=2.2)
for x, y, w, h, lbl in [(460, 290, 180, 56, '需求分析'), (430, 215, 240, 56, '面向对象设计'), (455, 140, 190, 56, '实现与测试')]:
    b += box(x, y, w, h, lbl, kind='ellipse', color=BLUE, size=16)
b += text(215, 265, '迭代与\n无间隙性', 14, color=TEAL, width=10) + text(885, 265, '阶段并行\n交叉推进', 14, color=TEAL, width=10)
register('fountain-model', '喷泉模型', '过程模型', b, 1100, 390)

b = titlebar('统一过程（RUP）：二维组织结构', '纵轴=核心/支持工作流，横轴=4 阶段（先启/细化/构建/产品化）；用例驱动、架构优先')
phases = ['先启', '细化', '构建', '产品化']
for i, ph in enumerate(phases):
    x = 240 + i * 200
    b += rect(x, 96, 192, 42, '#edf3f8', BLUE, 4) + text(x + 96, 123, ph, 16, weight='650', color=BLUE)
    b += line(x + 196, 138, x + 196, 360, GRAY, True, marker='', width=1.2)
    b += text(x + 96, 382, f'里程碑 {i+1}', 13, color=TEAL)
workflows = ['需求', '分析与设计', '实现', '测试']
cols_w = [BLUE, TEAL, AMBER, PURPLE]
heights = [
    [32, 22, 10, 6],
    [24, 34, 24, 16],
    [10, 18, 36, 30],
    [6, 10, 20, 34],
]
for wi, (wf, col) in enumerate(zip(workflows, cols_w)):
    y = 158 + wi * 50
    b += text(220, y + 24, wf, 15, 'end', INK, weight='600', width=10)
    for pi in range(4):
        x = 245 + pi * 200
        hh = heights[wi][pi]
        b += rect(x + 10, y + 36 - hh, 162, hh, col, col, 4)
register('rup', '统一软件开发过程（RUP）', '过程模型', b, 1100, 408)

flow(
    'component-model',
    '基于组件的开发模型（体现软件复用）',
    ['确定需求', '筛选分析\n现有组件', '必要时修改\n需求或组件', '基于框架\n复用组件', '单独开发\n缺失部分', '组件集成与\n系统测试'],
    color=PURPLE,
)

grid(
    'model-relations',
    '4 组过程模型之间的包含与演进关系',
    [
        ('瀑布 ↔ RUP', '宏观：瀑布静态、RUP 动态（每次迭代执行一次瀑布）\n微观：两者各阶段内部都包含小迭代'),
        ('瀑布 ↔ 增量', '宏观：按模块分批增量交付\n微观：每个模块按瀑布顺序开发（本质迭代）'),
        ('瀑布 ↔ 快速原型', '快速原型建立后的每次迭代都可能采用瀑布\n原型同时含迭代与瀑布思想'),
        ('瀑布 ↔ 螺旋', '螺旋 = 瀑布 + 快速原型 + 风险分析\n每顺时针转一圈相当于走完一次瀑布'),
    ],
    cols=2, cell_h=126, accent=BLUE,
)

# ---------- 第 3 章 ----------
flow(
    'agile-feedback',
    '敏捷软件开发：4 价值观驱动短周期反馈',
    ['个体与交互\n高于过程工具', '可运行软件\n高于详尽文档', '与客户协作\n高于合同谈判', '对变更响应\n高于遵循计划'],
    sub='2001 年《敏捷软件开发宣言》：以可工作软件为首要进度度量标准',
    loop_label='持续交付有价值软件 + 团队定期反省并调整行为（12 条原则）',
    color=TEAL,
)

grid(
    'xp-practices',
    '极限编程（XP）：4 价值观与 12 核心实践',
    [
        ('4 个价值观', '交流 · 简单\n反馈 · 勇气'),
        ('适用条件', '需求模糊易变 · 团队 < 10 人\n开发地点集中（常用 CRC 卡）'),
        ('计划与设计实践', '完整的团队 · 计划策略 · 系统隐喻\n简单设计 · 设计改进（重构）'),
        ('编程与交付实践', '测试驱动 · 结对编程 · 持续集成\n集体所有权 · 编码标准 · 小型发布 · 工作安排'),
    ],
    cols=2, cell_h=118, accent=TEAL,
)

flow(
    'scrum-cycle',
    'Scrum 会议步骤与迭代周期（第 3 章 3.3）',
    ['整理产品\n需求清单', '确定\n迭代规划', '梳理产品\n需求清单', '每日站会\n(3问题)', '迭代演示', '迭代回顾'],
    sub='3 角色：产品经理 / Scrum Master / 5~7 人团队；3 工件：任务板 / 用户故事 / 燃尽图',
    loop_label='固定 Sprint 时长（1~4 周）：交付潜在可交付产品增量',
)

grid(
    'user-story-3c',
    '用户故事：3 要素、3C 原则与 INVEST 原则',
    [
        ('3 要素', '角色：谁使用功能\n活动：需要什么功能\n商业价值：为什么需要'),
        ('3C 原则', '卡片（Card）：简短描述\n交谈（Conversation）：沟通细节\n确认（Confirmation）：验收测试'),
        ('INVEST 原则', 'I 独立性 · N 可协商性\nV 有价值 · E 可估算性\nS 短小 · T 可测试性'),
    ],
    cols=3, cell_h=136,
)

b = titlebar('看板（Kanban）可视化工作流与 5 条核心原则', '轻量可视化：限制工作进度（WIP），无需规定固定迭代或角色')
cols_k = [('待办事项', ['需求 A', '需求 B', '需求 C'], '#eef4fc', BLUE),
          ('开发进行中（WIP≤2）', ['需求 D', '需求 E'], '#fff8ea', AMBER),
          ('测试与验收（WIP≤2）', ['需求 F'], '#eef8f5', TEAL),
          ('已完成', ['需求 G', '需求 H'], '#edf7f2', '#3d7a47')]
for i, (hdr, items, fill, col) in enumerate(cols_k):
    x = 38 + i * 260
    b += rect(x, 96, 244, 210, fill, col, 8)
    b += text(x + 122, 126, hdr, 15, weight='650', color=col, width=14)
    for j, it in enumerate(items):
        b += rect(x + 18, 146 + j * 48, 208, 36, 'white', col, 6) + text(x + 122, 170 + j * 48, it, 14)
b += text(550, 336, '5 原则：可视化工作流程 · 限制工作进度 · 管理和改进流程 · 制定明确执行策略 · 持续改进', 14, color=INK, width=70)
register('kanban', '看板可视化工作流', '看板示意', b, 1100, 362)

b = titlebar('CI/CD 与 DevOps 生命周期（6 主工作流 + 3 连续工作流）', 'CI/CD 是实现敏捷和 DevOps 理念的自动化方法')
wf = ['策划', '开发', '集成/构建', '部署', '运维', '学习']
for i, s in enumerate(wf):
    x = 40 + i * 172
    b += box(x, 108, 146, 68, s, color=BLUE if i < 3 else TEAL, size=16)
    if i < 5:
        b += line(x + 146, 142, x + 172, 142, TEAL)
b += path('M973,176 V206 H113 V176', TEAL, True)
b += rect(40, 224, 1020, 48, '#fff8ea', AMBER, 8)
b += text(550, 254, '贯穿全程的 3 个连续工作流：　持续测试　　·　　安全　　·　　合规', 16, weight='600', color=AMBER, width=55)
b += rect(40, 288, 500, 50, '#eef4fc', BLUE, 6) + text(290, 319, 'CI（持续集成）：自动构建、测试与合并', 14, color=BLUE, width=32)
b += rect(560, 288, 500, 50, '#eef8f5', TEAL, 6) + text(810, 319, 'CD（持续交付/部署）：快速安全交付生产', 14, color=TEAL, width=32)
register('cicd-devops', 'CI/CD 与 DevOps 生命周期', '工程流程', b, 1100, 364)

# ---------- 第 4 章 ----------
flow(
    'project-initiation',
    '项目立项的 4 个过程与可行性研究 3 种结论',
    ['1. 项目发起\n书面申请材料', '2. 项目论证\n可行性研究', '3. 项目审核\n领导/部门审批', '4. 项目立项\n列入项目计划'],
    sub='结论：①可行按计划进行　②基本可行需修改方案　③不可行终止项目',
    color=PURPLE,
)

grid(
    'feasibility-8dims',
    '可行性研究的 8 个评估维度（课件 Slide 8）',
    [
        ('技术可行性', '现有技术能否实现及风险'),
        ('经济可行性', '成本—效益分析、现值、回收期'),
        ('操作可行性', '法规/组织/人员环境是否可行'),
        ('社会可行性', '社会影响与合规性评估'),
        ('计划可行性', '时间进度与里程碑可行性'),
        ('战略可行性', '是否符合组织长远战略'),
        ('市场可行性', '市场需求与竞争条件'),
        ('风险可行性', '整体风险识别与可控性'),
    ],
    cols=4, cell_h=102, accent=PURPLE,
)

b = titlebar('现金流与折现示意：课件 Slide 21 算例（3000 元 / 12% / 5 年）', '每年节省 1000 元折现为现值累加，纯收入 = 3604.78 − 3000 = 604.78 元，回收期 ≈ 3.94 年')
b += line(90, 225, 1020, 225, INK, marker='arrow')
vals = [-3000, 892.86, 797.19, 711.78, 635.52, 567.43]
for i, v in enumerate(vals):
    x = 155 + i * 155
    if v < 0:
        hh = 115
        b += rect(x - 28, 225, 56, hh, '#fff2ee', RED, 4)
        b += text(x, 362, f't=0\n{v:.0f}', 13, color=RED)
    else:
        hh = int(v / 1000 * 115)
        b += rect(x - 28, 225 - hh, 56, hh, '#eef8f5', TEAL, 4)
        b += text(x, 212 - hh, f'{v:.2f}', 13, color=TEAL)
        b += text(x, 250, f't={i} 年', 13, color=GRAY)
b += text(790, 326, '累计现值 3604.78 元（第 3 年 2401.83 → 第 4 年 3037.35）', 14, color=BLUE, width=42, weight='600')
register('cash-flow', '现金流折现时间轴', '财务示意图', b, 1100, 392)

flow(
    'feasibility-steps',
    '可行性研究 5 步骤与项目开发计划衔接',
    ['1. 明确系统\n目标', '2. 分析研究\n现行系统', '3. 设计高层\n逻辑模型', '4. 获得并比较\n可行方案', '5. 撰写可行性\n研究报告', '制定项目\n开发计划'],
    sub='分析现行系统：组织结构图 + 系统流程图 + 数据流图与数据字典',
    color=PURPLE,
)
