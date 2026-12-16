"""原生矢量教学图。运行 tools/build.py 生成到 assets/course.js。"""
from html import escape as E
import math,re
FIGURES={}
BLUE='#315e9f';TEAL='#167b75';RED='#b84b42';INK='#243449';GRAY='#6d7d8c'
def wrap(s,n=13):
    out=[]
    for part in str(s).split('\n'):
        line='';units=0
        for token in re.findall(r'[A-Za-z0-9_.:/()]+|.',part):
            u=sum(1 if ord(ch)>255 else .55 for ch in token)
            if u>n:
                for ch in token:
                    cu=1 if ord(ch)>255 else .55
                    if units+cu>n and line:out.append(line);line='';units=0
                    line+=ch;units+=cu
            else:
                if units+u>n and line:out.append(line);line='';units=0
                line+=token;units+=u
        out.append(line)
    return out
def text(x,y,s,size=17,anchor='middle',color=INK,width=14,weight='400',underline=False):
    lines=wrap(s,width)
    return '<text x="%s" y="%s" text-anchor="%s" font-size="%s" font-weight="%s" fill="%s"%s>'%(x,y,anchor,size,weight,color,' text-decoration="underline"' if underline else '')+''.join('<tspan x="%s" dy="%s">%s</tspan>'%(x,0 if i==0 else size*1.45,E(line)) for i,line in enumerate(lines))+'</text>'
def line(x1,y1,x2,y2,color=BLUE,dash=False,marker='arrow',width=2):
    return f'<path d="M{x1},{y1} L{x2},{y2}" fill="none" stroke="{color}" stroke-width="{width}"'+(' stroke-dasharray="7 5"' if dash else '')+(f' marker-end="url(#{marker})"' if marker else '')+'/>'
def path(d,color=BLUE,dash=False,marker='arrow',width=2):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"'+(' stroke-dasharray="7 5"' if dash else '')+(f' marker-end="url(#{marker})"' if marker else '')+'/>'
def rect(x,y,w,h,fill='#eef4fc',stroke=BLUE,rx=9):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="1.7"/>'
def box(x,y,w,h,label,kind='process',color=BLUE):
    fill='#eef4fc' if color==BLUE else ('#fff2ee' if color==RED else '#eef8f5')
    if kind=='dfd':
        number,detail=label.split('\n',1)
        return rect(x,y,w,h,fill,color,9)+line(x,y+29,x+w,y+29,color,marker='')+text(x+w/2,y+21,number,16)+text(x+w/2,y+29+(h-29)/2+6,detail,17,width=int(w/18)-1)
    if kind=='decision':
        shape=f'<polygon points="{x+w/2},{y} {x+w},{y+h/2} {x+w/2},{y+h} {x},{y+h/2}" fill="#fff7e8" stroke="{color}" stroke-width="1.8"/>'
    elif kind=='store':
        shape=path(f'M{x+w},{y} H{x} V{y+h} H{x+w}',color,marker='')+line(x+20,y,x+20,y+h,color,marker='')
    elif kind=='io':shape=f'<polygon points="{x+18},{y} {x+w},{y} {x+w-18},{y+h} {x},{y+h}" fill="#eef8f5" stroke="{color}" stroke-width="1.8"/>'
    elif kind=='package':shape=rect(x,y+18,w,h-18,fill,color,0)+rect(x,y,65,18,fill,color,0)
    elif kind=='component':shape=rect(x,y,w,h,fill,color,0)+rect(x+w-28,y+10,13,21,'white',color,0)+rect(x+w-33,y+13,8,5,'white',color,0)+rect(x+w-33,y+23,8,5,'white',color,0)
    else:shape=rect(x,y,w,h,fill,color,0 if kind in ['external','class'] else (h/2 if kind=='terminal' else 9))
    lines=wrap(label,max(6,w/18-.8));return shape+text(x+w/2,y+h/2-(len(lines)-1)*12+6,'\n'.join(lines),width=100)
def actor(x,y,label):
    return f'<circle cx="{x}" cy="{y}" r="13" fill="white" stroke="{INK}" stroke-width="2"/>'+path(f'M{x},{y+13} V{y+52} M{x-25},{y+29} H{x+25} M{x},{y+52} L{x-23},{y+78} M{x},{y+52} L{x+23},{y+78}',INK,marker='')+text(x,y+104,label)
def dot(x,y,final=False):return f'<circle cx="{x}" cy="{y}" r="{13 if final else 8}" fill="{INK if not final else "white"}" stroke="{INK}" stroke-width="2"/>'+(f'<circle cx="{x}" cy="{y}" r="8" fill="{INK}"/>' if final else '')
def titlebar(t,sub=''):
    return text(30,34,t,21,'start',width=65,weight='650')+(text(30,64,sub,15,'start',GRAY,width=80) if sub else '')
def register(k,title,kind,body,w=1100,h=420,caption=''):
    defs='<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M1 1 L9 5 L1 9" fill="none" stroke="context-stroke" stroke-width="1.5"/></marker><marker id="solid" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="context-stroke"/></marker><marker id="triangle" viewBox="0 0 12 12" refX="11" refY="6" markerWidth="14" markerHeight="14" orient="auto"><path d="M1 1 L11 6 L1 11 Z" fill="white" stroke="context-stroke"/></marker><marker id="extension" viewBox="0 0 12 12" refX="11" refY="6" markerWidth="14" markerHeight="14" orient="auto"><path d="M1 1 L11 6 L1 11 Z" fill="context-stroke"/></marker></defs>'
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{E(title)}"><title>{E(title)}</title><desc>{E(caption or title)}</desc>{defs}<rect width="{w}" height="{h}" fill="#fbfcfe"/>'+body+'</svg>'
    for name in ['arrow','solid','triangle','extension']:svg=svg.replace('id="'+name+'"','id="'+k+'-'+name+'"').replace('url(#'+name+')','url(#'+k+'-'+name+')')
    FIGURES[k]=dict(title=title,kind=kind,svg=svg,caption=caption or '教学例图。结合本节规则与图例阅读；所有数值与场景均为明确给定的示例。')
def flow(k,title,labels,caption='',edge_labels=None):
    n=len(labels);w=max(1000,n*177+40);body=titlebar(title,'工程流程示意 · 箭头表示活动衔接，具体反馈条件见正文')
    for i,s in enumerate(labels):
        x=30+i*177;body+=box(x,115,145,86,s)
        if i<n-1:
            body+=line(x+145,158,x+177,158)
            if edge_labels:body+=text(x+160,108,edge_labels[i],14,width=5)
    loops={'lifecycle-loop','agile-feedback','scrum-cycle','requirements-review','consistency-loop','construction-feedback','review-refactor','improvement-cycle','incident-flow'}
    if k in loops:
        body+=path(f'M{30+(n-1)*177+72},201 V250 H102 V201',TEAL,True)+text(w/2,282,'基于结果检视并调整下一轮',15,color=TEAL,width=40)
    register(k,title,'工程流程示意',body,w,315 if k in loops else 255,caption)
def tree(k,title,root,children,caption=''):
    n=len(children);w=max(1000,n*205+40);cx=w/2;b=titlebar(title,'分类或包含关系 · 连线不表示执行顺序')+box(cx-110,95,220,65,root)
    b+=line(cx,160,cx,195,marker='')+line(130,195,30+(n-1)*205+100,195,marker='')
    for i,s in enumerate(children):
        x=30+i*205;b+=line(x+100,195,x+100,225,marker='')+box(x,225,200,95,s)
    register(k,title,'分类／层次图',b,w,365,caption)
def grid(k,title,cells,caption='',cols=3):
    w=1100;rows=math.ceil(len(cells)/cols);b=titlebar(title,'并列视角 · 每个区域说明一个职责或约束')
    gap=22;cw=(1040-gap*(cols-1))/cols
    for i,(head,detail) in enumerate(cells):
        x=30+(i%cols)*(cw+gap);y=95+(i//cols)*155;b+=rect(x,y,cw,135,'white','#cbd7e3')+text(x+18,y+29,head,18,'start',TEAL,width=int(cw/19),weight='650')+text(x+18,y+62,detail,16,'start',width=int(cw/17)-1)
    register(k,title,'对照示意',b,w,110+rows*155,caption)

# 工程、过程与需求：不同信息形态分别使用分类、时间、流程和矩阵。
tree('engineering-map','软件工程约束之间的平衡','用户与社会价值',['质量：正确与适用','成本：投入与运行','进度：时间与依赖','风险：未知与损失'])
grid('case-boundary','校园借阅案例的边界',[('读者','预约、取消、查询自己的记录'),('管理员','办理借还，维护书目和副本'),('核心数据','Reader / BookTitle / Copy / Loan / Reservation'),('固定规则','有效借阅少于5本，借期14自然日'),('一致性','同一副本至多一条有效借阅'),('不包含','罚款支付、馆际互借')])
flow('lifecycle-loop','生命周期与持续反馈',['立项与范围','需求与验收','设计与实现','验证与交付','运行与演化'],caption='这些活动可以迭代与重叠。运行反馈可触发新的需求、设计与验证，不是单向完成一次。')
b=titlebar('瀑布模型：阶段产物与变更反馈','阶段衔接为主；修改需评估并回到相关阶段')
for i,s in enumerate(['需求','设计','实现','测试','交付']):
    x=65+i*180;y=95+i*65;b+=box(x,y,155,55,s)
    if i<4:b+=path(f'M{x+155},{y+28} H{x+172} V{y+93} H{x+180}')
b+=path('M890,411 V470 H95 V150',TEAL,True)+text(465,461,'经评估的变更反馈',16,color=TEAL,width=30)
register('waterfall','瀑布模型及反馈','过程模型',b,1100,505)
b=titlebar('增量交付与迭代修正','横向时间推进；每个增量仍包含需求、设计、实现及验证')
for i,(label,sub) in enumerate([('增量1','借阅与归还'),('增量2','预约与取消'),('增量3','通知与报表')]):
    x=55+i*345;b+=rect(x,110,300,155,'#eef4fc',BLUE)+text(x+150,148,label,20,weight='650')+text(x+150,184,sub)+text(x+150,226,'验证后交付',16,color=TEAL)
    if i<2:b+=line(x+300,185,x+345,185)
    b+=path(f'M{x+260},285 H{x+45} V260',TEAL,True)+text(x+150,309,'基于反馈修正',15,color=TEAL)
register('incremental','增量与迭代的两个维度','过程模型',b,1100,350)
b=titlebar('螺旋模型：每轮都先关注风险','四象限分别表示目标、风险、开发验证与下轮计划；半径仅为示意')
cx=550;cy=315;b+=line(95,cy,1005,cy,GRAY,marker='')+line(cx,90,cx,535,GRAY,marker='')
points=[]
for i in range(501):
    a=-math.pi/2+i/500*math.pi*6;r=20+i/500*175;points.append((cx+r*1.9*math.cos(a),cy+r*math.sin(a)))
b+=path('M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y in points),TEAL,marker='arrow',width=3)
for x,y,t in [(275,115,'确定目标、方案与约束'),(810,115,'评估方案、识别并降低风险'),(810,520,'开发与验证本轮产物'),(275,520,'评审并规划下一轮')]:b+=text(x,y,t,17,width=23)
register('spiral','风险驱动的螺旋模型','过程模型',b,1100,570)
b=titlebar('统一过程：阶段与工作流不是同一维度','下方色带表示示意工作强度，不代表标准量化配比')
for i,s in enumerate(['初始','细化','构建','移交']):b+=box(220+i*205,95,190,55,s)
for j,(s,vals) in enumerate([('需求',[.9,.8,.4,.15]),('分析设计',[.3,1,.7,.2]),('实现',[.1,.4,1,.5]),('测试',[.1,.4,.8,1])]):
    y=185+j*65;b+=text(35,y+22,s,17,'start')
    for i,v in enumerate(vals):b+=f'<rect x="{220+i*205}" y="{y}" width="190" height="42" rx="5" fill="{TEAL}" opacity="{v}"/>'
register('rup','统一过程阶段与工作流','过程示意',b,1100,480)
flow('agile-feedback','价值驱动的反馈循环',['选择用户价值','形成可用增量','观察真实使用','检视并调整'],caption='循环不是无计划返工：目标、完成定义和验证证据共同支撑适应。')
flow('scrum-cycle','Scrum一个Sprint的工作节奏',['Sprint计划','执行与每日检视','形成合格增量','Sprint评审','回顾并改进'],caption='所有活动位于一个月或更短的Sprint内；Product Backlog持续细化。评审不是发布门，增量可在Sprint内提前交付。')
grid('kanban','看板与在制品限制',[('待办','明确优先级与进入条件'),('进行中：WIP≤2','例：实现借阅、校验预约'),('验证中：WIP≤1','例：并发竞争检查'),('完成','达到显式完成策略')],cols=4)
grid('knowledge-domains','课程主线与专业知识背景',[('产品生命周期','需求、设计、构造、测试、维护'),('工程保障','质量、配置、安全、运行'),('组织与决策','管理、过程、经济、专业实践'),('基础能力','计算、数学、工程基础；另需持续学习')],cols=2)
flow('feasibility-options','从问题到立项决定',['定义问题和目标','列出备选方案','多维证据评估','比较收益与风险','决定并记录条件'])
b=titlebar('净现金流及折现结果','单位：万元；各期流入发生于年末；年折现率10%')+line(110,270,1000,270,GRAY,marker='')
for i,(v,t) in enumerate([(-10,'期初'),(5,'第1年'),(5,'第2年'),(5,'第3年')]):
    x=180+i*225;yy=270-v*11;b+=line(x,270,x,yy,TEAL if v>0 else RED,marker='arrow',width=4)+text(x,yy-15 if v>0 else yy+30,str(v),20)+text(x-60 if i==0 else x,310,t,17)
b+=text(560,440,'NPV ≈ 2.4343万元；不折现回收期=2年',19,width=45)
register('cash-flow','现金流时间轴','现金流图',b,1100,485)
tree('requirement-levels','从业务目标细化为软件承诺','减少办理等待与差错',['用户目标：便捷借还','功能：提交借阅','质量：性能与一致性','约束：身份接口'])
flow('elicitation-flow','需求获取与确认',['识别相关者','收集多种证据','整理场景与规则','处理冲突与未知','回访确认'])
b=titlebar('价值—成本矩阵','用于讨论，不将主观评分冒充精确经济结论')+rect(190,110,720,350,'white','#cbd7e3',0)+line(550,110,550,460,GRAY,marker='')+line(190,285,910,285,GRAY,marker='')
for x,y,s in [(370,195,'高价值／低成本\n优先候选'),(730,195,'高价值／高成本\n拆分与验证'),(370,375,'低价值／低成本\n酌情安排'),(730,375,'低价值／高成本\n重新论证')]:b+=text(x,y,s,19,width=15)
b+=text(550,500,'实现成本：低 → 高',17)+text(105,280,'价值高\n↑\n价值低',17,width=6)
register('priority-matrix','需求优先级讨论矩阵','决策矩阵',b,1100,540)
grid('requirement-template','R-BOR完整需求的六个面',[('触发','管理员扫描读者与副本'),('前置','读者有效、少于5本、副本可借'),('行为','同一事务创建借阅并更新副本'),('成功','返回借阅编号与到期日'),('失败','说明原因；业务状态不变'),('验证','正常、上限、竞争与重试')])
flow('usecase-flow','UC-BOR的基本成功场景',['识别读者','识别副本','检查规则','提交事务','返回借阅结果'])
flow('requirements-review','需求基线前后的闭环',['发现与分析','规格与模型','评审和确认','批准基线','受控变更'])
flow('trace-chain','需求与下游证据的追踪',['R-BOR规则','DFD／用例','接口与事务','实现与制品','测试和运行证据'])
grid('model-views','同一系统的四种分析视角',[('功能','DFD：输入怎样加工成输出'),('数据','ER：实体、联系及基数'),('动态','状态机：对象响应事件'),('定义','数据字典：名称与约束')],cols=2)
flow('dictionary-structure','数据结构的逐层定义',['借阅申请','读者编号＋副本条码','数据项类型与范围','校验与错误结果'])
flow('consistency-loop','从规则出发核对模型',['需求及术语','功能与数据','对象与交互','状态与异常','验证证据'])

# DFD：Gane–Sarson风格。重复显示的存储仍使用同一D编号。
b=titlebar('上下文图：系统边界与数据交换','读者只管理自己的预约；管理员办理借阅、归还。此图不展开内部存储。')
b+=box(50,110,180,95,'管理员','external')+box(50,325,180,95,'读者','external')+box(710,170,290,180,'P0\n校园借阅与预约系统','dfd')
for d,label,x,y in [('M230,130 H600 V215 H710','借阅申请',465,118),('M230,180 H540 V245 H710','归还登记',490,202),('M710,275 H420 V225 H140 V205','借阅结果／归还结果',415,263),('M230,347 H510 V315 H710','预约／取消申请',470,335),('M710,345 H600 V450 H140 V420','预约结果',450,443)]:b+=path(d)+text(x,y,label,16,width=22)
register('dfd-context','借阅系统上下文DFD','DFD',b,1100,500,'复合边界流可由字典拆分：管理员结果=借阅结果或归还结果，读者申请=预约申请或取消申请。箭头表示数据，非时间顺序。')
b=titlebar('第一层分解：三个加工与四类存储','右侧同编号存储为重复显示，用于减少交叉；加工编号不表示执行顺序。')
for y,role,pid,label,inp,out,stores in [
 (160,'管理员','P1','办理借阅','借阅申请','借阅结果',[('D1 读者','读者信息',None),('D2 馆藏','馆藏信息','馆藏更新'),('D3 借阅','借阅信息','借阅记录')]),
 (480,'管理员','P2','登记归还','归还登记','归还结果',[('D2 馆藏（重复）','馆藏信息','馆藏更新'),('D3 借阅（重复）','借阅信息','归还更新'),('D4 预约','预约信息',None)]),
 (800,'读者','P3','管理预约','预约／取消申请','预约结果',[('D4 预约（重复）','预约信息','预约更新')])]:
    b+=box(30,y,170,90,role,'external')+box(470,y,230,90,pid+'\n'+label,'dfd')
    b+=line(200,y+25,470,y+25)+text(330,y+13,inp,16,width=18)+line(470,y+65,200,y+65)+text(330,y+95,out,16,width=18)
    for j,(st,read,write) in enumerate(stores):
        sy=y-65+j*105;b+=box(1080,sy,235,64,st,'store')
        starty=y+12+j*26;b+=path(f'M1080,{sy+18} H{830+j*60} V{starty} H700')+text(958,sy+8,read,15,width=13)
        if write:b+=path(f'M700,{starty+13} H{795+j*60} V{sy+51} H1080',TEAL)+text(955,sy+86,write,15,color=TEAL,width=15)
register('dfd-level1','第一层DFD：借阅、归还、预约','DFD',b,1380,1030,'蓝线为读取或请求，绿线为写入。存储D2、D3、D4的重复图元均表示同一个逻辑存储。')
b=titlebar('P1子图：借阅加工的分解','父边界：借阅申请、借阅结果；读取D1/D2/D3，写入D2/D3。')
for x,lab in [(85,'P1.1\n检查资格'),(445,'P1.2\n检查副本'),(805,'P1.3\n提交借阅')]:b+=box(x,260,235,95,lab,'dfd')
for x,lab in [(85,'D1 读者'),(445,'D2 馆藏'),(805,'D3 借阅')]:b+=box(x,95,235,65,lab,'store')
b+=line(35,305,85,305)+text(145,225,'借阅申请',16,width=15)
b+=line(320,290,445,290)+text(383,274,'资格结论及申请',15,width=11)
b+=line(680,290,805,290)+text(742,274,'副本结论及申请',15,width=11)
b+=line(202,160,202,260)+text(130,200,'读者信息',15,width=8)
b+=line(562,160,562,260)+text(630,200,'馆藏信息',15,width=8)
b+=path('M922,160 V190 H350 V275 H320')+text(430,181,'借阅信息',15,width=10)
b+=path('M885,260 V220 H600 V160',TEAL)+text(755,208,'馆藏更新',15,color=TEAL,width=10)
b+=line(975,260,975,160,TEAL)+text(1040,219,'借阅记录',15,color=TEAL,width=8)
b+=path('M202,355 V440 H1090')+path('M562,355 V440 H1090')+path('M922,355 V440 H1090')+text(610,477,'借阅结果：成功或拒绝原因（校验失败的申请不产生写入）',16,width=55)
register('dfd-child','P1办理借阅的子DFD','DFD',b,1160,520,'跨边界数据内容与父P1一致。此图说明数据变换；事务及校验的控制语义见加工说明与顺序图。')
b=titlebar('首个失败原因的判定树','三个布尔条件按读者、数量、副本顺序判断；覆盖8种组合。')
for x,y,t in [(60,230,'读者有效？'),(400,170,'数量<5？'),(740,110,'副本可借？')]:b+=box(x,y,160,90,t,'decision')
for x,y,t in [(70,415,'拒绝：读者无效'),(410,415,'拒绝：达到上限'),(740,415,'拒绝：副本不可借'),(1010,110,'提交成功')]:b+=box(x,y,185,75,t,color=TEAL)
b+=path('M220,275 H310 V215 H400')+text(310,195,'是',16)+path('M140,320 V415')+text(157,375,'否',16)
b+=path('M560,215 H650 V155 H740')+text(650,135,'是',16)+path('M480,260 V415')+text(500,350,'否',16)
b+=line(900,155,1010,155)+text(955,139,'是',16)+path('M820,200 V415')+text(840,315,'否',16)
register('decision-tree','借阅规则判定树','判定树',b,1240,540)

# ER图与关系模型：乌鸦脚明确最小/最大基数。
def crow(x,y,direction='left',minimum=0,maximum='many'):
    # 从实体边界往关系内部的方向；组合圆、竖线、叉脚。
    s=1 if direction=='right' else -1;b=''
    if maximum=='many':b+=line(x,y-10,x+s*16,y,INK,marker='')+line(x,y+10,x+s*16,y,INK,marker='')
    else:b+=line(x+s*9,y-10,x+s*9,y+10,INK,marker='')
    xx=x+s*24
    if minimum==0:b+=f'<circle cx="{xx}" cy="{y}" r="5.5" fill="#fbfcfe" stroke="{INK}" stroke-width="1.6"/>'
    else:b+=line(xx,y-10,xx,y+10,INK,marker='')
    return b
b=titlebar('ER：读者、书目、副本与业务记录','Crow’s Foot：○=0，|=1，叉脚=多；标记靠近其所限定的实体端。')
for x,y,w,h,t in [(40,145,210,85,'Reader\nreaderId'),(430,145,235,85,'Loan\nloanId'),(870,145,220,85,'Copy\ncopyId'),(870,435,220,85,'BookTitle\ntitleId'),(430,435,235,85,'Reservation\nreservationId')]:b+=box(x,y,w,h,t,'class')
b+=line(250,187,430,187,INK,marker='')+crow(250,187,'right',1,1)+crow(430,187,'left',0)+text(340,166,'借阅历史',16,width=12)
b+=line(665,187,870,187,INK,marker='')+crow(665,187,'right',0)+crow(870,187,'left',1,1)
b+=path('M145,230 V477 H430',INK,marker='')+crow(430,477,'left',0)+line(135,245,155,245,INK,marker='')+line(135,252,155,252,INK,marker='')+text(240,458,'读者的预约',16,width=12)
b+=line(665,477,870,477,INK,marker='')+crow(665,477,'right',0)+crow(870,477,'left',1,1)+text(767,456,'预约的书目',16,width=12)
b+=line(980,230,980,435,INK,marker='')+path('M970,235 L980,250 L990,235',INK,marker='')+f'<circle cx="980" cy="263" r="5.5" fill="white" stroke="{INK}"/>'+line(970,415,990,415,INK,marker='')+line(970,425,990,425,INK,marker='')+text(1065,335,'归属',16,width=5)
b+=text(560,585,'每条Loan连接1位读者、1个副本；每条Reservation连接1位读者、1个书目。',17,width=70)
register('er-crow','校园借阅ER图（Crow’s Foot）','ER图',b,1150,630,'一个书目0..*副本；一个副本1书目；历史借阅0..*。当前有效借阅唯一性另由业务不变量约束。')
b=titlebar('Chen记法：书目与副本','矩形=实体，菱形=联系，椭圆=属性；主键属性名下划线。')
b+=box(130,255,210,75,'书目','external')+box(760,255,210,75,'副本','external')
b+=f'<polygon points="550,240 640,292 550,345 460,292" fill="#eef8f5" stroke="{TEAL}" stroke-width="2"/>'+text(550,299,'拥有')
b+=line(340,292,460,292,INK,marker='')+line(640,292,760,292,INK,marker='')+text(388,277,'1')+text(703,277,'N（可为0）',16,width=9)
for x,y,t,under in [(150,120,'书目编号',True),(350,120,'书名',False),(800,120,'副本条码',True),(1000,120,'状态',False)]:
    b+=f'<ellipse cx="{x}" cy="{y}" rx="83" ry="36" fill="white" stroke="{BLUE}" stroke-width="1.7"/>'+text(x,y+5,t,17,underline=under)
    ex=235 if x<500 else 865;b+=line(x,y+36,ex,255,INK,marker='')
register('er-chen','Chen ER记法的完成样例','ER图',b,1120,410)
grid('relational-schema','关系模式与约束',[('Reader','PK readerId；status'),('BookTitle','PK titleId；isbn；name'),('Copy','PK copyId；FK titleId；status'),('Loan','PK loanId；FK readerId、copyId；日期'),('Reservation','PK reservationId；FK readerId、titleId；status'),('业务不变量','同一副本≤1条有效借阅；不是历史外键全表唯一')])
tree('normalization','消除传递依赖的分解','Loan大宽表：含读者名、书名',['Loan：loanId→读者/副本','Reader：readerId→姓名','Copy：copyId→titleId','BookTitle：titleId→书名'],caption='给定依赖下，逐步按决定因素分解；每步都需检查无损连接与依赖保持，不能仅凭图形证明。')

# 对象分析与UML图族。
grid('crc','CRC职责讨论卡',[('Loan','知道借出、到期和归还；协作Reader、Copy'),('BorrowService','协调资格和事务；协作Policy、Repository'),('Reservation','知道预约归属和状态；协作Reader、BookTitle')])
b=titlebar('UML十四种图的分类','交互图属于行为图；结构7种＋行为7种，共14种。')+box(550,95,250,65,'UML图')
b+=box(45,240,450,175,'结构图7种\n类、对象、包、组件\n复合结构、部署、轮廓')+box(800,240,300,65,'行为图7种')
b+=path('M675,160 V200 H270 V240',marker='')+path('M675,200 H950 V240',marker='')
b+=box(590,435,285,135,'其他行为图3种\n用例、活动、状态机')+box(950,435,285,135,'交互图4种\n顺序、通信\n交互概览、定时')+path('M950,305 V375 H732 V435',marker='')+path('M950,375 H1092 V435',marker='')
register('uml-taxonomy','UML十四种图的正确分类','UML分类图',b,1280,620)
b=titlebar('用例图：参与者与目标','include指向被包含用例；extend指向被扩展的基础用例。')+rect(270,90,740,540,'white','#b9c9d9',0)+text(290,120,'校园借阅与预约系统',18,'start',width=30)
b+=actor(115,160,'管理员')+actor(115,465,'读者')
def ellipse(x,y,label,w=120):return f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="38" fill="#eef4fc" stroke="{BLUE}" stroke-width="1.7"/>'+text(x,y+5,label,17,width=12)
for x,y,t in [(450,205,'办理借阅'),(825,205,'检查借阅资格'),(450,365,'登记归还'),(825,365,'发送预约提醒'),(450,535,'管理预约')]:b+=ellipse(x,y,t)
b+=line(140,200,330,205,INK,marker='')+path('M140,200 H240 V365 H330',INK,marker='')+line(140,505,330,535,INK,marker='')
b+=line(570,205,705,205,dash=True)+text(635,180,'«include»',16,width=12)
b+=line(705,365,570,365,dash=True)+text(637,338,'«extend»',16,width=12)+text(825,437,'[有有效预约]\n扩展点：归还后通知',15,width=16)
register('uml-usecase','借阅系统用例图','UML用例图',b,1100,675)
def classbox(x,y,w,name,attrs,ops=(),stereo=''):
    h=54+len(attrs)*27+(28+len(ops)*27 if ops else 0)+(28 if stereo else 0);b=rect(x,y,w,h,'white',BLUE,0)+text(x+w/2,y+24,(stereo+'\n' if stereo else '')+name,18,weight='600',width=int(w/18))
    base=y+(76 if stereo else 48);b+=line(x,base,x+w,base,BLUE,marker='')
    for i,a in enumerate(attrs):b+=text(x+12,base+25+i*27,a,16,'start',width=int(w/16)-1)
    if ops:
        base+=len(attrs)*27+7;b+=line(x,base,x+w,base,BLUE,marker='')
        for i,a in enumerate(ops):b+=text(x+12,base+25+i*27,a,16,'start',width=int(w/16)-1)
    return b
b=titlebar('分析类图：领域对象及多重性','普通关联表达历史关系；不随意把书目与副本画成组合。')
b+=classbox(35,115,220,'Reader',['readerId','status'])+classbox(455,115,230,'Loan',['loanId','borrowedOn','dueOn','returnedOn'])+classbox(915,115,225,'Copy',['copyId','status'])
b+=classbox(455,455,230,'Reservation',['reservationId','status'])+classbox(915,455,225,'BookTitle',['titleId','name'])
for x1,y1,x2,y2,a1,a2 in [(255,170,455,170,'1','0..*'),(685,170,915,170,'0..*','1'),(685,510,915,510,'0..*','1')]:b+=line(x1,y1,x2,y2,INK,marker='')+text(x1+25,y1-15,a1,16)+text(x2-30,y2-15,a2,16)
b+=path('M145,217 V510 H455',INK,marker='')+text(166,246,'1',16)+text(413,495,'0..*',16)
b+=line(1027,217,1027,455,INK,marker='')+text(1065,250,'0..*',16)+text(1050,430,'1',16)
register('uml-class','借阅领域分析类图','UML类图',b,1190,635)
b=titlebar('类图关系的方向与符号','三角指向一般类型／接口；菱形位于整体端。')
rel=[('一般类','特殊类','泛化','triangle',False),('接口','实现类','实现','triangle',True),('被使用者','客户','依赖','arrow',True),('部分','整体','组合（整体端）','',False),('成员','集合','共享聚合（整体端）','',False)]
for i,(left,right,lbl,m,d) in enumerate(rel):
    y=100+i*100;b+=box(65,y,210,60,left,'class')+box(800,y,210,60,right,'class')+line(800,y+30,275,y+30,INK,d,m)+text(535,y+17,lbl,16,width=28)
    if i in [3,4]:b+=f'<polygon points="800,{y+30} 786,{y+21} 772,{y+30} 786,{y+39}" fill="{INK if i==3 else "white"}" stroke="{INK}" stroke-width="1.8"/>'
register('uml-relations','类图关系符号对照','UML类图',b,1100,650)
b=titlebar('对象图：一次借阅的实例快照','实例名下划线；链接是具体对象之间的关系。')
for x,y,w,name,slots in [(45,125,250,'r1:Reader',['readerId = U001','status = 有效']),(445,125,260,'l7:Loan',['loanId = L007','returnedOn = null']),(865,125,250,'c31:Copy',['copyId = C031','status = 已借出']),(865,370,250,'book1:BookTitle',['titleId = B001','name = 软件工程'])]:
    b+=rect(x,y,w,130,'white',BLUE,0)+text(x+w/2,y+28,name,18,underline=True)+line(x,y+45,x+w,y+45,BLUE,marker='')
    for j,slot in enumerate(slots):b+=text(x+12,y+76+j*28,slot,16,'start',width=24)
b+=line(295,180,445,180,INK,marker='')+line(705,180,865,180,INK,marker='')+line(990,255,990,370,INK,marker='')
register('uml-object','对象与链接的具体快照','UML对象图',b,1160,550)
b=titlebar('顺序图：办理借阅与失败分支','同步消息用实心箭头，返回消息用虚线开箭头；成功必须在提交之后。')
xs=[115,385,675,1000]
for x,lbl in zip(xs,['管理员','借阅界面','BorrowService','Repository']):b+=box(x-90,95,180,58,lbl,'external')+line(x,153,x,705,GRAY,True,marker='')
for x,y,h in [(379,185,470),(669,225,390),(994,295,210)]:b+=rect(x,y,12,h,'#e4f2ed',TEAL,0)
for a,z,y,lbl,d in [(0,1,185,'提交借阅',False),(1,2,225,'borrow(readerId,copyId)',False),(2,3,295,'查询规则所需数据',False),(3,2,337,'读者、借阅与副本',True),(2,3,440,'原子提交借阅',False),(3,2,490,'提交结果',True),(2,1,550,'成功：借阅编号、到期日',True),(2,1,625,'拒绝：原因，未写入',True),(1,0,675,'显示办理结果',True)]:
    b+=line(xs[a],y,xs[z],y,BLUE,d,'arrow' if d else 'solid')+text((xs[a]+xs[z])/2,y-12,lbl,15,width=36)
b+=rect(335,370,770,275,'none',GRAY,0)+path('M335,405 H420 V370',GRAY,marker='')+text(353,393,'alt',16,'start')+line(335,580,1105,580,GRAY,True,marker='')+text(445,422,'[资格通过且副本可借]',15,'start',width=30)+text(350,607,'[else]',15,'start')
register('uml-sequence','办理借阅顺序图','UML顺序图',b,1160,750)
b=titlebar('活动图：选择路径与并发动作','黑条为分叉／汇合；菱形用于互斥选择与合并。')+dot(550,100)+line(550,108,550,140)+box(425,140,250,60,'验证借阅请求')+line(550,200,550,230)+box(480,230,140,90,'校验通过？','decision')
b+=path('M480,275 H230 V350')+text(330,258,'[否]',16)+box(105,350,250,65,'返回拒绝原因')
b+=line(550,320,550,350)+text(605,340,'[是]',16)+box(425,350,250,65,'原子提交借阅')+line(550,415,550,455)
b+=f'<rect x="390" y="455" width="500" height="8" fill="{INK}"/>'+line(450,463,450,510)+line(830,463,830,510)+box(335,510,230,60,'记录操作日志')+box(715,510,230,60,'准备成功结果')+line(450,570,450,615)+line(830,570,830,615)+f'<rect x="390" y="615" width="500" height="8" fill="{INK}"/>'
b+=path('M640,623 V680 H620')+path('M230,415 V680 H480')+box(480,645,140,70,'合并','decision')+line(550,715,550,760)+dot(550,775,True)
register('uml-activity','借阅活动图','UML活动图',b,1100,825,'失败与成功路径互斥，先合并再终结；成功后的两项动作在本例可并行，不把失败路径错误接入并发汇合。')
b=titlebar('Copy副本状态机','状态是一个副本的状态；预约记录自身的状态另建模型。')+dot(70,170)+line(78,170,180,170)
b+=box(180,125,200,90,'可借','state')+box(750,125,200,90,'已借出','state')+box(470,415,220,90,'待取','state')
b+=line(380,150,750,150)+text(565,125,'借出[资格通过且提交] / 建借阅',16,width=30)
b+=path('M750,190 H500 V240 H280 V215')+text(545,230,'归还[无有效预约] / 结束借阅',16,width=31)
b+=path('M850,215 V460 H690')+text(895,340,'归还[有预约]\n/ 结束借阅并预留',16,width=14)
b+=path('M580,415 V300 H980 V170 H950')+text(770,291,'领取[资格通过] / 建新借阅',16,width=29)
b+=path('M470,460 H280 V215')+text(270,365,'取消预留\n[无其他待分配预约]',16,width=17)
register('uml-state','副本状态与事件迁移','UML状态机',b,1100,570,'只画本例定义的事件；没有报废需求，不虚构业务终态。初始节点用于示意新副本进入可借状态。')
b=titlebar('包图：模型组织与依赖方向','应用层使用领域抽象，基础设施实现抽象；命名空间不是物理机器。')
for x,y,t in [(70,140,'presentation'),(440,140,'application'),(810,140,'domain'),(440,370,'infrastructure')]:b+=box(x,y,230,95,t,'package')
b+=line(300,190,440,190,dash=True)+line(670,190,810,190,dash=True)+path('M670,420 H930 V235',dash=True)+text(800,400,'实现／使用领域契约',16,width=19)
register('uml-package','包组织与依赖图','UML包图',b,1100,525)
b=titlebar('组件图：提供与需求接口','小圆为提供接口，半圆为需求接口；连接表示匹配接口的装配。')
b+=box(75,190,260,115,'借阅服务','component')+box(770,190,260,115,'身份服务','component')
b+=line(335,245,475,245,INK,marker='')+f'<circle cx="488" cy="245" r="13" fill="white" stroke="{INK}" stroke-width="2"/>'+text(420,215,'BorrowAPI（提供）',16,width=21)
b+=line(770,245,640,245,INK,marker='')+f'<circle cx="627" cy="245" r="13" fill="white" stroke="{INK}" stroke-width="2"/>'+path('M609,225 A24,24 0 0 0 609,265',INK,marker='')+line(609,245,570,245,INK,marker='')+path('M570,245 V350 H210 V305',INK,marker='')+text(647,175,'IdentityAPI',17,width=20)+text(640,395,'借阅服务要求身份接口；身份服务提供该接口。',17,width=47)
register('uml-component','接口与组件装配','UML组件图',b,1100,465)
def cube(x,y,w,h,label):
    return rect(x,y,w,h,'white',BLUE,0)+path(f'M{x},{y} L{x+20},{y-18} H{x+w+20} V{y+h-18} L{x+w},{y+h} M{x+w},{y} L{x+w+20},{y-18}',BLUE,marker='')+text(x+w/2,y+30,label,18,weight='600')
b=titlebar('部署图：节点、执行环境与制品','通信路径用实线并标协议；«artifact»表示部署制品。')
for x,label,art in [(45,'«device» 客户端','«artifact» 浏览器页面'),(435,'«node» 应用节点','«artifact» 借阅服务包'),(825,'«node» 数据节点','«artifact» 数据与迁移脚本')]:
    b+=cube(x,150,245,235,label)+box(x+20,225,205,105,art,'external')
b+=line(290,260,435,260,INK,marker='')+text(362,236,'HTTPS',16,width=9)+line(680,260,825,260,INK,marker='')+text(753,236,'SQL/TLS',16,width=9)
register('uml-deployment','校园系统部署图','UML部署图',b,1130,460,'逻辑层次与物理节点不是一一对应。本图为教学单体部署，不虚构高可用能力。')
b=titlebar('复合结构图：BorrowService内部部件','小方框=端口；部件名采用“角色:类型”；连线为连接器。')+rect(190,110,790,390,'white',BLUE,0)+text(220,145,'BorrowService',20,'start',weight='600')
b+=box(290,235,255,100,'policy:BorrowPolicy','class')+box(655,235,255,100,'repo:LoanRepository','class')+rect(180,255,20,20,'white',INK,0)+line(45,265,180,265,INK,marker='')+text(107,240,'borrowPort',15,width=12)+line(200,265,290,265,INK,marker='')+line(545,285,655,285,INK,marker='')+text(587,265,'规则与数据',15,width=10)
register('uml-composite','服务内部复合结构','UML复合结构图',b,1100,550)
b=titlebar('轮廓图：自定义审计构造型','教学Profile扩展UML，不宣称是标准内置构造型。')+rect(70,110,960,355,'white',BLUE,0)+text(100,145,'«profile» CampusEngineering',19,'start',width=40)
b+=classbox(150,225,300,'AuditedService',['auditLevel: String'],stereo='«stereotype»')+box(750,225,210,115,'«metaclass»\nComponent','class')+line(450,275,750,275,INK,False,'extension')+text(600,251,'扩展',16)+text(575,420,'约束：应用该构造型时必须给定auditLevel。',17,width=50)
register('uml-profile','UML轮廓的完成样例','UML轮廓图',b,1100,515)
b=titlebar('通信图：在链接上标消息次序','编号表达调用嵌套；与顺序图中的同名对象协作对应。')
for x,y,t in [(65,170,'ui:BorrowUI'),(490,170,'svc:BorrowService'),(490,405,'repo:Repository')]:b+=box(x,y,280,75,t,'class')
b+=line(345,208,490,208,INK,marker='')+line(630,245,630,405,INK,marker='')+line(350,165,480,165,BLUE,marker='solid')+text(410,140,'1: borrow()',16,width=19)+line(590,265,590,380,BLUE,marker='solid')+text(400,315,'1.1: loadRules()\n1.2: commitLoan()',16,width=22)
register('uml-communication','借阅通信图','UML通信图',b,1100,540)
b=titlebar('交互概览图：组合已有交互','ref框引用交互，不是普通动作；菱形控制交互分支。')+dot(550,100)+line(550,108,550,145)
def refbox(x,y,w,h,label):return rect(x,y,w,h,'white',BLUE,0)+path(f'M{x},{y+27} H{x+45} L{x+62},{y+12} V{y}',BLUE,marker='')+text(x+12,y+20,'ref',14,'start')+text(x+w/2,y+h/2+16,label,18,width=20)
b+=refbox(390,145,320,85,'检查借阅资格')+line(550,230,550,270)+box(480,270,140,85,'可借？','decision')+line(550,355,550,405)+text(600,389,'[是]',16)+refbox(390,405,320,85,'提交借阅事务')+path('M480,312 H200 V560 H480')+text(300,293,'[否]',16)+path('M550,490 V525')+box(480,525,140,70,'合并','decision')+line(550,595,550,650)+dot(550,665,True)
register('uml-interaction-overview','交互概览完成样例','UML交互概览图',b,1100,715)
b=titlebar('定时图：副本状态随时间变化','横轴为示意时间；t1与t2之间为已借出区间，非实际性能测量。')
for y,label in [(150,'可借'),(270,'已借出')]:b+=text(100,y+5,label,17,width=8)+line(190,y,1010,y,'#dbe4ed',True,marker='')
b+=path('M210,150 H410 V270 H800 V150 H1000',TEAL,marker='',width=3)+line(190,365,1030,365,GRAY,marker='arrow')
for x,t in [(210,'t0'),(410,'t1借出'),(800,'t2归还')]:b+=line(x,100,x,365,GRAY,True,marker='')+text(x,395,t,16,width=10)
b+=line(410,320,800,320,BLUE,marker='arrow')+text(605,309,'{借阅持续时间 = t2−t1}',17,width=30)
register('uml-timing','副本状态定时图','UML定时图',b,1100,450)

# 架构、结构化设计与模式。
tree('design-levels','从分析到实现的决策尺度','围绕需求与质量属性选择解法',['分析：领域与目标','架构：重大边界','概要：职责与接口','详细：内部逻辑'])
grid('information-hiding','隐藏变化：借期规则只有一个所有者',[('调用者','界面与借阅服务只询问到期日'),('稳定契约','BorrowPolicy.dueDate(reader,date)'),('隐藏决定','14天默认规则或按类别配置'),('变更证据','修改策略并回归，不散改多个页面')],cols=2)
grid('cohesion-coupling','同一功能的两种组织方式',[('混杂模块','认证＋SQL＋期限计算＋短信，变化原因多'),('清楚职责','服务协调；策略算规则；仓储管存取'),('隐式依赖','全局变量与类型标志改变对方行为'),('显式契约','参数、结果、错误与事务边界可见')],cols=2)
b=titlebar('模块结构图：调用与传递','矩形是模块；空心小圆=数据偶，实心小圆=控制偶；不是执行时序。')
b+=box(430,110,240,70,'借阅协调模块','external')
for x,t in [(60,'检查读者资格'),(430,'维护借阅与副本'),(800,'形成办理结果')]:b+=box(x,345,240,70,t,'external')+line(550,180,x+120,345,INK,marker='')
for x,y,t,filled in [(320,245,'读者编号',False),(605,257,'资格通过标志',True),(820,245,'结果数据',False)]:
    b+=f'<circle cx="{x}" cy="{y}" r="6" fill="{INK if filled else "white"}" stroke="{INK}" stroke-width="1.7"/>'+line(x,y+7,x,y+45,INK,marker='arrow')+text(x+15,y-12,t,15,'start',width=15)
register('structure-chart','借阅功能模块结构图','结构图',b,1100,465)
flow('transform-analysis','变换分析：识别输入、中心与输出',['解析外部请求','规范化内部输入','执行业务变换','组织内部结果','格式化外部响应'],caption='输入／输出边界按数据语义确定；随后设计输入、变换、输出控制模块，而不是复制DFD形状。')
b=titlebar('事务分析：从事务中心分派动作','事务在此指请求类别，不等于数据库事务。')+box(65,220,225,90,'识别请求类型')+box(430,220,220,90,'事务中心')+line(290,265,430,265)
for y,t in [(100,'借阅处理'),(250,'归还处理'),(400,'预约处理')]:b+=box(830,y,220,65,t)+path(f'M650,265 H745 V{y+32} H830')
register('transaction-analysis','事务中心及三条处理路径','结构化设计',b,1100,520)
tree('hipo','HIPO：层次图与IPO说明','借阅系统',['办理借阅\nI：借阅申请\nP：校验＋提交\nO：借阅结果','登记归还\nI：归还登记\nP：结束借阅\nO：归还结果','管理预约\nI：预约/取消\nP：维护规则\nO：预约结果'])
grid('architecture-styles','同一系统的三种架构选择',[('模块化单体','模块边界清楚，统一部署，事务直接'),('事件驱动补充','提交成功后发事件，通知订阅者响应'),('微服务拆分','独立部署但承担远程调用、一致性与运维成本')])
b=titlebar('MVC：职责分离而非三台机器','控制器处理输入，模型保存业务状态，视图表达结果。')
for x,y,t in [(80,210,'View\n展示借阅信息'),(430,100,'Controller\n处理操作输入'),(790,210,'Model\n业务状态与规则')]:b+=box(x,y,240,100,t)
b+=path('M320,235 H365 V150 H430')+text(355,207,'用户操作',15,width=9)+path('M670,150 H910 V210')+text(800,135,'调用业务',15,width=12)+line(790,285,320,285)+text(550,309,'更新展示所需数据',16,width=28)
register('mvc','MVC协作示意','架构示意',b,1100,390)
b=titlebar('事件驱动：借阅与通知分离','提交后的业务事件经可靠机制交付；消费者需处理重复和失败。')
b+=box(50,210,230,100,'借阅服务\n事务提交')+box(440,210,230,100,'事件通道\nLoanCreated')+line(280,260,440,260)
for y,t in [(95,'通知订阅者'),(340,'统计订阅者')]:b+=box(850,y,220,85,t)+path(f'M670,260 H760 V{y+42} H850')
register('event-driven','业务事件与订阅者','架构示意',b,1120,480)
grid('quality-scenarios','质量场景驱动架构决定',[('刺激与环境','两管理员同时请求同一可借副本'),('目标对象','借阅服务及业务数据库'),('所需响应','一个成功，另一个明确冲突'),('度量与验证','始终≤1条有效借阅；竞争测试检查')],cols=2)
b=titlebar('设计类：策略与仓储抽象隔离变化','实线箭头=调用依赖示意；虚线三角=接口实现。')
b+=classbox(45,210,280,'BorrowService',['policy: BorrowPolicy','repo: LoanRepository'],['+borrow(reader,copy)'])+classbox(455,100,265,'BorrowPolicy',[],['+checkEligibility()'],stereo='«interface»')+classbox(455,360,265,'LoanRepository',[],['+commitLoan()'],stereo='«interface»')+box(900,385,250,90,'SqlLoanRepository','class')
b+=path('M325,260 H385 V170 H455',dash=True)+path('M325,300 H385 V420 H455',dash=True)+line(900,430,720,430,dash=True,marker='triangle')
register('design-class','借阅服务设计类及依赖','UML设计类图',b,1200,580)
grid('interface-contract','borrow接口契约',[('输入','读者标识、副本条码、请求标识'),('前置','认证授权通过；请求格式有效'),('成功','生成一条借阅并占用副本'),('业务拒绝','资格或状态不满足；业务状态不变'),('系统失败','可追踪错误；不得伪装成功'),('重复与并发','同一请求不重复生效；同一副本不可双借')])
b=titlebar('策略模式：替换规则算法','Context依赖策略契约；具体策略实现同一接口。')
b+=box(45,220,250,100,'BorrowService','class')+box(470,95,275,110,'«interface»\nBorrowPolicy','class')+box(350,375,240,100,'DefaultPolicy','class')+box(800,375,240,100,'CategoryPolicy','class')+path('M295,270 H375 V150 H470',dash=True)
b+=path('M470,375 V275 H610 V205',dash=True,marker='triangle')+path('M920,375 V275 H610 V205',dash=True,marker='triangle')
register('pattern-strategy','策略模式完成样例','设计模式',b,1100,535)
b=titlebar('观察者模式：发布状态变化','发布者通过观察者抽象通知订阅者，不直接依赖具体渠道。')
b+=box(55,180,245,100,'LoanPublisher\nsubscribe / notify','class')+box(480,180,250,100,'«interface»\nLoanObserver','class')+line(300,230,480,230,INK,marker='')+text(395,211,'0..*',16)+box(825,375,235,90,'MailObserver','class')+path('M940,375 V320 H605 V280',dash=True,marker='triangle')
register('pattern-observer','观察者模式完成样例','设计模式',b,1120,525)
flow('pattern-adapter','适配器：转换接口而不改变业务语义',['BorrowService','IdentityPort契约','旧身份适配器','旧身份系统'],caption='前两者依赖稳定契约，适配器将请求与返回值转换为旧系统格式。正式类关系需按接口实现与委派表达。')
flow('borrow-transaction','借阅一致性的事务边界',['开始事务','检查并锁定副本','检查借阅上限','写Loan并改Copy','提交或整体回滚'],caption='额度并发控制需按读者维度保证检查与写入的有效串行性；不能只锁副本却允许同一读者并发突破5本。')

# 同一算法的四种表示：所有判断均使用严格小于。
b=titlebar('程序流程图：三个数降序排列','每个判断有是／否出口；交换后重新合流。')+box(430,90,240,55,'开始','terminal')+line(550,145,550,180)+box(425,180,250,60,'输入a,b,c','io')+line(550,240,550,275)
for i,(cond,swap) in enumerate([('a < b ?','交换a,b'),('a < c ?','交换a,c'),('b < c ?','交换b,c')]):
    y=275+i*190;b+=box(465,y,170,90,cond,'decision')+box(830,y+15,200,60,swap)+line(635,y+45,830,y+45)+text(735,y+27,'是',16)+path(f'M1030,{y+45} H1060 V{y+130} H550')+line(550,y+90,550,y+130)+text(582,y+112,'否',16)
    b+=line(550,y+130,550,y+190 if i<2 else y+165)
b+=box(425,820,250,60,'输出a,b,c','io')+line(550,880,550,915)+box(430,915,240,55,'结束','terminal')
register('sort-flow','三个数排序的程序流程图','程序流程图',b,1120,1010)
b=titlebar('N-S图：同一比较交换算法','控制自上向下；分支区域均保留，不画跳转箭头。')+rect(190,100,720,570,'white',INK,0)+text(550,130,'输入 a,b,c',18)+line(190,150,910,150,INK,marker='')
for i,(cond,swap) in enumerate([('a < b','交换a,b'),('a < c','交换a,c'),('b < c','交换b,c')]):
    y=150+i*155;b+=path(f'M190,{y} L550,{y+65} L910,{y}',INK,marker='')+line(190,y+135,910,y+135,INK,marker='')+line(550,y+65,550,y+135,INK,marker='')+text(550,y+30,cond,18)+text(240,y+43,'真',16)+text(860,y+43,'假',16)+text(370,y+106,swap,18)+text(730,y+106,'无操作',18)
    if i<2:b+=line(190,y+155,910,y+155,INK,marker='')
b+=text(550,649,'输出 a,b,c',18)
register('sort-ns','三个数排序的N-S盒图','N-S图',b,1100,730)
b=titlebar('前测与后测循环：测试时机不同','外框表达循环包含关系；左侧允许零次执行，右侧至少一次。')
b+=rect(80,120,410,290,'white',INK,0)+text(285,158,'WHILE 条件成立',18)+rect(115,185,350,195,'#eef4fc',BLUE,0)+text(290,275,'循环体',20)
b+=rect(610,120,410,290,'white',INK,0)+rect(645,150,350,190,'#eef8f5',TEAL,0)+text(820,245,'循环体',20)+text(815,380,'UNTIL 退出条件成立',18)
register('loop-forms','N-S循环结构对照','N-S图',b,1100,470)
b=titlebar('PAD：比较交换算法的层次展开','主干自上向下，选择向右展开；无自由跳线，不使用消息箭头。')
b+=line(90,115,90,735,INK,marker='')+box(90,115,250,60,'输入a,b,c','external')
for i,(cond,swap) in enumerate([('a < b','交换a,b'),('a < c','交换a,c'),('b < c','交换b,c')]):
    y=220+i*155;b+=box(90,y,250,60,cond,'external')+line(340,y+30,460,y+30,INK,marker='')+line(460,y+30,460,y+115,INK,marker='')+box(460,y,260,60,swap,'external')+box(460,y+85,260,60,'无操作','external')+text(400,y+13,'真',16)+text(400,y+100,'假',16)
b+=box(90,715,250,60,'输出a,b,c','external')
register('sort-pad','三个数排序的PAD图','PAD图',b,1100,820,'采用实验资料中的矩形判断与垂直分支线风格；沿左侧主干依次执行三个选择，右侧为该选择的真／假分支。')
b=titlebar('Petri网：单副本资源的获取与释放','圆为库所，黑条为变迁，黑点为令牌；初始仅可用库所有1个令牌。')
for x,label,token in [(230,'副本可用',True),(850,'副本借出',False)]:
    b+=f'<circle cx="{x}" cy="260" r="62" fill="white" stroke="{BLUE}" stroke-width="2"/>'+text(x,360,label,18)
    if token:b+=f'<circle cx="{x}" cy="260" r="8" fill="{INK}"/>'
for x,y,label in [(535,160,'借出'),(535,400,'归还')]:b+=f'<rect x="{x}" y="{y-32}" width="14" height="64" fill="{INK}"/>'+text(x+7,y-53,label,18)
b+=path('M250,201 V160 H535')+path('M549,160 H850 V198')+path('M850,322 V400 H549')+path('M535,400 H230 V322')
register('petri-borrow','副本资源的Petri网教学例','Petri网',b,1100,495,'本例只表达1个资源令牌的占用与释放；资格、预约和故障语义未建入此简化网。')
flow('construction-feedback','构造中的快速质量反馈',['小步编码','静态与单元检查','代码评审','集成验证','修复并回归'])
flow('review-refactor','安全重构循环',['明确外部行为','建立验证基线','小步改变结构','运行相关验证','评审并提交'])

# 测试、覆盖与控制流。
grid('quality-model','质量证据的三个视角',[('过程','评审、构建、变更与验证是否受控'),('产品','明确场景中的行为与质量指标'),('使用','真实使用者是否达到目标')])
b=titlebar('V模型：开发产物与对应验证','左侧细化，右侧逐级集成；横向虚线表示验证依据，不是执行流。')
for i,(left,right) in enumerate([('用户需求','验收验证'),('系统规格','系统测试'),('架构与接口','集成测试'),('详细设计','单元测试')]):
    x=50+i*85;y=100+i*100;rx=840-i*85;b+=box(x,y,210,65,left)+box(rx,y,210,65,right,color=TEAL)+line(x+210,y+32,rx,y+32,GRAY,True,marker='')
    if i<3:b+=line(x+105,y+65,x+190,y+100)+line(rx+20,y+100,rx+105,y+65,TEAL)
b+=box(435,525,230,65,'实现与构建')+line(410,465,510,525)+line(590,525,690,465,TEAL)
register('v-model','开发产物与测试级别的V模型','V模型',b,1100,640)
flow('test-process','基于风险的测试过程',['分析依据与风险','计划范围与策略','设计数据及预期','执行并记录差异','评估残余风险'])
b=titlebar('边界值：当前有效借阅数少于5','读者有效且副本可借；计数来自服务端，不由客户端伪造。')+line(100,230,1010,230,GRAY,marker='arrow')
for i,n in enumerate(range(0,8)):
    x=140+i*115;b+=f'<circle cx="{x}" cy="230" r="{12 if n in [4,5] else 7}" fill="{TEAL if n<5 else RED}"/>'+text(x,275,str(n),19)
    if n in [4,5]:b+=text(x,180,'最后有效' if n==4 else '首个拒绝',16,width=8)
b+=text(350,345,'0..4：资格数量条件通过',18,color=TEAL,width=27)+text(810,345,'≥5：拒绝新借阅',18,color=RED,width=24)
register('boundary-values','借阅上限的边界值样例','数轴图',b,1100,410)
b=titlebar('因果图：成功由三个原因共同决定','圆节点为原因／效果；关系结点上∧表示逻辑与；无时间先后。')
for y,t in [(130,'C1 读者有效'),(290,'C2 未达上限'),(450,'C3 副本可借')]:
    b+=f'<circle cx="170" cy="{y}" r="45" fill="#eef4fc" stroke="{BLUE}" stroke-width="2"/>'+text(170,y+6,t,15,width=7)+line(215,y,600,290)
b+=f'<circle cx="620" cy="290" r="20" fill="white" stroke="{TEAL}" stroke-width="2"/>'+text(620,297,'∧',23)+line(640,290,880,290)+f'<circle cx="940" cy="290" r="60" fill="#eef8f5" stroke="{TEAL}" stroke-width="2"/>'+text(940,285,'E\n借阅成功',17,width=7)
register('cause-effect','借阅成功的因果关系图','因果图',b,1100,540)
grid('pairwise','L4两两覆盖如何核验',[('A,B','00、01、10、11各一次'),('A,C','00、01、10、11各一次'),('B,C','00、01、10、11各一次'),('未覆盖的三元组','001、010、100、111不在四行样例中')],cols=2)
flow('state-test-paths','状态测试的一条完整路径',['可借','借出：已借出','归还有预约：待取','预约者领取：已借出','归还无预约：可借'],caption='逐条检查事件、守卫与结果，并另测拒绝迁移；此路径不是穷尽全部状态序列。')
b=titlebar('控制流图：两个独立判定','节点1入口，2判定a，3加1，4判定b，5乘2，6返回，7出口。')
coords={1:(390,105),2:(390,205),3:(800,305),4:(390,405),5:(800,505),6:(390,605),7:(390,705)}
edges=[(1,2),(2,3),(2,4),(3,4),(4,5),(4,6),(5,6),(6,7)]
for a,z in edges:
    x,y=coords[a];xx,yy=coords[z]
    if x==xx:b+=line(x,y+27,xx,yy-27)
    else:b+=line(x+(27 if xx>x else -27),y,xx+(-27 if xx>x else 27),yy)
for n,(x,y) in coords.items():b+=f'<circle cx="{x}" cy="{y}" r="27" fill="white" stroke="{BLUE}" stroke-width="2"/>'+text(x,y+7,str(n),20)
for x,y,t in [(605,235,'a真'),(355,315,'a假'),(605,435,'b真'),(355,515,'b假')]:b+=text(x,y,t,16,width=9)
b+=text(865,685,'E=8，N=7\nV=8−7+2=3',19,width=18)
register('control-flow','两判定程序控制流图','控制流图',b,1100,775)
b=titlebar('覆盖准则：只画成立的包含关系','箭头从更强目标指向被蕴含目标；假设可达正常终止代码且覆盖口径一致。')
b+=box(435,105,260,80,'判定—条件覆盖')+box(135,315,250,80,'判定覆盖')+box(760,315,250,80,'条件覆盖')+box(135,510,250,80,'语句覆盖')
b+=line(470,185,260,315)+line(660,185,885,315)+line(260,395,260,510)+text(880,505,'条件与判定之间\n不画无条件强弱箭头',17,width=20)+text(625,645,'路径、条件组合和MC/DC需另说明可行性与求值语义。',17,width=58)
register('coverage-relations','覆盖关系的局部偏序','覆盖关系图',b,1130,700)
b=titlebar('缺陷流转：复测失败须重新打开','关闭需要修复验证；延期或不修复须保留理由与授权决定。')
for i,t in enumerate(['新建','分析确认','处理中','待验证','关闭']):b+=box(35+i*215,155,175,70,t)
for i in range(4):b+=line(210+i*215,190,250+i*215,190)
b+=path('M767,225 V315 H552 V225',RED)+text(665,345,'复测失败：重新打开',17,color=RED,width=25)
register('defect-flow','缺陷生命周期','状态流程',b,1140,400)
b=titlebar('自动化投入结构：测试金字塔启发','越上层通常反馈更慢、维护更贵；形状不是固定数量比例。')
for points,fill,label,y in [('550,105 720,285 380,285','#dce8fa','少量端到端场景',242),('380,300 720,300 860,445 240,445','#c8e6de','接口与集成验证',385),('240,460 860,460 1020,625 80,625','#a5d6c7','大量快速单元检查',555)]:b+=f'<polygon points="{points}" fill="{fill}" stroke="{TEAL}" stroke-width="2"/>'+text(550,y,label,21,width=30)
register('test-pyramid','测试金字塔的投入启发','策略示意',b,1100,675)

# 管理图表：AON、AOA和甘特全部共用同一六活动网络。
tree('wbs','WBS：以可交付成果分解','校园借阅项目',['需求与验收基线','借还与预约能力','数据与迁移','验证与交付'])
grid('estimate-dimensions','估算中不能混用的四种量',[('规模','67 UFP：按规定边界与分类计量'),('工作量','26.9284人月：经典参数算例'),('工期','8.7382月：模型估计'),('成本','人员费＋设备采购＋运行等；非规模本身')],cols=2)
tree('function-points','功能点计量的五类对象','固定应用边界后再分类',['EI 输入\n3×4=12','EO 输出\n2×5=10','EQ 查询\n2×4=8','ILF 内部数据\n3×10=30','EIF 外部数据\n1×7=7'])
flow('cocomo-model','经典基本COCOMO估算链',['规模10 KLOC','有机型参数','E≈26.9284人月','T≈8.7382月','平均≈3.0817人'])
b=titlebar('AON网络：任务在节点上','完成—开始依赖、无资源冲突；红色为关键路径A-B-D-E-F。')
positions={'A':(45,255),'B':(330,110),'C':(330,410),'D':(620,110),'E':(905,255),'F':(1190,255)}
dur={'A':2,'B':3,'C':2,'D':4,'E':2,'F':1}
for a,z in [('A','B'),('A','C'),('B','D'),('C','E'),('D','E'),('E','F')]:
    x,y=positions[a];xx,yy=positions[z];b+=line(x+210,y+40,xx,yy+40,RED if (a,z)!=('A','C') and (a,z)!=('C','E') else BLUE,width=3 if (a,z) in [('A','B'),('B','D'),('D','E'),('E','F')] else 2)
for k,(x,y) in positions.items():b+=box(x,y,210,85,f'{k} · {dur[k]}天\n'+{'A':'需求基线','B':'数据与接口','C':'界面原型','D':'业务实现','E':'联调','F':'验收准备'}[k],color=RED if k!='C' else BLUE)
b+=text(720,590,'关键路径总长：2+3+4+2+1=12天；C总时差5天。',20,width=60)
register('aon-network','六活动关键路径网络','AON',b,1460,650)
b=titlebar('AOA网络：活动在箭线上','圆内为事件编号；下方为最早/最迟时间。虚活动d工期0，不消耗资源。')
pos={1:(90,270),2:(330,270),3:(575,125),4:(575,425),5:(835,270),6:(1060,270),7:(1280,270)}
ev={1:(0,0),2:(2,2),3:(5,5),4:(4,9),5:(9,9),6:(11,11),7:(12,12)}
for a,z,lab,crit,dashed in [(1,2,'A / 2',True,False),(2,3,'B / 3',True,False),(2,4,'C / 2',False,False),(3,5,'D / 4',True,False),(4,5,'d / 0',False,True),(5,6,'E / 2',True,False),(6,7,'F / 1',True,False)]:
    x,y=pos[a];xx,yy=pos[z];ang=math.atan2(yy-y,xx-x);b+=line(x+31*math.cos(ang),y+31*math.sin(ang),xx-31*math.cos(ang),yy-31*math.sin(ang),RED if crit else BLUE,dashed,width=3 if crit else 2)+text((x+xx)/2,(y+yy)/2-15,lab,18,width=12)
for k,(x,y) in pos.items():b+=f'<circle cx="{x}" cy="{y}" r="30" fill="white" stroke="{BLUE}" stroke-width="2"/>'+text(x,y+6,str(k),20)+text(x,y+66,f'{ev[k][0]} / {ev[k][1]}',16,width=10)
register('aoa-network','同一计划的AOA网络','AOA',b,1380,555)
b=titlebar('甘特图：按最早开始排程','时间为相对天数；不表示已经满足人员资源约束。')
schedule=[('A',0,2),('B',2,5),('C',2,4),('D',5,9),('E',9,11),('F',11,12)]
for t in range(13):x=155+t*70;b+=line(x,105,x,580,'#dde5ed',marker='')+text(x,90,str(t),16)
for i,(label,st,en) in enumerate(schedule):
    y=135+i*70;b+=text(75,y+25,label,19)+rect(155+st*70,y,(en-st)*70,40,'#d68177' if label!='C' else '#8fb6dd',RED if label!='C' else BLUE,4)+text(155+(st+en)*35,y+26,f'{en-st}天',17,color='white',width=8)
for before,after in [('A','B'),('A','C'),('B','D'),('C','E'),('D','E'),('E','F')]:
    ia=next(i for i,s in enumerate(schedule)if s[0]==before);iz=next(i for i,s in enumerate(schedule)if s[0]==after);xa=155+schedule[ia][2]*70;xz=155+schedule[iz][1]*70;ya=135+ia*70+40;yz=135+iz*70
    b+=path(f'M{xa},{ya} H{xa-9} V{yz-12} H{xz+10} V{yz}',GRAY,marker='arrow',width=1.4)
b+=f'<polygon points="995,590 1005,600 995,610 985,600" fill="{TEAL}"/>'+text(825,626,'第12天：验收准备完成',17,width=32)
register('gantt','六活动计划甘特图','甘特图',b,1100,675,'任务依赖以同节网络图为准，条形采用其最早时间排程；里程碑是零工期检查点。')
b=titlebar('定性风险矩阵：等级是约定评分','横轴影响，纵轴概率；不把序数分数当精确金额。')
for r in range(3):
    for col in range(3):
        score=(3-r)*(col+1);color='#f7d9d2' if score>=6 else ('#f7eac9' if score>=3 else '#dceee6');x=240+col*220;y=110+r*120;b+=rect(x,y,220,120,color,'white',0)+text(x+110,y+65,f'评分 {score}',18)
for i,t in enumerate(['低影响','中影响','高影响']):b+=text(350+i*220,515,t,17)
for i,t in enumerate(['高概率','中概率','低概率']):b+=text(150,180+i*120,t,17,width=8)
register('risk-matrix','概率—影响定性矩阵','风险矩阵',b,1100,565)
b=titlebar('挣值算例：同一时点、同一基线','单位：万元；PV=10，EV=8，AC=9。')
for i,(label,v,color) in enumerate([('PV计划价值',10,BLUE),('EV挣值',8,TEAL),('AC实际成本',9,RED)]):
    y=130+i*100;b+=text(150,y+30,label,18,width=16)+rect(300,y,v*58,55,color,color,4)+text(330+v*58,y+35,str(v),20,width=8)
b+=text(560,490,'CV=−1；SV=−2；CPI=8/9≈0.8889；SPI=0.8',19,width=60)
register('earned-value','PV、EV、AC对比','挣值图',b,1100,550)
flow('improvement-cycle','过程改进从证据开始',['观察返工与等待','分析根因','选择小步改进','实施并衡量','复盘与制度化'])

# 配置、交付、运行与维护。
tree('baseline','一个发布基线包含哪些配置项','Release 1.0 配置清单',['需求与模型版本','代码、依赖与脚本','测试及验证证据','环境与操作说明'])
flow('change-control','受控变更流程',['提出变更','影响与风险分析','授权决定','实施与验证','更新基线并关闭'])
b=titlebar('短期分支与合并：保留历史关系','圆为提交；箭头示意历史推进，合并节点有两个父提交。')
for x in [90,310,530,750,970]:b+=f'<circle cx="{x}" cy="180" r="13" fill="{BLUE}"/>'
for x in [90,310,530,750]:b+=line(x+13,180,x+207,180)
b+=path('M310,193 V340 H530',TEAL)+f'<circle cx="530" cy="340" r="13" fill="{TEAL}"/>'+path('M543,340 H750 V193',TEAL)+text(160,135,'主干',18)+text(480,400,'短期功能分支：评审与验证后合并',18,width=42)+text(775,130,'合并',17)
register('branch-merge','版本历史中的分支合并','版本图',b,1100,465)
flow('delivery-pipeline','同一制品逐环境推广',['提交与评审','构建及快速检查','集成与安全验证','不可变制品入库','发布与运行观察'])
grid('release-strategies','三种渐进发布的约束',[('滚动','逐个替换实例；新旧版本必须兼容'),('蓝绿','两套环境切换；需要容量与数据兼容'),('金丝雀','先投放少量流量；有指标阈值和终止策略')])
flow('incident-flow','运行事件处理闭环',['发现并评估','限制用户影响','恢复服务','分析根因','验证改进'])
grid('maintenance-types','同一系统的四种维护目的',[('改正性','修复重复借阅缺陷'),('适应性','适配新版身份接口'),('完善性','新增按读者类型配置借期'),('预防性','消除脆弱结构并补充安全网')],cols=2)
flow('reengineering','从旧系统到可持续演化结构',['识别行为与数据','逆向恢复知识','建立特征测试','小步替换与迁移','核对结果并退役旧部'])
tree('reuse-productline','产品线：管理公共资产与可变点','校园借阅产品族',['公共：借还与预约','可变：身份接口','可变：借期策略','可变：通知渠道'])
b=titlebar('信任边界：认证之后仍需资源授权','每次跨边界都检查输入与身份；读者不能读取他人的借阅。')
b+=rect(355,100,700,330,'#f4f8fc','#97abc0',12)+text(380,135,'服务端信任边界',18,'start',width=30)
for x,t in [(45,'读者客户端'),(410,'API认证与授权'),(790,'业务与存储')]:b+=box(x,220,235,90,t)
b+=line(280,265,410,265)+line(645,265,790,265)+text(347,195,'不信任输入',15,width=12)+text(680,365,'身份有效 ≠ 对任意记录都有权限',17,width=35)
register('security-boundaries','身份与资源授权的信任边界','安全架构示意',b,1120,490)
b=titlebar('Jackson数据结构图：借阅数据文件','子节点自左向右为顺序；右上角星号表示该项可重复零至多次。')+box(430,110,250,65,'借阅数据文件','external')
for x,t in [(75,'头记录'),(430,'借阅记录'),(785,'尾记录')]:b+=box(x,290,250,65,t,'external')+path(f'M555,175 V235 H{x+125} V290',INK,marker='')
b+=text(660,313,'*',23)+text(555,420,'记录字段顺序：读者编号、副本条码、借出日期',18,width=55)
register('jackson-structure','Jackson顺序与重复结构例图','Jackson结构图',b,1120,475)
b=titlebar('线框图：管理员办理借阅','教学界面示例；重点检查信息、反馈与异常处理，不是可操作业务系统。')+rect(75,100,950,490,'white','#9bb0c3',6)+rect(75,100,950,65,'#eef3f8','#9bb0c3',0)+text(105,140,'图书馆业务 / 办理借阅',21,'start',width=35)
for y,lbl,val in [(200,'读者编号','U001 · 有效读者'),(295,'副本条码','C031 · 可借')]:b+=text(115,y+15,lbl,17,'start',width=12)+rect(285,y-15,550,55,'white','#aabcca',4)+text(305,y+20,val,18,'start',width=35)
b+=text(285,390,'提交前：4 / 5　成功后：5 / 5　借期14自然日',18,'start',width=55)+rect(285,425,180,55,TEAL,TEAL,5)+text(375,460,'确认借阅',18,color='white')+text(285,540,'结果：借阅成功 · 编号L007 · 到期日期2026-11-15',17,'start',color=TEAL,width=60)
register('ui-wireframe','借阅界面完成线框样例','界面线框图',b,1100,645)
b=titlebar('恒定失效率下的可靠度曲线','仅为教学指数模型：λ=0.01/小时；不是对真实软件的预测。')+line(160,450,1010,450,GRAY,marker='arrow')+line(160,450,160,105,GRAY,marker='arrow')
pts=[(160+t*8,450-math.exp(-.01*t)*300)for t in range(101)];b+=path('M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in pts),TEAL,marker='',width=3)
for t in [0,10,50,100]:b+=text(160+t*8,485,str(t),16)
b+=text(95,150,'1.0',17)+text(95,450,'0',17)+text(550,535,'时间t（小时）',18)+text(470,210,'R(10)≈0.9048',19,width=25)
register('reliability-curve','可靠度随时间的教学曲线','可靠性曲线',b,1100,580)
