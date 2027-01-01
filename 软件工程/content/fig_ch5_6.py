"""第 5、6 章原生 SVG 图表（含 SA→SD、定货系统 DFD、E-R、三图转换核心图）。"""
from figures import (
    FIGURES, BLUE, TEAL, RED, AMBER, PURPLE, INK, GRAY,
    wrap, text, line, path, rect, box, circle, dot, titlebar, register, flow, tree, grid,
)

# ---------- 第 5 章 ----------
grid(
    'req-overview',
    '软件开发的 3 个核心问题与需求分类',
    [
        ('Why to do? 可行性研究', '决定“做还是不做”，\n输出可行性研究报告'),
        ('What to do? 需求分析', '决定“系统必须做什么”，\n输出 SRS 需求规格说明书'),
        ('How to do? 系统设计', '决定“怎么做”，\n输出概要与详细设计文档'),
        ('运行环境要求', '硬件环境（CPU/内存/外设）\n软件环境（OS/DBMS/语言）'),
        ('功能性需求', '提供的服务、输入输出接口、\n特定行为与异常处理'),
        ('非功能性需求', '性能、可靠性、可用性、安全、\n约束与标准（尽量量化）'),
    ],
    cols=3, cell_h=118, accent=BLUE,
)

flow(
    'req-steps',
    '需求分析 4 个步骤',
    ['1. 需求获取\n问卷/访谈/原型', '2. 分析建模\nDFD/E-R/状态图', '3. 需求描述\n编制 SRS 文档', '4. 需求验证评审\n开发方+客户方'],
    sub='需求管理贯穿全程：识别与文档化 · 变化控制 · 可追踪性',
    loop_label='迭代求精：需求变化须经协商、验证并更新文档',
)

flow(
    'sa-4steps',
    '结构化分析（SA）从当前系统到目标系统的 4 个步骤',
    ['当前系统的\n具体模型', '当前系统的\n逻辑模型', '目标系统的\n逻辑模型', '补充人机界面\n和其他问题'],
    sub='先抽象出本质（排除次要物理细节），再明确目标系统“做什么”',
    color=TEAL,
)

# SA 模型总图（同心圆，还原 Slide 34）
b = titlebar('结构化分析模型总图（核心 # · 还原第 5 章 Slide 34）', '核心为“数据字典”，围绕核心有 3 大模型与外环 3 类规格说明')
cx, cy = 550, 290
b += f'<circle cx="{cx}" cy="{cy}" r="196" fill="#eef4fc" stroke="{BLUE}" stroke-width="2"/>'
b += f'<circle cx="{cx}" cy="{cy}" r="126" fill="#eef8f5" stroke="{TEAL}" stroke-width="2"/>'
b += f'<circle cx="{cx}" cy="{cy}" r="56" fill="#fff8ea" stroke="{AMBER}" stroke-width="2.2"/>'
for ang_deg in [-90, 30, 150]:
    import math
    rad = math.radians(ang_deg)
    b += line(cx + 56 * math.cos(rad), cy + 56 * math.sin(rad), cx + 196 * math.cos(rad), cy + 196 * math.sin(rad), INK, marker='', width=1.6)
b += text(cx, cy - 3, '数据\n字典', 16, weight='650', color=AMBER, width=6)
b += text(cx - 78, cy - 38, '实体—关系图\n(数据建模)', 14, weight='600', color=TEAL, width=10)
b += text(cx + 78, cy - 38, '数据流图 DFD\n(功能建模)', 14, weight='600', color=TEAL, width=10)
b += text(cx, cy + 84, '状态转换图\n(行为建模)', 14, weight='600', color=TEAL, width=12)
b += text(cx - 134, cy - 78, '数据对象\n描述', 14, weight='600', color=BLUE, width=8)
b += text(cx + 134, cy - 78, '处理规格\n说明', 14, weight='600', color=BLUE, width=8)
b += text(cx, cy + 158, '控制规格说明', 14, weight='600', color=BLUE, width=14)
register('sa-model-hub', '结构化分析模型总图（同心圆）', 'SA分析模型', b, 1100, 514, '数据字典是黏合功能、数据、行为三大模型的“核心”。')

# 定货系统顶层 DFD（还原 Slide 53）
b = titlebar('定货系统顶层 DFD（0 层 / 环境图 · 还原 Slide 53）', '只含一个代表整个系统的加工，标明系统边界与外部实体的输入输出')
b += box(90, 145, 190, 100, '仓库管理员', 'external', INK, 17)
b += box(455, 120, 190, 150, '0\n定货系统', 'dfd', BLUE, 18)
b += box(820, 145, 190, 100, '采购员', 'external', INK, 17)
b += line(280, 195, 455, 195, BLUE, width=2.2) + text(367, 180, '事务', 16, weight='600', color=BLUE)
b += line(645, 195, 820, 195, BLUE, width=2.2) + text(732, 180, '定货报表', 16, weight='600', color=BLUE)
register('dfd-order-top', '定货系统顶层环境图（0 层 DFD）', 'DFD数据流图', b, 1100, 320)

# 定货系统 1 层 DFD（还原 Slide 54）
b = titlebar('定货系统 1 层功能级 DFD（还原 Slide 54）', '外部边界流与顶层严格平衡：输入“事务”，输出“定货报表”')
b += box(245, 88, 220, 52, 'D1\n库存清单', 'store', TEAL)
b += box(45, 195, 165, 86, '仓库管理员', 'external', INK, 16)
b += box(280, 180, 155, 116, '1\n处理事务', 'dfd', BLUE, 16)
b += box(585, 180, 155, 116, '2\n产生报表', 'dfd', BLUE, 16)
b += box(885, 195, 165, 86, '采购员', 'external', INK, 16)
b += box(440, 336, 220, 52, 'D2\n定货信息', 'store', TEAL)
b += line(210, 238, 280, 238, BLUE, width=2.2) + text(245, 224, '事务', 14, weight='600', color=BLUE)
b += path('M357,180 V140', TEAL, marker='arrow', width=2) + path('M357,140 V180', TEAL, marker='arrow', width=2)
b += text(415, 165, '库存清单', 14, color=TEAL, width=8)
b += path('M357,296 Q360,362 440,362', BLUE, width=2) + text(330, 348, '定货信息', 13, color=BLUE, width=8)
b += path('M610,336 Q615,310 640,296', BLUE, width=2) + text(662, 326, '定货信息', 13, color=BLUE, width=8)
b += line(740, 238, 885, 238, BLUE, width=2.2) + text(812, 224, '定货报表', 14, weight='600', color=BLUE)
register('dfd-order-l1', '定货系统 1 层功能级 DFD', 'DFD数据流图', b, 1100, 418)

# 定货系统进一步分解 DFD（还原 Slide 55）
b = titlebar('定货系统子图分解 DFD（1.1~1.3 细化 · 还原 Slide 55）', '父加工 1 的输入输出（事务、D1、定货信息）与子图边界完全一致')
b += box(335, 86, 220, 50, 'D1\n库存清单', 'store', TEAL)
b += box(28, 195, 140, 82, '仓库管理员', 'external', INK, 15)
b += box(210, 182, 120, 108, '1.1\n接收事务', 'dfd', BLUE, 15)
b += box(385, 182, 130, 108, '1.2\n更新库存清单', 'dfd', BLUE, 14)
b += box(575, 182, 125, 108, '1.3\n处理事务', 'dfd', BLUE, 15)
b += box(760, 182, 125, 108, '2\n产生报表', 'dfd', BLUE, 15)
b += box(940, 195, 134, 82, '采购员', 'external', INK, 15)
b += box(620, 338, 210, 50, 'D2\n定货信息', 'store', TEAL)
b += line(168, 236, 210, 236, BLUE, width=2) + text(189, 222, '事务', 13, color=BLUE)
b += line(330, 236, 385, 236, BLUE, width=2) + text(357, 222, '事务', 13, color=BLUE)
b += path('M450,182 V136', TEAL, width=2) + path('M450,136 V182', TEAL, width=2) + text(506, 163, '库存清单', 13, color=TEAL)
b += line(515, 236, 575, 236, BLUE, width=2) + text(545, 222, '库存\n信息', 13, color=BLUE, width=6)
b += path('M637,290 Q638,324 660,338', BLUE, width=2) + text(594, 326, '定货信息', 13, color=BLUE)
b += path('M775,338 Q795,318 815,290', BLUE, width=2) + text(844, 322, '定货信息', 13, color=BLUE)
b += line(885, 236, 940, 236, BLUE, width=2) + text(912, 222, '定货\n报表', 13, color=BLUE, width=6)
register('dfd-order-l2', '定货系统子图分解（1.1~1.3）', 'DFD数据流图', b, 1100, 418)

# DFD 常见错误（还原 Slides 50-51）
b = titlebar('DFD 两类常见绘图错误（考场扣分红线 · Slides 50–51）', '所有数据流必须经由加工变换；每个加工至少有 1 个输入和 1 个输出')
b += rect(35, 92, 500, 210, '#fff7f5', RED, 8)
b += text(285, 122, '错误 1：黑洞（无输出）与奇迹（无输入）', 15, weight='650', color=RED, width=26)
b += box(70, 155, 110, 52, '数据源', 'external', INK, 14) + line(180, 181, 220, 181, RED) + box(220, 152, 95, 58, '加工\n无输出', 'dfd', RED, 13)
b += box(335, 152, 95, 58, '加工\n无输入', 'dfd', RED, 13) + line(430, 181, 465, 181, RED) + box(465, 155, 52, 52, '终点', 'external', INK, 13)
b += text(285, 260, '✗ 每个加工必须既有输入又有输出', 14, color=RED, width=28)

b += rect(565, 92, 500, 210, '#fff7f5', RED, 8)
b += text(815, 122, '错误 2：绕过加工直接相连', 15, weight='650', color=RED, width=26)
b += box(595, 145, 115, 42, '数据源', 'external', INK, 13) + line(710, 166, 895, 166, RED) + box(895, 145, 115, 42, '数据终点', 'external', INK, 13)
b += box(595, 200, 115, 42, '外部实体', 'external', INK, 13) + line(710, 221, 895, 221, RED) + box(895, 200, 115, 42, 'D1\n数据存储', 'store', RED, 13)
b += box(595, 250, 115, 42, 'D1\n存储1', 'store', RED, 13) + line(710, 271, 895, 271, RED) + box(895, 250, 115, 42, 'D2\n存储2', 'store', RED, 13)
b += text(802, 159, '✗ 禁', 12, color=RED) + text(802, 214, '✗ 禁', 12, color=RED) + text(802, 264, '✗ 禁', 12, color=RED)
register('dfd-errors', 'DFD 常见两类绘图错误', 'DFD规范对照', b, 1100, 326)

# E-R 三类联系
b = titlebar('E-R 图的 3 种基本联系类型（Chen 氏记法）', '实体用矩形、属性用椭圆、联系用菱形、无向边连接')
rows_er = [
    (112, '人员', '分配', '车位', '1', '1', '1:1 一对一'),
    (194, '订单', '包含', '订单行', '1', 'N', '1:N 一对多'),
    (276, '学生', '选修', '课程', 'M', 'N', 'M:N 多对多'),
]
for y, e1, rel, e2, c1, c2, lbl in rows_er:
    b += box(130, y, 160, 56, e1, 'sharp', BLUE, 16)
    b += box(420, y - 6, 150, 68, rel, 'diamond', AMBER, 15)
    b += box(700, y, 160, 56, e2, 'sharp', BLUE, 16)
    b += line(290, y + 28, 420, y + 28, INK, marker='') + line(570, y + 28, 700, y + 28, INK, marker='')
    b += text(355, y + 18, c1, 15, weight='650', color=RED) + text(635, y + 18, c2, 15, weight='650', color=RED)
    b += text(965, y + 34, lbl, 15, weight='600', color=TEAL, width=12)
register('er-relations-3', 'E-R 图三种基本联系类型', 'ER图', b, 1100, 368)

# 商店-商品-职工 E-R 图（Slides 65-66）
b = titlebar('商业集团 E-R 图（课件 Slides 65–66 转关系模型原例）', '注意联系自身也带有属性：「聘用」有聘期/月薪，「销售」有月销售量')
# 实体与联系
b += box(475, 195, 150, 64, '商店', 'sharp', BLUE, 18)
b += box(45, 195, 150, 64, '职工', 'sharp', BLUE, 18)
b += box(905, 195, 150, 64, '商品', 'sharp', BLUE, 18)
b += box(265, 189, 130, 76, '聘用', 'diamond', AMBER, 16)
b += box(705, 189, 130, 76, '销售', 'diamond', AMBER, 16)
b += line(195, 227, 265, 227, INK, marker='') + line(395, 227, 475, 227, INK, marker='')
b += line(625, 227, 705, 227, INK, marker='') + line(835, 227, 905, 227, INK, marker='')
b += text(230, 214, 'N', 15, weight='650', color=RED) + text(435, 214, '1', 15, weight='650', color=RED)
b += text(665, 214, 'M', 15, weight='650', color=RED) + text(870, 214, 'N', 15, weight='650', color=RED)
# 属性椭圆
def attr(cx, cy, rx, ry, lbl, ax, ay, key=False):
    return line(ax, ay, cx, cy, GRAY, marker='', width=1.4) + f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="white" stroke="{TEAL}" stroke-width="1.5"/>' + text(cx, cy + 5, lbl, 13, color=INK, underline=key, width=10)
b += attr(70, 125, 48, 22, '职工编号', 100, 195, True)
b += attr(170, 118, 36, 22, '姓名', 140, 195)
b += attr(75, 326, 36, 22, '性别', 105, 259)
b += attr(165, 326, 36, 22, '业绩', 145, 259)
b += attr(295, 326, 36, 22, '聘期', 320, 265)
b += attr(375, 326, 36, 22, '月薪', 345, 265)
b += attr(465, 118, 48, 22, '商店编号', 515, 195, True)
b += attr(570, 118, 42, 22, '商店名', 560, 195)
b += attr(550, 326, 38, 22, '地址', 550, 259)
b += attr(770, 326, 48, 22, '月销售量', 770, 265)
b += attr(930, 118, 42, 22, '商品号', 955, 195, True)
b += attr(1025, 118, 42, 22, '商品名', 1005, 195)
b += attr(935, 326, 36, 22, '规格', 955, 259)
b += attr(1020, 326, 36, 22, '单价', 1000, 259)
b += text(550, 392, '下划线为主键：商店(商店编号,商店名,地址) ｜ 商品(商品号,商品名,规格,单价) ｜ 职工(职工编号,姓名,性别,业绩,聘期,月薪,商店编号) ｜ 销售(商店编号,商品号,月销售量)', 13, color=BLUE, width=82)
register('er-store-chen', '商业集团商店—商品—职工 E-R 图', 'ER图（Chen氏）', b, 1100, 422)

# 图书状态转换图（还原 Slide 72）
b = titlebar('图书借阅在库数量更新状态转换图（还原第 5 章 Slide 72）', '仅 1 个初态，可有 0~多个终态；箭线标事件，状态框内写动作')
b += dot(58, 175)
b += box(115, 140, 145, 70, '图书', 'process', BLUE, 16)
b += box(335, 140, 180, 70, '可借阅\n更新在库数量', 'process', TEAL, 14)
b += box(620, 140, 210, 70, '借出\n借阅/更新在库数量', 'process', AMBER, 14)
b += box(620, 285, 210, 70, '丢弃\n更新在库数量', 'process', RED, 14)
b += dot(925, 320, final=True)
b += line(65, 175, 115, 175, INK)
b += line(260, 175, 335, 175, INK) + text(297, 162, '分类', 14)
b += line(515, 175, 620, 175, INK) + text(567, 162, '借阅', 14)
b += path('M725,140 V96 H805 V140', AMBER, width=2) + text(765, 86, '续借', 14, color=AMBER)
b += path('M680,140 V106 H425 V140', TEAL, width=2) + text(552, 96, '归还', 14, color=TEAL)
b += path('M425,210 V320 H620', RED, width=2) + text(510, 308, '破损', 14, color=RED)
b += line(725, 210, 725, 285, RED, width=2) + text(755, 252, '遗失', 14, color=RED)
b += line(830, 320, 913, 320, INK)
register('std-library', '图书状态转换图', '状态转换图', b, 1100, 386)

grid(
    'dd-symbols',
    '数据字典常用符号速查（还原 Slide 75）',
    [
        ('=　被定义为', '给出数据项/流的结构定义'),
        ('+　与（顺序）', 'X = a + b（a 和 b 组成）'),
        ('[...|...]　或', 'X = [a | b]（二选一）'),
        ('m{...}n　重复', 'X = 2{a}6（重复 2~6 次）'),
        ('{...}　重复', 'X = {a}（0 个或多个 a）'),
        ('(...)　可选', 'X = (a)（可出现也可不出现）'),
        ('“...”　基本元素', 'X = “a”（字面字符取值）'),
        ('..　连接符', 'X = 1..9（1 至 9 任意值）'),
    ],
    cols=4, cell_h=96, accent=AMBER,
)

# 产品 A/B 判定树（Slides 79-82）
b = titlebar('产品 A/B 超产奖励判定树（修正 Slide 80 规则 5 笔误）', '从左向右按条件逐层分支，叶子结点给出对应奖励公式')
b += box(40, 200, 120, 56, '计算超产奖励', color=BLUE, size=14)
b += path('M160,228 H215 V138 H260', BLUE) + path('M160,228 H215 V322 H260', TEAL)
b += box(260, 114, 110, 48, '产品 A', color=BLUE, size=15)
b += box(260, 298, 110, 48, '产品 B', color=TEAL, size=15)
# A 的 3 分支
for dy, cond, act in [(88, 'N ≤ 100', '2N'), (138, '100 < N ≤ 150', '2.5(N−100)+200'), (188, 'N > 150', '3(N−150)+325')]:
    b += path(f'M370,138 H420 V{dy} H465', BLUE) + text(555, dy + 5, cond, 14, color=INK, width=16)
    b += line(645, dy, 710, dy, BLUE) + box(710, dy - 19, 250, 38, act, color=BLUE, size=14)
# B 的 3 分支
for dy, cond, act, col in [(272, 'N ≤ 50', '3N', TEAL), (322, '50 < N ≤ 100', '4(N−50)+150', RED), (372, 'N > 100', '5(N−100)+350', TEAL)]:
    b += path(f'M370,322 H420 V{dy} H465', col) + text(555, dy + 5, cond, 14, color=INK, width=16)
    b += line(645, dy, 710, dy, col) + box(710, dy - 19, 250, 38, act, color=col, size=14)
register('decision-tree-ab', '产品 A/B 超产奖励判定树', '判定树', b, 1100, 422, '注意红框处已按 Slide 79 题干（超出 50 件部分每件奖 4 元）修正原稿表格的笔误。')

tree(
    'hierarchy-box',
    '层次方框图示例（数据组成关系，非调用关系）',
    '电子相册管理系统数据',
    ['用户信息\n编号/账号/密码', '相册信息\n相册名/分类/日期', '照片信息\n标题/路径/标签', '评论信息\n作者/内容/时间'],
    sub='层次方框图描绘数据的层次组成关系，不是软件功能模块调用图',
    color=AMBER,
)

b = titlebar('Warnier 图示例：报纸的数据组成（含条件与重复）', '比层次方框图更详细：大括号表达展开，(1,m) 表重复次数，⊕ 表异或可选')
b += text(60, 210, '报纸', 17, 'start', weight='650')
b += path('M120,115 Q102,115 102,140 V190 Q102,205 90,205 Q102,205 102,220 V270 Q102,295 120,295', BLUE, marker='', width=2)
b += text(135, 130, '报头（标题、日期、期号）', 15, 'start', width=26)
b += text(135, 210, '版面 (1, 40) 重复', 15, 'start', color=TEAL, width=22)
b += path('M340,175 Q325,175 325,190 V205 Q325,205 316,205 Q325,205 325,215 V240 Q325,250 340,250', TEAL, marker='', width=2)
b += text(355, 188, '新闻 / 栏目 (0, n)', 14, 'start', width=24)
b += text(355, 224, '广告 (0, m)　⊕ 公告 (0, 1)', 14, 'start', width=28)
b += text(135, 290, '报尾（编辑部、印刷信息）', 15, 'start', width=26)
register('warnier-news', 'Warnier 图示例（报纸结构）', 'Warnier图', b, 1100, 336)

b = titlebar('IPO 图基本形式（输入 / 处理 / 输出）', '空心大箭头表示数据通信；改进模块 IPO 图还记录调用清单与变量')
b += box(55, 128, 250, 150, '输入（Input）\n旧主文件\n事务文件', 'sharp', BLUE, 15)
b += box(425, 128, 250, 150, '处理（Process）\n1. 读事务与旧记录\n2. 匹配并更新字段\n3. 写入新记录', 'sharp', TEAL, 14)
b += box(795, 128, 250, 150, '输出（Output）\n新主文件\n错误清单', 'sharp', AMBER, 15)
b += path('M320,185 H385 V170 L415,203 L385,236 V221 H320 Z', BLUE, marker='', fill='#eef4fc', width=2)
b += path('M690,185 H755 V170 L785,203 L755,236 V221 H690 Z', TEAL, marker='', fill='#eef8f5', width=2)
register('ipo-diagram', 'IPO 图基本形式', 'IPO图', b, 1100, 314)

# ---------- 第 6 章 ----------
grid(
    'design-taxonomy',
    '软件设计的两种分类观点（第 6 章 6.1.3）',
    [
        ('活动任务观点（5 类）', '1. 数据设计　2. 体系结构设计\n3. 接口设计　4. 构件设计\n5. 部署设计'),
        ('工程管理观点（2 阶段）', '概要设计（总体设计）：架构/接口/全局数据\n详细设计：模块内部算法/数据结构/细节接口'),
    ],
    cols=2, cell_h=126, accent=BLUE,
)

tree(
    'modular-abstraction',
    '抽象、模块化与逐步求精（CAD 图形软件示例）',
    '抽象 1：CAD 图形软件（宏观概念）',
    ['用户界面任务', '创建二维图形\n→ 画线 / 画圆', '显示图形任务', '管理图形文件'],
    sub='逐步求精是抽象的逆过程，抽象程度随层次向下逐层降低',
)

b = titlebar('信息隐藏与模块接口（API）', '只公开必须让外界知道的接口，把内部数据结构和算法细节隐藏起来')
b += rect(90, 110, 310, 170, '#eef4fc', BLUE, 10)
b += text(245, 165, '外部调用模块', 17, weight='650', color=BLUE)
b += text(245, 210, '仅通过有限接口交互\n不依赖内部实现细节', 14, width=18)
b += rect(455, 150, 170, 90, '#fff8ea', AMBER, 8)
b += text(540, 192, '公开接口\n(API)', 16, weight='650', color=AMBER)
b += rect(680, 110, 320, 170, '#eef8f5', TEAL, 10)
b += text(840, 152, '目标模块内部（隐藏）', 16, weight='650', color=TEAL)
b += rect(720, 178, 240, 36, 'white', TEAL, 5) + text(840, 202, '私有数据结构', 14)
b += rect(720, 224, 240, 36, 'white', TEAL, 5) + text(840, 248, '具体算法细节', 14)
b += line(400, 195, 455, 195, BLUE, width=2.2) + line(625, 195, 680, 195, TEAL, width=2.2)
register('information-hiding', '信息隐藏示意图', '设计原则示意', b, 1100, 312)

# 7 级耦合阶梯
b = titlebar('7 种模块耦合度（由低到高 · 独立性由强到弱）', '原则：尽量数据耦合，少用控制耦合，限制公共耦合，坚决不用内容耦合')
couplings = [
    ('非直接耦合', '理想 / 低度', TEAL),
    ('数据耦合', '理想 / 低度', TEAL),
    ('特征(标记)耦合', '可接受 / 中度', BLUE),
    ('控制耦合', '可接受 / 中度', AMBER),
    ('外部耦合', '不希望 / 高度', RED),
    ('公共耦合', '不希望 / 高度', RED),
    ('内容耦合', '坚决避免 / 最高', '#8b2420'),
]
for i, (nm, lv, col) in enumerate(couplings):
    x = 34 + i * 149
    hh = 58 + i * 24
    y = 300 - hh
    b += rect(x, y, 138, hh, col, col, 6)
    b += text(x + 69, y + 26, nm, 14, color='white', weight='650', width=8)
    b += text(x + 69, 326, lv, 12, color=INK, width=10)
b += text(550, 362, '耦合度从左到右越来越高  →   模块独立性从左到右越来越弱  →', 14, color=GRAY, width=52)
register('coupling-7', '7 种模块耦合度阶梯图', '对照示意', b, 1100, 390)

# 7 级内聚阶梯
b = titlebar('7 种模块内聚性（由低到高 · 独立性由弱到强）', '以正文 Slide 38/39 为准第 6 级为“顺序内聚”（原稿 Slide 40 汇总图误标“信息内聚”）')
cohesions = [
    ('偶然/巧合内聚', '不希望 / 低端', RED),
    ('逻辑内聚', '不希望 / 低端', RED),
    ('时间内聚', '不希望 / 低端', AMBER),
    ('过程内聚', '可接受 / 中端', BLUE),
    ('通信内聚', '可接受 / 中端', BLUE),
    ('顺序内聚*', '理想 / 高端', TEAL),
    ('功能内聚', '理想 / 高端', '#0e5a55'),
]
for i, (nm, lv, col) in enumerate(cohesions):
    x = 34 + i * 149
    hh = 58 + i * 24
    y = 300 - hh
    b += rect(x, y, 138, hh, col, col, 6)
    b += text(x + 69, y + 26, nm, 14, color='white', weight='650', width=8)
    b += text(x + 69, 326, lv, 12, color=INK, width=10)
b += text(550, 362, '内聚性从左到右越来越高  →   模块独立性从左到右越来越强  →', 14, color=GRAY, width=52)
register('cohesion-7', '7 种模块内聚性阶梯图', '对照示意', b, 1100, 390)

# 耦合改进实例（Slides 18 & 21）
b = titlebar('降低耦合度两个经典改写实例（课件 Slides 17–21）', '拆分冗余数据结构或控制标志，将特征/控制耦合降为理想的数据耦合')
b += rect(35, 92, 500, 210, 'white', '#cbd7e3', 8)
b += text(285, 120, '特征耦合 → 数据耦合（水电费）', 15, weight='650', color=BLUE)
b += box(60, 145, 180, 44, '计算水电费', color=RED, size=14) + box(60, 225, 180, 44, '计算水费', color=RED, size=14)
b += line(150, 189, 150, 225, RED) + text(202, 212, '住户情况', 12, color=RED)
b += text(278, 212, '⇒', 22, color=TEAL)
b += box(315, 145, 195, 44, '计算水电费', color=TEAL, size=14) + box(315, 225, 195, 44, '计算水费', color=TEAL, size=14)
b += line(412, 189, 412, 225, TEAL) + text(468, 212, '本月用水量', 12, color=TEAL)

b += rect(565, 92, 500, 210, 'white', '#cbd7e3', 8)
b += text(815, 120, '控制耦合 → 数据耦合（平均/最高分）', 15, weight='650', color=BLUE)
b += box(590, 145, 175, 44, 'A 模块', color=RED, size=14) + box(590, 225, 175, 44, '计算平均或最高', color=RED, size=13)
b += line(677, 189, 677, 225, RED) + text(730, 212, '标志+成绩', 12, color=RED)
b += text(805, 212, '⇒', 22, color=TEAL)
b += box(840, 145, 200, 44, 'A 模块', color=TEAL, size=14)
b += box(835, 225, 100, 44, '算平均分', color=TEAL, size=13) + box(945, 225, 100, 44, '算最高分', color=TEAL, size=13)
b += line(910, 189, 885, 225, TEAL) + line(970, 189, 995, 225, TEAL)
register('coupling-refactor', '特征/控制耦合改写为数据耦合', '重构对照图', b, 1100, 326)

# ★ 核心：SA → SD 关系映射图（严格还原 Slide 69 原图 4 组连线）
b = titlebar('结构化分析与结构化设计的关系图（核心 # · 严格还原 Slide 69）', '左侧 3 项绕下方 → 数据设计；DFD → 体系结构与接口设计；处理/状态/控制规格 → 过程设计')
import math
cx, cy = 305, 286
b += f'<circle cx="{cx}" cy="{cy}" r="174" fill="#eef4fc" stroke="{BLUE}" stroke-width="2"/>'
b += f'<circle cx="{cx}" cy="{cy}" r="110" fill="#eef8f5" stroke="{TEAL}" stroke-width="2"/>'
b += f'<circle cx="{cx}" cy="{cy}" r="48" fill="#fff8ea" stroke="{AMBER}" stroke-width="2.2"/>'
for ang_deg in [-90, 30, 150]:
    rad = math.radians(ang_deg)
    b += line(cx + 48 * math.cos(rad), cy + 48 * math.sin(rad), cx + 174 * math.cos(rad), cy + 174 * math.sin(rad), INK, marker='', width=1.4)
b += text(cx, cy - 2, '数据\n字典', 14, weight='650', color=AMBER, width=6)
b += text(cx - 72, cy - 28, 'E-R 图', 13, weight='600', color=TEAL, width=8)
b += text(cx + 72, cy - 28, 'DFD', 13, weight='600', color=TEAL, width=8)
b += text(cx, cy + 78, '状态转换图', 13, weight='600', color=TEAL, width=10)
b += text(cx - 118, cy - 68, '数据对象\n描述', 13, weight='600', color=BLUE, width=8)
b += text(cx + 118, cy - 68, '处理规格\n说明', 13, weight='600', color=BLUE, width=8)
b += text(cx, cy + 144, '控制规格说明', 13, weight='600', color=BLUE, width=12)
b += text(cx, 520, '结构化分析模型（SA）', 15, weight='650', color=INK)

# 右：SD 设计模型金字塔（自顶向下：过程/接口/体系结构/数据）
pyr = [
    (750, 122, 220, 72, '过程设计\n（详细设计/算法）', '#f3effa', PURPLE),
    (700, 202, 320, 72, '接口设计\n（模块间/内外部）', '#fff8ea', AMBER),
    (650, 282, 420, 72, '体系结构设计\n（模块层次结构图）', '#eef8f5', TEAL),
    (600, 362, 480, 72, '数据设计\n（数据结构与数据库）', '#eef4fc', BLUE),
]
for x, y, w, h, lbl, fill, col in pyr:
    b += rect(x, y, w, h, fill, col, 8, sw=2)
    b += text(x + w / 2, y + 31, lbl, 15, weight='650', color=INK, width=20)
b += text(840, 520, '结构化设计模型（SD）', 15, weight='650', color=INK)

# ① 蓝线：数据对象描述 + E-R 图 + 数据字典 → 左侧汇合绕下方 → 数据设计
b += path('M146,218 H78 V478 H572 V398 H600', BLUE, width=2.2)
b += line(202, 254, 78, 254, BLUE, marker='', width=2.0)
b += line(257, 286, 78, 286, BLUE, marker='', width=2.0)
b += text(330, 496, '数据对象描述 ＋ E-R 图 ＋ 数据字典 → 数据设计', 12, color=BLUE, width=42, weight='600')

# ② 琥珀线：DFD → 接口设计（水平直连）
b += path('M406,246 H700', AMBER, width=2.2)
b += text(536, 236, 'DFD →', 12, color=AMBER, width=10, weight='600')

# ③ 青绿线：DFD → 体系结构设计
b += path('M406,274 H518 V318 H650', TEAL, width=2.2)
b += text(576, 308, 'DFD →', 12, color=TEAL, width=10, weight='600')

# ④ 紫线：处理规格说明 + 状态转换图 + 控制规格说明 → 右侧汇合 → 过程设计
b += path('M456,196 H564 V158 H750', PURPLE, width=2.2)
b += line(352, 362, 564, 362, PURPLE, marker='', width=2.0)
b += line(366, 424, 564, 424, PURPLE, marker='', width=2.0)
b += line(564, 196, 564, 424, PURPLE, marker='', width=2.0)
b += text(642, 148, '处理/状态/控制规格 →', 12, color=PURPLE, width=18, weight='600')
register('sa-to-sd-map', '结构化分析与结构化设计的关系映射图', '核心映射图', b, 1100, 540, '严格对照第 6 章 Slide 69 原图：左侧 3 项绕下方连向数据设计，DFD 分连接口与体系结构设计，处理/状态/控制规格汇合连向过程设计。')

# HIPO 图（销售管理系统，Slide 75）
b = titlebar('HIPO 图示例：销售管理系统 H 图（带编号层次图）', '顶层不编号，子模块逐级编号以支持可追踪性；每个模块可附一张 IPO 表')
b += box(440, 88, 220, 46, '销售管理系统', color=BLUE, size=15)
b += line(550, 134, 550, 156, marker='') + line(160, 156, 940, 156, marker='')
for x, lbl in [(80, '订货处理 1.0'), (340, '进货处理 2.0'), (600, '销售统计 3.0'), (860, '缺货处理 4.0')]:
    b += line(x + 80, 156, x + 80, 178, marker='') + box(x, 178, 160, 46, lbl, color=TEAL, size=14)
b += line(160, 224, 160, 248, marker='') + line(115, 248, 495, 248, marker='')
for x, lbl in [(35, '输入并检验\n订单 1.1'), (225, '读库存记录\n1.2'), (415, '确定能否\n供货 1.3')]:
    b += line(x + 80, 248, x + 80, 270, marker='') + box(x, 270, 160, 52, lbl, color=AMBER, size=13)
b += line(495, 322, 495, 344, marker='') + line(395, 344, 600, 344, marker='')
b += line(395, 344, 395, 362, marker='') + box(305, 362, 180, 44, '可供货处理 1.3.1', color=PURPLE, size=13)
b += line(600, 344, 600, 362, marker='') + box(510, 362, 180, 44, '缺货货单留底 1.3.2', color=PURPLE, size=13)
register('hipo-sales', '销售管理系统 HIPO 图（H 图）', 'HIPO图', b, 1100, 428)

b = titlebar('结构图（Structure Chart）传递信息与附加控制符号', '尾部空心圆 = 数据信息，尾部实心圆 = 控制信息；菱形 = 选择调用，弧形 = 循环调用')
b += box(440, 96, 220, 54, '主控模块 M', color=BLUE, size=15)
b += box(130, 240, 200, 54, '数据子模块 A', color=TEAL, size=15)
b += box(450, 240, 200, 54, '条件子模块 B', color=AMBER, size=15)
b += box(770, 240, 200, 54, '循环子模块 C', color=PURPLE, size=15)
b += line(480, 150, 230, 240, INK, marker='')
b += line(550, 150, 550, 240, INK, marker='')
b += line(620, 150, 870, 240, INK, marker='')
# 数据空心圆 & 控制实心圆
b += f'<path d="M312,186 L252,208" fill="none" stroke="{TEAL}" stroke-width="2" marker-start="url(#dot-open)" marker-end="url(#arrow)"/>'
b += text(248, 178, '数据（空心圆）', 13, color=TEAL, width=12)
b += f'<path d="M342,216 L396,196" fill="none" stroke="{RED}" stroke-width="2" marker-start="url(#dot-fill)" marker-end="url(#arrow)"/>'
b += text(415, 222, '控制（实心圆）', 13, color=RED, width=12)
# 菱形与弧形
b += f'<polygon points="550,148 564,162 550,176 536,162" fill="white" stroke="{AMBER}" stroke-width="2"/>'
b += text(618, 166, '条件调用', 13, color=AMBER)
b += path('M680,146 A42,32 0 0 1 735,190', PURPLE, marker='arrow', width=2)
b += text(776, 156, '循环调用', 13, color=PURPLE)
register('structure-chart-symbols', '结构图符号对照', '结构图', b, 1100, 326)

b = titlebar('面向数据流设计（一）：变换分析', '先划定输入分支、变换中心与输出分支，再映射为“主控 + 输入/变换/输出”结构图')
b += box(70, 115, 200, 74, '输入分支\n（逻辑输入）', color=BLUE, size=15)
b += box(450, 115, 200, 74, '变换中心\n（核心加工）', color=TEAL, size=15)
b += box(830, 115, 200, 74, '输出分支\n（逻辑输出）', color=AMBER, size=15)
b += line(270, 152, 450, 152, BLUE, width=2.2) + line(650, 152, 830, 152, TEAL, width=2.2)
b += line(360, 96, 360, 208, RED, True, marker='') + line(740, 96, 740, 208, RED, True, marker='')
b += text(550, 232, '↓ 映射为初始系统结构图', 15, weight='600', color=INK)
b += box(440, 254, 220, 48, '主控模块', color=INK, size=15, fill='#eef3f7')
for x, lbl, col in [(130, '输入控制模块', BLUE), (450, '变换控制模块', TEAL), (770, '输出控制模块', AMBER)]:
    b += line(550, 302, x + 100, 326, INK, marker='') + box(x, 326, 200, 48, lbl, color=col, size=14)
register('transform-analysis', '变换分析映射示意', '结构化设计', b, 1100, 404)

b = titlebar('面向数据流设计（二）：事务分析', '事务中心识别输入类型并分发到若干互斥处理路径中的一条')
b += box(55, 195, 190, 64, '接收分支\n（输入事务）', color=BLUE, size=15)
b += box(330, 190, 190, 74, '事务中心\n（分发判定）', color=AMBER, size=15)
b += line(245, 227, 330, 227, BLUE, width=2.2)
for y, lbl in [(105, '处理路径 A'), (195, '处理路径 B'), (285, '处理路径 C')]:
    b += path(f'M520,227 H600 V{y+32} H660', TEAL, width=2) + box(660, y, 240, 64, lbl, color=TEAL, size=15)
register('transaction-analysis', '事务分析映射示意', '结构化设计', b, 1100, 382)

b = titlebar('Jackson 结构图：3 种基本结构', '顺序（无符号）、选择（右上角标 °）、循环（右上角标 *）')
# 顺序
b += box(90, 100, 130, 44, 'A（顺序）', color=BLUE, size=14)
b += line(155, 144, 155, 175, marker='') + line(65, 175, 245, 175, marker='')
for x, lbl in [(35, 'B'), (125, 'C'), (215, 'D')]:
    b += line(x + 30, 175, x + 30, 198, marker='') + box(x, 198, 60, 48, lbl, 'sharp', BLUE, 15)
# 选择
b += box(485, 100, 130, 44, 'A（选择）', color=TEAL, size=14)
b += line(550, 144, 550, 175, marker='') + line(460, 175, 640, 175, marker='')
for x, lbl in [(430, 'B°'), (520, 'C°'), (610, 'D°')]:
    b += line(x + 30, 175, x + 30, 198, marker='') + box(x, 198, 60, 48, lbl, 'sharp', TEAL, 15)
# 循环
b += box(855, 100, 130, 44, 'A（循环）', color=AMBER, size=14)
b += line(920, 144, 920, 198, marker='') + box(870, 198, 100, 48, 'B*', 'sharp', AMBER, 16)
b += text(155, 286, '依次各出现 1 次', 13, color=GRAY) + text(550, 286, '按条件选其一', 13, color=GRAY) + text(920, 286, '重复 0 次或多次', 13, color=GRAY)
register('jackson-structure', 'Jackson 三种基本结构', 'Jackson图', b, 1100, 316)

flow(
    'db-design-5steps',
    '数据库设计的 5 个步骤（第 6 章 6.8）',
    ['1. 需求分析\n数据与约束', '2. 概念设计\nE-R 图模型', '3. 逻辑设计\n表/主外键/视图', '4. 物理设计\n索引/存储路径', '5. 验证设计\n建库运行验证'],
    sub='三层数据抽象：物理数据层（存储位串） · 概念数据层（全局逻辑） · 逻辑数据层（用户视图）',
    color=TEAL,
)

grid(
    'ui-ux-compare',
    'UX 设计 vs UI 设计本质区别（第 6 章 6.7.3）',
    [
        ('UX 用户体验设计（先）', '关注事物的工作方式与全流程体验\n是一个持续过程\n目标：可用、高效、相关、愉悦'),
        ('UI 用户界面设计（后）', '关注事物的外观、视觉与交互元素\n是具体可交付物（图标/配色/排版）\n目标：无需过多思考的直观界面'),
    ],
    cols=2, cell_h=126, accent=AMBER,
)

# 程序流程图 5 种控制结构（还原 Slide 110）
b = titlebar('程序流程图：5 种基本控制结构（# 核心 · 还原 Slide 110）', '注意 While（先判）与 Do-Until（后判：F 回边，T 退出）；多分支为级联菱形')
# 顺序
b += text(105, 102, '1. 顺序型', 14, weight='650', color=BLUE)
b += box(58, 122, 94, 38, 'A', 'sharp', BLUE, 14) + line(105, 160, 105, 198, BLUE) + box(58, 198, 94, 38, 'B', 'sharp', BLUE, 14) + line(105, 236, 105, 274, BLUE)
# 选择
b += text(310, 102, '2. 选择型', 14, weight='650', color=TEAL)
b += line(310, 114, 310, 128, INK) + box(262, 128, 96, 46, 'P?', 'decision', AMBER, 13)
b += path('M262,151 H228 V196', TEAL) + box(194, 196, 68, 34, 'A', 'sharp', TEAL, 13) + text(238, 144, 'F', 12, color=TEAL)
b += path('M358,151 H392 V196', RED) + box(358, 196, 68, 34, 'B', 'sharp', RED, 13) + text(382, 144, 'T', 12, color=RED)
b += path('M228,230 V256 H392 V230', INK, marker='') + line(310, 256, 310, 286, INK)
# 先判 WHILE
b += text(535, 102, '3. 先判循环 WHILE', 14, weight='650', color=PURPLE)
b += box(487, 122, 96, 46, 'P?', 'decision', AMBER, 13)
b += line(535, 168, 535, 196, PURPLE) + text(548, 186, 'T', 12, color=PURPLE)
b += box(495, 196, 80, 34, 'S', 'sharp', PURPLE, 13)
b += path('M495,213 H464 V145 H487', PURPLE) + path('M583,145 H608 V264 H535', RED) + text(596, 138, 'F', 12, color=RED)
# 后判 DO-UNTIL
b += text(735, 102, '4. 后判循环 DO-UNTIL', 14, weight='650', color=BLUE)
b += box(695, 124, 80, 34, 'S', 'sharp', BLUE, 13) + line(735, 158, 735, 184, BLUE)
b += box(687, 184, 96, 46, 'P?', 'decision', AMBER, 13)
b += path('M783,207 H808 V141 H775', BLUE) + text(796, 196, 'F', 12, color=BLUE)
b += line(735, 230, 735, 274, RED) + text(750, 256, 'T', 12, color=RED)
# 多分支 CASE（级联菱形）
b += text(955, 102, '5. 多分支选择型', 14, weight='650', color=TEAL)
for idx, (yy, lbl, act) in enumerate([(118, 'P=1?', 'A₁'), (178, 'P=2?', 'A₂'), (238, 'P=n?', 'Aₙ')]):
    b += box(858, yy, 82, 38, lbl, 'decision', AMBER, 11)
    b += line(940, yy + 19, 982, yy + 19, TEAL) + text(958, yy + 12, 'T', 11, color=TEAL)
    b += box(982, yy + 3, 56, 32, act, 'sharp', TEAL, 12)
    b += line(1038, yy + 19, 1062, yy + 19, INK, marker='')
    if idx < 2:
        b += line(899, yy + 38, 899, yy + 60, RED) + text(886, yy + 52, 'F', 10, color=RED)
b += path('M1062,137 V292 H899', INK, marker='') + line(899, 276, 899, 306, INK) + text(886, 290, 'F', 10, color=RED)
register('flowchart-5ctrl', '程序流程图 5 种基本控制结构', '程序流程图', b, 1100, 326)

# 课件 Slide 118-119 练习流程图
b = titlebar('程序流程图练习图解（还原第 6 章 Slides 118–119）', '两道课堂基础练习：均采用后判定循环结构')
# 左：0~9
b += text(270, 100, '练习 1：输出 0~9 的数', 16, weight='650', color=BLUE)
b += box(210, 118, 120, 36, 'start', 'terminal', AMBER, 14) + line(270, 154, 270, 174)
b += box(210, 174, 120, 36, 'X = 0', 'sharp', BLUE, 14) + line(270, 210, 270, 234)
b += box(190, 234, 160, 40, '输出 X 的值', 'io', TEAL, 14) + line(270, 274, 270, 294)
b += box(195, 294, 150, 36, 'X = X + 1', 'sharp', BLUE, 14) + line(270, 330, 270, 350)
b += box(205, 350, 130, 52, 'X < 10?', 'decision', AMBER, 14)
b += path('M205,376 H145 V224 H270', TEAL) + text(164, 364, 'Y', 13, color=TEAL, weight='650')
b += line(270, 402, 270, 428) + text(286, 418, 'N', 13, color=RED, weight='650')
b += box(210, 428, 120, 36, 'end', 'terminal', AMBER, 14)
# 右：5 数平均
b += text(810, 100, '练习 2：输入 5 个数计算平均值', 16, weight='650', color=BLUE)
b += box(750, 118, 120, 34, 'start', 'terminal', AMBER, 14) + line(810, 152, 810, 168)
b += box(720, 168, 180, 42, '个数=0; 和=0', 'sharp', BLUE, 13) + line(810, 210, 810, 228)
b += box(730, 228, 160, 36, '输入实数', 'io', TEAL, 13) + line(810, 264, 810, 280)
b += box(710, 280, 200, 44, '和=和+实数; 个数+1', 'sharp', BLUE, 13) + line(810, 324, 810, 340)
b += box(745, 340, 130, 48, '个数=5?', 'decision', AMBER, 13)
b += path('M745,364 H670 V219 H810', TEAL) + text(690, 352, 'N', 13, color=TEAL, weight='650')
b += line(810, 388, 810, 404) + text(826, 399, 'Y', 13, color=RED, weight='650')
b += box(735, 404, 150, 34, '平均=和/5; 印出', 'sharp', BLUE, 13) + line(810, 438, 810, 452)
b += box(750, 452, 120, 32, 'end', 'terminal', AMBER, 14)
register('flowchart-exercises', '程序流程图练习：0~9 与 5 数平均值', '程序流程图', b, 1100, 504)

# N-S 基本符号（6 种结构，完整还原 Slide 121，含调用外部子函数）
b = titlebar('盒图（N-S 图）6 种基本控制结构（# 核心 · 还原 Slide 121）', '完全取消箭头；注意 DO-WHILE 为左上 L 形，DO-UNTIL 为右下反 L 形（竖条在右）！')
# 行 1：(a) 顺序型
b += text(190, 104, '（1）顺序型', 15, weight='650', color=BLUE)
b += rect(75, 118, 230, 36, '#eef4fc', BLUE, 0) + text(190, 141, '第一个任务', 14)
b += rect(75, 154, 230, 36, '#eef4fc', BLUE, 0) + text(190, 177, '第二个任务', 14)
b += rect(75, 190, 230, 36, '#eef4fc', BLUE, 0) + text(190, 213, '第三个任务', 14)
# 行 1：(b) 选择型
b += text(550, 104, '（2）选择型（IF-THEN-ELSE）', 15, weight='650', color=TEAL)
b += rect(415, 118, 270, 44, '#fff8ea', AMBER, 0)
b += line(415, 118, 470, 162, AMBER, marker='') + line(685, 118, 630, 162, AMBER, marker='')
b += text(550, 144, '条件', 14, weight='650') + text(432, 154, 'F', 12, color=RED) + text(668, 154, 'T', 12, color=TEAL)
b += rect(415, 162, 135, 64, '#fff2ee', RED, 0) + text(482, 199, 'ELSE 部分', 14)
b += rect(550, 162, 135, 64, '#eef8f5', TEAL, 0) + text(617, 199, 'THEN 部分', 14)
# 行 1：(c) 多分支 CASE
b += text(910, 104, '（3）多分支 CASE', 15, weight='650', color=AMBER)
b += rect(765, 118, 290, 36, '#fff8ea', AMBER, 0)
b += line(765, 118, 795, 154, AMBER, marker='') + line(1055, 118, 1025, 154, AMBER, marker='')
b += text(910, 141, 'CASE 条件', 14, weight='650')
for i, (vk, bk) in enumerate([('值 1', 'CASE 1'), ('值 2', 'CASE 2'), ('…', '…'), ('值 n', 'CASE n')]):
    xx = 765 + i * 72.5
    b += rect(xx, 154, 72.5, 28, '#fefcf6', AMBER, 0) + text(xx + 36.2, 173, vk, 12)
    b += rect(xx, 182, 72.5, 44, '#eef8f5', TEAL, 0) + text(xx + 36.2, 209, bk, 12, width=8)
# 行 2：(d1) DO-WHILE（左上 L 形）
b += text(190, 266, '（4）先判定循环 DO-WHILE（左上 L）', 14, weight='650', color=PURPLE, width=30)
b += rect(75, 280, 230, 118, '#f3effa', PURPLE, 0) + rect(115, 322, 190, 76, 'white', PURPLE, 0)
b += text(190, 307, '循环条件', 14, color=PURPLE, weight='650') + text(210, 366, 'DO-WHILE 部分', 14)
# 行 2：(d2) DO-UNTIL（右下反 L 形）
b += text(550, 266, '（5）后判定循环 DO-UNTIL（右下反 L）', 14, weight='650', color=BLUE, width=30)
b += rect(435, 280, 230, 118, '#eef4fc', BLUE, 0) + rect(435, 280, 190, 76, 'white', BLUE, 0)
b += text(530, 323, 'DO-UNTIL 部分', 14) + text(550, 383, '循环条件', 14, color=BLUE, weight='650')
# 行 2：(e) 调用外部子函数 / 子程序
b += text(910, 266, '（6）调用外部子函数 / 子程序', 14, weight='650', color=RED)
b += rect(795, 280, 230, 118, '#fff7f5', RED, 0)
b += f'<ellipse cx="910" cy="339" rx="68" ry="30" fill="white" stroke="{RED}" stroke-width="1.9"/>'
b += text(910, 344, 'A（子函数）', 14, color=RED, weight='650', width=12)
register('ns-symbols', 'N-S 盒图 6 种基本控制结构', 'N-S图', b, 1100, 424, '完整还原第 6 章 Slide 121：含顺序、选择、多分支 CASE、DO-WHILE（左上 L）、DO-UNTIL（右下反 L）和调用外部子函数（框内椭圆）。')

# PAD 基本符号（还原 Slide 124，含单分支选择与锯齿多分支）
b = titlebar('PAD 图（问题分析图）基本控制结构（# 核心 · 还原 Slide 124）', '一条竖线代表一个层次；自最左竖线上端起，自上而下、自左向右执行')
# 行 1：顺序型
b += text(135, 102, '顺序型', 15, weight='650', color=BLUE)
b += line(65, 118, 65, 226, INK, marker='', width=2.4)
b += rect(65, 126, 130, 40, '#eef4fc', BLUE, 0) + text(130, 152, 'A', 15)
b += rect(65, 176, 130, 40, '#eef4fc', BLUE, 0) + text(130, 202, 'B', 15)
# 行 1：双分支选择型
b += text(485, 102, '双分支选择型（IF-THEN-ELSE）', 15, weight='650', color=TEAL)
b += line(365, 118, 365, 226, INK, marker='', width=2.4)
b += line(365, 138, 460, 138, INK, marker='') + line(365, 204, 460, 204, INK, marker='')
b += path('M460,138 L438,171 L460,204', TEAL, marker='', width=1.9) + text(415, 176, 'P', 15, weight='650')
b += line(460, 138, 495, 138, marker='') + rect(495, 120, 96, 36, 'white', TEAL, 0) + text(543, 144, 'A (T)', 13)
b += line(460, 204, 495, 204, marker='') + rect(495, 186, 96, 36, 'white', RED, 0) + text(543, 210, 'B (F)', 13)
# 行 1：单分支选择型
b += text(875, 102, '单分支选择型（IF-THEN）', 15, weight='650', color=TEAL)
b += line(765, 118, 765, 226, INK, marker='', width=2.4)
b += line(765, 138, 860, 138, INK, marker='') + line(765, 204, 860, 204, INK, marker='')
b += path('M860,138 L838,171 L860,204', TEAL, marker='', width=1.9) + text(815, 176, 'P', 15, weight='650')
b += line(860, 138, 895, 138, marker='') + rect(895, 120, 96, 36, 'white', TEAL, 0) + text(943, 144, 'A (T)', 13)
b += line(860, 204, 895, 204, marker='')
# 行 2：WHILE & UNTIL 循环
b += text(250, 260, '重复型（WHILE / UNTIL）', 15, weight='650', color=PURPLE)
b += line(65, 274, 65, 386, INK, marker='', width=2.4)
b += rect(65, 280, 140, 42, '#f3effa', PURPLE, 0) + line(182, 280, 182, 322, PURPLE, marker='') + text(123, 306, 'WHILE P', 14, color=PURPLE, weight='600')
b += line(205, 301, 240, 301, marker='') + rect(240, 280, 88, 42, 'white', PURPLE, 0) + text(284, 306, 'S', 15)
b += rect(65, 336, 140, 42, '#eef4fc', BLUE, 0) + line(182, 336, 182, 378, BLUE, marker='') + text(123, 362, 'UNTIL P', 14, color=BLUE, weight='600')
b += line(205, 357, 240, 357, marker='') + rect(240, 336, 88, 42, 'white', BLUE, 0) + text(284, 362, 'S', 15)
# 行 2：锯齿状多分支选择型
b += text(725, 260, '多分支选择型（锯齿状）', 15, weight='650', color=AMBER)
b += line(565, 274, 565, 396, INK, marker='', width=2.4)
b += text(600, 340, 'P', 16, weight='650')
b += path('M655,286 L622,306 L655,326 L622,346 L655,366 L622,380 L655,392', AMBER, marker='', width=2)
for yy, lb, act in [(286, '=1', 'A₁'), (326, '=2', 'A₂'), (392, '=n', 'Aₙ')]:
    b += line(565, yy, 685, yy, INK, marker='') + text(669, yy - 5, lb, 12, color=AMBER)
    b += rect(685, yy - 16, 86, 32, 'white', AMBER, 0) + text(728, yy + 5, act, 14)
b += text(728, 363, '⋮', 16, color=GRAY)
register('pad-symbols', 'PAD 图基本控制结构（含单分支与锯齿多分支）', 'PAD图', b, 1100, 418)

# ★ 核心：Slide 126 三图转换（1. 流程图）
b = titlebar('Slide 126 三图转换 ①：等价程序流程图', 'a; { b; if x1 then { f; if x4 then { i } do until x5 else { g; h } } else { call k } } do until x6; j;')
b += box(480, 82, 100, 34, 'a', 'sharp', BLUE, 15) + line(530, 116, 530, 136)
b += box(480, 136, 100, 34, 'b', 'sharp', BLUE, 15) + line(530, 170, 530, 190)
b += box(480, 190, 100, 44, 'x1?', 'decision', AMBER, 15)
# T -> f -> x4?
b += path('M480,212 H330 V248', TEAL) + text(395, 204, 'T', 13, color=TEAL, weight='650')
b += box(280, 248, 100, 34, 'f', 'sharp', TEAL, 15) + line(330, 282, 330, 300)
b += box(280, 300, 100, 42, 'x4?', 'decision', AMBER, 15)
# x4 T -> do i until x5
b += path('M280,321 H170 V356', PURPLE) + text(215, 313, 'T', 13, color=PURPLE, weight='650')
b += box(125, 356, 90, 34, 'i', 'sharp', PURPLE, 15) + line(170, 390, 170, 408)
b += box(120, 408, 100, 42, 'x5?', 'decision', AMBER, 14)
b += path('M120,429 H82 V344 H170', PURPLE) + text(96, 418, 'F', 12, color=PURPLE)
b += text(186, 466, 'T', 12, color=TEAL, weight='650')
# x4 F -> g -> h
b += path('M380,321 H460 V356', BLUE) + text(420, 313, 'F', 13, color=BLUE, weight='650')
b += box(415, 356, 90, 32, 'g', 'sharp', BLUE, 15) + line(460, 388, 460, 408)
b += box(415, 408, 90, 32, 'h', 'sharp', BLUE, 15)
# x1 F -> call k（标准已定义子程序框：双内竖线）
b += path('M580,212 H760 V290', RED) + text(680, 204, 'F', 13, color=RED, weight='650')
b += rect(700, 290, 120, 44, '#fff2ee', RED, 0) + line(712, 290, 712, 334, RED, marker='') + line(808, 290, 808, 334, RED, marker='') + text(760, 317, 'call k', 15, color=RED, weight='600')
# 无重叠汇合横线 -> 单条箭头进 x6?
b += path('M170,450 V476 H760 V334', INK, marker='') + line(460, 440, 460, 476, INK, marker='')
b += line(530, 476, 530, 496, INK) + box(475, 496, 110, 44, 'x6?', 'decision', AMBER, 15)
b += path('M475,518 H48 V126 H530', TEAL) + text(66, 506, 'F', 13, color=TEAL, weight='650')
b += line(585, 518, 860, 518, INK) + text(630, 506, 'T', 13, color=INK, weight='650')
b += box(860, 500, 100, 36, 'j', 'sharp', BLUE, 15)
register('trigraph-x1456-flow', 'Slide 126 三图转换 ①：程序流程图', '程序流程图', b, 1100, 560)

# ★ 核心：Slide 126 三图转换（2. N-S 盒图，严格还原原图：DO-UNTIL 为右下反 L 形）
b = titlebar('Slide 126 三图转换 ②：N-S 盒图（严格还原课件 Slide 126 原图）', '外层 Do-Until x6 与内层 Do-Until x5 均为右下反 L 形（循环体居左上，竖条在右，条件在下）')
x0, y0, W = 190, 92, 720
b += rect(x0, y0, W, 46, '#eef4fc', BLUE, 0) + text(x0 + W / 2, y0 + 29, 'a', 17, weight='600')
# Do-Until x6 外框（反 L 型在右和下！）
b += rect(x0, y0 + 46, W, 324, '#eef8f5', TEAL, 0)
ix, iw = x0, W - 46
b += rect(ix, y0 + 46, iw, 278, 'white', INK, 0)
b += text(x0 + W / 2, y0 + 353, 'Do-Until x6', 16, weight='650', color=TEAL)
# 循环体内 b
b += rect(ix, y0 + 46, iw, 42, '#eef4fc', BLUE, 0) + text(ix + iw / 2, y0 + 73, 'b', 17, weight='600')
# if x1
b += rect(ix, y0 + 88, iw, 48, '#fff8ea', AMBER, 0)
b += line(ix, y0 + 88, ix + iw / 2, y0 + 136, AMBER, marker='') + line(ix + iw, y0 + 88, ix + iw / 2, y0 + 136, AMBER, marker='')
b += text(ix + iw / 2, y0 + 111, 'x1', 16, weight='650') + text(ix + 24, y0 + 129, 'T', 13, color=TEAL) + text(ix + iw - 24, y0 + 129, 'F', 13, color=RED)
# T 分支 (f + if x4)
tw = int(iw * 0.62)
b += rect(ix, y0 + 136, tw, 40, '#eef4fc', BLUE, 0) + text(ix + tw / 2, y0 + 162, 'f', 17, weight='600')
b += rect(ix, y0 + 176, tw, 44, '#fff8ea', AMBER, 0)
b += line(ix, y0 + 176, ix + tw / 2, y0 + 220, AMBER, marker='') + line(ix + tw, y0 + 176, ix + tw / 2, y0 + 220, AMBER, marker='')
b += text(ix + tw / 2, y0 + 198, 'x4', 15, weight='650') + text(ix + 20, y0 + 214, 'T', 12, color=TEAL) + text(ix + tw - 20, y0 + 214, 'F', 12, color=RED)
# x4 T: Do-Until x5 { i }（右下反 L 形：i 在左上，竖条在右！）
hw = tw // 2
b += rect(ix, y0 + 220, hw, 104, '#f3effa', PURPLE, 0) + rect(ix, y0 + 220, hw - 36, 62, 'white', PURPLE, 0)
b += text(ix + (hw - 36) / 2, y0 + 257, 'i', 17, weight='600') + text(ix + hw / 2, y0 + 306, 'Do-Until x5', 14, color=PURPLE, weight='650')
# x4 F: g / h
b += rect(ix + hw, y0 + 220, tw - hw, 52, '#eef4fc', BLUE, 0) + text(ix + hw + (tw - hw) / 2, y0 + 252, 'g', 17, weight='600')
b += rect(ix + hw, y0 + 272, tw - hw, 52, '#eef4fc', BLUE, 0) + text(ix + hw + (tw - hw) / 2, y0 + 304, 'h', 17, weight='600')
# x1 F: call k（调用外部子函数：框内椭圆）
kx = ix + tw
kw = iw - tw
b += rect(kx, y0 + 136, kw, 188, '#fff2ee', RED, 0)
b += f'<ellipse cx="{kx + kw / 2}" cy="{y0 + 230}" rx="64" ry="42" fill="white" stroke="{RED}" stroke-width="1.9"/>'
b += text(kx + kw / 2, y0 + 228, 'k\n(调用外部子函数)', 13, color=RED, weight='600', width=14)
# j
b += rect(x0, y0 + 370, W, 46, '#eef4fc', BLUE, 0) + text(x0 + W / 2, y0 + 399, 'j', 17, weight='600')
register('trigraph-x1456-ns', 'Slide 126 三图转换 ②：N-S 盒图', 'N-S图', b, 1100, 536)

# ★ 核心：Slide 126 三图转换（3. PAD 图，还原原图）
b = titlebar('Slide 126 三图转换 ③：PAD 图（还原课件原图）', '最左竖线串接 a → Until x6 → j；每向右展开一条竖线代表更深一层嵌套')
# 层次 1 竖线
b += line(62, 102, 62, 412, INK, marker='', width=2.5)
b += rect(62, 114, 130, 48, '#eef4fc', BLUE, 0) + text(127, 144, 'a', 17, weight='600')
b += rect(62, 224, 150, 52, '#eef8f5', TEAL, 0) + line(194, 224, 194, 276, TEAL, marker='') + text(128, 256, 'Until x6', 15, weight='650', color=TEAL)
b += rect(62, 344, 130, 48, '#eef4fc', BLUE, 0) + text(127, 374, 'j', 17, weight='600')
# 层次 2 竖线（Until x6 右侧）
b += line(212, 250, 260, 250, INK, marker='', width=2)
b += line(260, 144, 260, 314, INK, marker='', width=2.2)
b += rect(260, 144, 120, 46, '#eef4fc', BLUE, 0) + text(320, 173, 'b', 17, weight='600')
b += path('M260,262 H376 L350,288 L376,314 H260 Z', AMBER, marker='', fill='#fff8ea', width=1.8) + text(312, 294, 'x1', 16, weight='650')
# 层次 3（x1 T -> f + x4; x1 F -> k）
b += line(376, 262, 440, 262, INK, marker='', width=2)
b += line(440, 144, 440, 292, INK, marker='', width=2.2)
b += rect(440, 144, 120, 46, '#eef4fc', BLUE, 0) + text(500, 173, 'f', 17, weight='600')
b += path('M440,228 H558 L532,260 L558,292 H440 Z', AMBER, marker='', fill='#fff8ea', width=1.8) + text(492, 266, 'x4', 16, weight='650')
b += line(376, 314, 440, 314, INK, marker='', width=2)
b += rect(440, 304, 120, 46, '#fff2ee', RED, 0) + text(500, 333, 'k', 17, weight='600', color=RED)
# 层次 4（x4 T -> Until x5 -> i; x4 F -> g, h）
b += line(558, 228, 636, 228, INK, marker='', width=2)
b += rect(636, 176, 150, 52, '#f3effa', PURPLE, 0) + line(768, 176, 768, 228, PURPLE, marker='') + text(702, 208, 'Until x5', 15, weight='650', color=PURPLE)
b += line(786, 202, 845, 202, INK, marker='', width=2)
b += rect(845, 176, 130, 52, '#f3effa', PURPLE, 0) + text(910, 208, 'i', 17, weight='600')
b += line(558, 292, 636, 292, INK, marker='', width=2)
b += line(636, 272, 636, 384, INK, marker='', width=2.2)
b += rect(636, 272, 130, 46, '#eef4fc', BLUE, 0) + text(701, 301, 'g', 17, weight='600')
b += rect(636, 338, 130, 46, '#eef4fc', BLUE, 0) + text(701, 367, 'h', 17, weight='600')
register('trigraph-x1456-pad', 'Slide 126 三图转换 ③：PAD 图', 'PAD图', b, 1100, 444)
