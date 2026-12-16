from svg import *
import ipaddress

def fields(k,title,rows,caption='',rowbits=32):
    b=titlebar(title,'定长字段标明位数；每行独立缩放，可变区宽度不按比例。');y=125
    for items in rows:
        total=sum(n for _,n in items);x=50
        for label,n in items:
            variable=('可变' in label or '数据及填充' in label)
            w=1000*n/total;b+=rect(x,y,w,78,'#edf4fc',BLUE,0)+text(x+w/2,y+30,label,16,width=max(3,w/17-1))+text(x+w/2,y+63,'可变长度（示意）' if variable else f'{n} bit',14,color=GRAY,width=25);x+=w
        y+=78
    register(k,title,'报文格式图',b,1100,y+45,caption or '字段仅表示本图明确的基本格式。首部、载荷和链路开销的长度范围不可混算。')
def timing(k,title,actors,events,caption=''):
    n=len(actors);w=max(1100,n*320);xs=[100+i*(w-200)/(n-1) for i in range(n)];h=200+len(events)*80;b=titlebar(title,'时间向下；竖直间隔非精确比例。实线为消息，虚线为返回，红叉为丢失。')
    for x,a in zip(xs,actors):b+=box(x-85,95,170,55,a,'external')+line(x,150,x,h-35,GRAY,True,marker='')
    for i,event in enumerate(events):
        a,z,label,*extra=event;y=190+i*80;lost='lost' in extra;dash='return' in extra;x1=xs[a];x2=xs[z];xx=x1+(x2-x1)*(.60 if lost else 1)
        b+=line(x1,y,xx,y+30,RED if lost else BLUE,dash,marker='' if lost else 'arrow')+text((x1+xx)/2,y-12,label,16,width=max(16,abs(xx-x1)/18))
        if lost:b+=path(f'M{xx-8},{y+22} L{xx+8},{y+38} M{xx-8},{y+38} L{xx+8},{y+22}',RED,marker='',width=3)
    register(k,title,'协议时序图',b,w,h,caption or '自编教学过程。事件次序、确认编号及超时假设见正文；帧确认与TCP字节确认不是同一种计数。')
def curve(k,title,points,xlabel,ylabel,caption='',xticks=None,yticks=None):
    b=titlebar(title,'坐标与模型限定见图注；点之间连线用于说明趋势。');x0=150;y0=470;cw=850;ch=330
    xmax=max(x for x,y in points) or 1;ymax=max(y for x,y in points)*1.15 or 1
    b+=line(x0,y0,1040,y0,GRAY)+line(x0,y0,x0,100,GRAY)
    d='M'+' L'.join(f'{x0+x/xmax*cw:.1f},{y0-y/ymax*ch:.1f}'for x,y in points);b+=path(d,TEAL,marker='',width=3)
    for x in xticks if xticks is not None else [0,xmax/2,xmax]:b+=text(x0+x/xmax*cw,y0+30,f'{x:g}',16,width=10)
    for y in yticks if yticks is not None else [0,ymax/2,ymax]:b+=text(x0-25,y0-y/ymax*ch+5,f'{y:g}',15,'end',width=10)
    b+=text(620,550,xlabel,18,width=40)+text(35,92,ylabel,17,'start',width=30)
    register(k,title,'数值曲线',b,1100,590,caption)
def topology(k,title,nodes,edges,caption=''):
    b=titlebar(title,'节点名称及链路标签均为给定教学参数；连线表示连接，不代表广播复制。')
    for a,z,label in edges:
        x,y,*_=nodes[a];xx,yy,*_=nodes[z];b+=line(x,y,xx,yy,GRAY,marker='')
        lx=(x+xx)/2+(22 if abs(x-xx)<5 else 0);ly=(y+yy)/2-18
        b+=rect(lx-max(22,len(label)*8),ly-17,max(44,len(label)*16),25,'#fbfcfe','#fbfcfe',3)+text(lx,ly,label,16,width=18)
    for key,(x,y,label,kind)in nodes.items():
        if kind=='router':b+=f'<circle cx="{x}" cy="{y}" r="49" fill="#eef4fc" stroke="{BLUE}" stroke-width="2"/>'+text(x,y+6,label,17,width=5)
        else:b+=box(x-90,y-35,180,70,label,'external' if kind=='host'else 'process')
    register(k,title,'网络拓扑',b,1200,615,caption or '圆形为路由节点，矩形为主机或标明的交换设备；地址与权值按本例定义。')

tree('network-map','互联网的边缘与核心','互连网络',['边缘：主机与进程','接入：连接到边缘','核心：网络与路由','链路：比特传输'])
b=titlebar('分层体系对照','横向表示职责映射；并非三套协议同时套用。')
for x,name,layerset in [(40,'OSI七层',['应用','表示','会话','运输','网络','链路','物理']),(420,'五层教学',['应用','运输','网络','链路','物理']),(800,'TCP/IP四层',['应用','运输','网际','网络接口'])]:
    b+=text(x+120,100,name,20,weight='600')
    for i,l in enumerate(layerset):b+=box(x,130+i*62,250,52,l)
register('layers','OSI、五层与TCP/IP四层','层次对照',b,1100,635)
grid('protocol-service','协议与服务的两个方向',[('横向：协议','对等层实体的消息、语法、语义和时序'),('纵向：服务','本层通过接口向上层提供能力'),('本例','TCP两端按协议交互；应用使用字节流服务')])
b=titlebar('逐层封装与解封装','首部H与尾部T是示意；每层并非都有同样的尾部。')
for i,(label,pieces)in enumerate([('应用',['数据']),('运输',['TCP/UDP H','数据']),('网络',['IP H','运输PDU']),('链路',['MAC H','IP数据报','FCS'])]):
    y=115+i*105;b+=text(110,y+35,label,19)
    for j,s in enumerate(pieces):b+=box(260+j*230,y,220,65,s)
register('encap','数据封装示意','封装图',b,1100,580)
grid('switching','三种交换方式的比较',[('电路交换','先建立/分配通信资源，再持续发送'),('报文交换','整份报文收到后存储转发'),('分组交换','报文分组，逐分组存储转发并可流水')])
b=titlebar('三段链路、四个分组的流水时间格','每格为一个分组发送时间L/R；忽略传播、处理与排队。')
for row in range(3):
    b+=text(100,160+row*105,'链路'+str(row+1),18)
    for j in range(4):b+=rect(220+(j+row)*125,120+row*105,120,70,'#d5e9e3',TEAL,4)+text(280+(j+row)*125,164+row*105,'P'+str(j+1),20)
b+=text(630,515,'完成时间=(3+4−1)L/R=6L/R',20,width=45)
register('pipeline','存储转发的分组流水','时间格图',b,1100,560)
b=titlebar('发送时延与传播时延','例：12000 bit，10 Mbit/s，2000 km，传播速度2×10⁸m/s。')
b+=line(230,110,230,450,GRAY,marker='')+line(850,110,850,450,GRAY,marker='')+text(230,95,'发送端',18)+text(850,95,'接收端',18)
b+=line(230,150,850,330)+line(230,210,850,390)+text(535,230,'首比特传播10 ms',17,width=26)+text(540,350,'末比特到达11.2 ms',17,width=26)+text(95,180,'发送\n1.2 ms',17,width=9)+text(945,365,'接收\n1.2 ms',17,width=9)
register('delay-time','发送与传播的时空图','时空示意',b,1100,510,'为便于阅读，图上位置非线性时间刻度。首末比特之间包含12000 bit的发送过程，两个时延不能互换。')
grid('bdp','同一链路的两种管道长度',[('单向传播','100 Mbit/s ×20 ms=2 Mbit'),('往返窗口','100 Mbit/s ×40 ms=4 Mbit'),('字节换算','2 Mbit=250000 byte；并非2 MiB')])
tree('standards-map','按问题选择知识层次','本科网络原理',['体系与服务','信号与链路','地址与转发','进程与应用'])
grid('duplex','通信方向的区别',[('单工','A只能向B传送'),('半双工','A与B轮流发，不同时'),('全双工','两方向可以同时传输')])
fields('signal-wave','每码元8种状态的映射例',[[(format(i,'03b'),3)for i in range(8)]],caption='每个候选码元代表3 bit；2400 baud的理想信息速率为7200 bit/s。图是映射表，不把8个状态当同时发送的8个码元。')
grid('capacity-compare','两种容量约束',[('奈氏','理想无噪声：2B log₂M'),('香农','给定噪声：B log₂(1+S/N)'),('共同检查','Hz、baud、bit/s与dB单位分别处理')])
curve('shannon-curve','B=3000Hz时的香农容量',[(d,3000*math.log2(1+10**(d/10))/1000)for d in range(0,41,2)],'信噪比（dB）','容量（kbit/s）','仅适用于本图固定带宽及所述信道模型，不代表任意调制都可达到该上界。',yticks=[0,20,40])
b=titlebar('编码波形：101100','约定：曼彻斯特1中点低→高；差分曼彻斯特0位开始跳变，初始高。')
bits=[1,0,1,1,0,0]
for row,label in enumerate(['NRZ-L','曼彻斯特','差分曼彻斯特']):
    yy=155+row*145;b+=text(105,yy,label,17,width=10)
    if row==0:levels=[v for bit in bits for v in [bit,bit]]
    elif row==1:levels=[v for bit in bits for v in ([0,1]if bit else[1,0])]
    else:
        levels=[];state=1
        for bit in bits:
            if bit==0:state=1-state
            levels+=[state,1-state];state=1-state
    pts=[]
    for j,v in enumerate(levels):
        x=270+j*60;y=yy+(-28 if v else 28)
        if pts:pts.append((x,pts[-1][1]))
        pts.extend([(x,y),(x+60,y)])
    b+=path('M'+' L'.join(f'{x},{y}'for x,y in pts),TEAL,marker='',width=3)
    for j,bit in enumerate(bits):
        b+=line(270+j*120,yy-44,270+j*120,yy+44,'#dbe3eb',True,marker='')
        if row==0:b+=text(330+j*120,95,str(bit),19)
register('encoding','三种线路编码的同一比特串','波形图',b,1100,575)
b=titlebar('调制波形与16-QAM星座：完成样例','二进制串1011；每格一个码元，边界虚线仅用于读图，示意不含滤波。')
for row,label in enumerate(['ASK / OOK','2-FSK','BPSK']):
    yy=155+row*120;b+=text(105,yy,label,18,width=13)
    for j,bit in enumerate([1,0,1,1]):
        x0=260+j*185
        b+=line(x0,yy-40,x0,yy+40,'#dbe3eb',True,marker='')
        if row==0:b+=text(x0+92,105,str(bit),18)
        points=[]
        for t in range(81):
            phase=2*math.pi*(t/80)*(2 if row==1 and bit else 1)+(math.pi*bit if row==2 else 0)
            amp=0 if row==0 and not bit else 30
            points.append((x0+t/80*185,yy-amp*math.sin(phase)))
        b+=path('M'+' L'.join(f'{x:.1f},{y:.1f}'for x,y in points),TEAL,marker='',width=2)
b+=text(530,485,'OOK：1有载波、0无载波；FSK：1双频、0单频；BPSK：1反相、0同相。',17,width=85)
b+=line(230,660,550,660,GRAY)+line(390,795,390,520,GRAY)
for i in [-3,-1,1,3]:
    b+=text(390+i*40,814,str(i),15,width=4)+text(210,660-i*40+5,str(i),15,width=4)
    for q in [-3,-1,1,3]:
        b+=f'<circle cx="{390+i*40}" cy="{660-q*40}" r="6" fill="{TEAL}"/>'
b+=text(560,665,'I',18)+text(395,510,'Q',18)
b+=text(790,555,'16个点 → 每码元4 bit',23,weight='600',width=25)
b+=text(790,610,'示例映射：I、Q各占2 bit',18,width=30)
b+=text(790,650,'00→−3；01→−1；11→+1；10→+3',17,width=35)
b+=text(790,700,'1111 → (I,Q)=(+1,+1)',20,width=30)
b+=text(790,750,'4000 baud → 理想映射16000 bit/s',18,width=35)
register('modulation','ASK、FSK、PSK波形与QAM星座','波形与星座图',b,1100,850,'本图给出自己的0/1、相位及Gray映射约定；不同约定不影响原理。星座坐标为归一化幅度，不代表真实电压、噪声容限或无冗余的业务吞吐。')
grid('media','传输媒体与损伤',[('铜线','衰减、干扰；双绞与屏蔽改善条件'),('光纤','光信号、单模/多模、色散'),('无线','共享空间、多径、遮挡与干扰')])
b=titlebar('FDM与TDM：不同资源维度','矩形区是分配给用户的资源，不是报文字段。')
for i,label in enumerate(['A','B','C','D']):
    b+=rect(100,135+i*65,380,50,['#e2ecfa','#d4e9e1','#f4e9d4','#e9dff3'][i],GRAY,0)+text(290,168+i*65,label,18)
    for j in range(3):b+=rect(610+(i+j*4)*32,135,30,245,['#e2ecfa','#d4e9e1','#f4e9d4','#e9dff3'][i],GRAY,0)
b+=text(290,450,'FDM：频带并列，时间上同时',18,width=30)+text(810,450,'TDM：同频带，时间片轮流',18,width=29)
register('multiplex','频分与固定时分资源图','复用图',b,1100,510)
grid('cdma','四码片正交计算',[('码A','(+1,+1,+1,+1)，发1'),('码B','(+1,−1,+1,−1)，发0'),('接收S','A−B=(0,2,0,2)'),('解A','S·A/4=+1'),('解B','S·B/4=−1'),('关键条件','同步、理想正交及归一化幅度')])
grid('access','三类宽带接入原理',[('ADSL','铜线与频带组织，上下行可不对称'),('HFC','光纤＋同轴，接入段共享'),('PON','无源分光、点到多点、上行协调')])
fields('framing','成帧与协议数据单元',[[('帧边界/首部',8),('载荷',16),('FCS/边界',8)]],caption='此图只表示逻辑组成，8/16等宽度为绘图布局比例，不是任何具体协议的真实字段长度。真实帧格式见以太网与PPP图。')
grid('bit-stuff','比特填充的完整例子',[('载荷原串','01111110'),('发送填充','011111010；在5个连续1后插0'),('接收还原','删除填充0，恢复01111110')])
grid('byte-stuff','异步PPP转义字节例',[('原始载荷','41 7E 7D'),('编码后','41 7D 5E 7D 5D'),('解码后','41 7E 7D；不保留转义字节')])
b=titlebar('CRC模2长除法','D=1101011011；G=10011；r=4；逐步异或，不做整数减法。')
D='1101011011';G='10011';arr=list(map(int,D+'0000'));g=list(map(int,G));records=[]
for i in range(len(D)):
    if arr[i]:
        before=''.join(map(str,arr));
        for j,v in enumerate(g):arr[i+j]^=v
        records.append((i,before,'0'*i+G+'0'*(len(arr)-i-len(G)),''.join(map(str,arr))))
for i,(pos,before,op,after)in enumerate(records):
    y=110+i*90;b+=text(60,y+20,f'第{i+1}步',17,'start')+text(500,y,before,21,width=30)+text(500,y+28,'⊕ '+op,21,width=32)+text(885,y+20,after,18,width=28)
b+=text(570,125+len(records)*90,'余数1110；发送11010110111110',21,width=45)
register('crc-division','CRC的逐步异或结果','模2除法图',b,1200,185+len(records)*90)
grid('error-codes','检错、纠错和反馈',[('奇偶','1位奇偶校验检出奇数位错误'),('CRC','按生成式检查余数，不自动纠错'),('纠错码','利用码间距离纠正限定范围错误'),('ARQ','检错＋确认＋超时重传')],cols=2)
timing('stop-wait','停止等待：正常确认',['发送方','接收方'],[(0,1,'DATA帧0'),(1,0,'ACK0：确认到帧0','return'),(0,1,'DATA帧1'),(1,0,'ACK1','return')])
timing('ack-loss','确认丢失：去重后重新确认',['发送方','接收方'],[(0,1,'DATA0'),(1,0,'ACK0丢失','lost'),(0,1,'超时后重发DATA0'),(1,0,'丢弃重复内容并重发ACK0','return'),(0,1,'继续DATA1')])
timing('gbn','GBN：失序不缓存，回退重传',['发送方','接收方'],[(0,1,'DATA0'),(1,0,'ACK0','return'),(0,1,'DATA1丢失','lost'),(0,1,'DATA2（不接收）'),(1,0,'重复ACK0','return'),(0,1,'超时后重发1、2及后续未确认帧')])
timing('sr','SR：缓存失序帧，仅补缺口',['发送方','接收方'],[(0,1,'DATA0'),(0,1,'DATA1丢失','lost'),(0,1,'DATA2（缓存）'),(1,0,'单独确认2','return'),(0,1,'重传DATA1'),(1,0,'确认1；按序交付1、2','return')])
b=titlebar('3位序号的窗口限制','典型GBN接收窗口1；SR假定双方窗口等大。')
for i in range(8):b+=box(75+i*125,150,110,65,str(i))
b+=rect(75,245,7*125-15,50,'#dbe8f8',BLUE,4)+text(500,278,'GBN发送窗口最多7',19,width=40)
b+=rect(75,335,4*125-15,50,'#d6eee6',TEAL,4)+text(315,367,'SR等大窗口最多4',19,width=28)
register('sequence-window','GBN与SR窗口范围','窗口图',b,1150,440)
fields('ppp-frame','PPP未压缩常见帧字段',[[('标志',8),('地址',8),('控制',8),('协议',16)],[('信息（可变）',32)],[('FCS常见16',16),('标志',8)]],caption='每行按阅读分组单独排版，不要求行长相同。未压缩常见地址FF、控制03；协议和FCS有协商及选项差异。')
flow('ppp-process','PPP阶段关系',['链路不可用','LCP协商','可选认证','NCP配置','网络层通信'],caption='概念过程，不将PPP误画成具备序号与ARQ的可靠数据链路。关闭与失败可退回相应阶段。')
fields('ethernet-frame','基本未标记Ethernet II帧',[[('目的MAC',48),('源MAC',48),('类型',16)],[('数据及填充：46—1500 byte',32)],[('FCS：4 byte',32)]],caption='总长64—1518 byte；前导码7 byte和SFD 1 byte未计入。中间整行是可变载荷示意，非32 bit载荷。')
fields('mac-address','48位MAC与首字节最低位',[[('首字节',8),('余下5字节',40)]],caption='首字节的I/G位区分个体/组地址，U/L位区分全局/本地管理。比特显示顺序与实际发送位序需依规则区分。')
b=titlebar('共享链路最坏碰撞：往返传播尺度','单向τ=25.6μs；10Mbit/s时2τ对应512bit发送时间。')+text(230,105,'站A',18)+text(860,105,'站B',18)+line(230,130,230,480,GRAY,marker='')+line(860,130,860,480,GRAY,marker='')
b+=line(230,150,860,300)+line(860,280,230,435,RED)+text(535,195,'A先发送，信号传播',17,width=30)+text(535,390,'B几乎到达前发送，碰撞信息返回',17,width=38)+text(230,530,'A需仍在发送：Tf≥2τ',18,width=30)
register('collision','争用期与最短帧的时空关系','时空示意',b,1100,580)
grid('backoff','截断二进制指数退避的例子',[('第1次碰撞','r∈{0,1}'),('第3次碰撞','r∈{0,…,7}'),('第10次以后截断','指数通常不再超过10；时隙依协议口径')])
topology('switch-learning','交换机三端口自学习样例',{'a':(180,180,'A / p1','host'),'s':(600,300,'二层交换机','switch'),'b':(1000,180,'B / p2','host'),'c':(600,520,'C / p3','host')},[('a','s','源A从p1到达'),('b','s','B从p2响应'),('c','s','C从p3到达')],caption='表项依次学习A→p1、B→p2、C→p3。首次未知目的泛洪，之后按目的MAC单播或过滤。')
topology('bridge-loop','二层活动环路与生成树目的',{'a':(220,180,'交换机S1','switch'),'b':(940,180,'交换机S2','switch'),'c':(580,480,'交换机S3','switch')},[('a','b','活动链路'),('b','c','活动链路'),('c','a','环路边')],caption='广播帧可在环中反复传播。生成树等机制选择无环活动路径；不表示所有物理冗余都要拆掉。')
grid('vlan','同物理网络中的两个广播域',[('VLAN10','A、B，广播限本VLAN'),('VLAN20','C、D，广播限本VLAN'),('互通','需要适当三层转发，VLAN不等于加密')])
flow('ethernet-evolution','以太网演进中的不变与变化',['共享半双工','交换式连接','全双工链路','更高速率与媒体'],caption='演进示意，不把现代全双工链路继续解释为CSMA/CD争用。')
grid('datagram-service','数据报与虚电路服务',[('数据报','逐份独立寻址、路径可变'),('虚电路','建立逻辑路径及状态'),('IP','无连接尽力而为；可靠性可由上层另建')])
fields('ipv4-bits','IPv4地址与前缀示意',[[('网络前缀',26),('主机部分',6)]],caption='以/26为例，32 bit共64个地址；普通子网常用62个主机地址，/31与/32另有特殊口径。')
b=titlebar('192.0.2.130/26：最后一字节的按位与','130=10000010；192=11000000；前两位保留，后六位清零。')
for y,label,arr in [(130,'IP最后字节','10000010'),(245,'掩码最后字节','11000000'),(360,'网络最后字节','10000000')]:
    b+=text(135,y+35,label,17,width=12)
    for i,ch in enumerate(arr):b+=box(290+i*85,y,78,65,ch,color=BLUE if i<2 else TEAL)
b+=text(620,500,'网络128；广播191；传统可用129—190',20,width=55)
register('subnet-bits','子网边界的二进制完成样例','地址位图',b,1100,555)
b=titlebar('VLSM：完整/24的分配','地址空间192.0.2.0—255；按需求从大到小，起点对齐。')
x=50
for start,size,label in [(0,128,'100台：/25'),(128,64,'50台：/26'),(192,32,'20台：/27'),(224,32,'剩余/27')]:
    w=size/256*1000;b+=rect(x,190,w,130,'#e8f2f9',BLUE,0)+text(x+w/2,230,label,16,width=w/17-1)+text(x+w/2,285,f'{start}—{start+size-1}',16,width=w/17-1);x+=w
register('vlsm','VLSM地址区块样例','地址区块图',b,1100,400)
tree('aggregation','两个/25的对齐聚合','192.0.2.0/24',['192.0.2.0/25','192.0.2.128/25'],caption='恰好连续且按/24对齐，共同前24位相同。不是任意两个地址块均可无额外覆盖地聚合。')
tree('prefix-match','目的192.0.2.150的多重匹配','选择最长匹配/26 → R3',['默认/0：匹配','192.0.2/24：匹配','192.0.2.128/25：匹配','192.0.2.128/26：匹配'])
fields('ipv4-header','IPv4基本首部：每行32bit',[[('版本',4),('IHL',4),('DS/ECN',8),('总长度',16)],[('标识',16),('标志',3),('片偏移',13)],[('TTL',8),('协议',8),('首部校验和',16)],[('源地址',32)],[('目的地址',32)]],caption='无选项时20 byte；IHL乘4为首部字节数；总长含首部；片偏移按8 byte。')
grid('ip-fragments','4000byte数据报分片结果',[('片1','载荷1480；总长1500；偏移0；MF=1'),('片2','载荷1480；总长1500；偏移185；MF=1'),('片3','载荷1020；总长1040；偏移370；MF=0')])
timing('arp','ARP请求广播、应答通常单播',['源A','本地网关'],[(0,1,'谁有192.0.2.1？本地广播'),(1,0,'192.0.2.1对应网关MAC','return'),(0,1,'帧目的=网关MAC；IP目的=远端B')])
topology('next-hop','端到端IP与逐跳链路地址',{'a':(180,300,'A 192.0.2.10','host'),'r':(600,300,'路由R','router'),'b':(1020,300,'B 198.51.100.20','host')},[('a','r','帧A→R入接口'),('r','b','帧R出接口→B')],caption='无NAT等改写时，IP源A/目的B保持；不同链路重建MAC帧，TTL等转发字段更新。')
timing('icmp','TTL耗尽与ICMP反馈',['源主机','路由器'],[(0,1,'IP数据报：TTL=1'),(1,0,'不继续转发；返回Time Exceeded','return')])
timing('dhcp','DHCP初次租约的四消息',['客户端','DHCP服务器'],[(0,1,'Discover（初始可广播）'),(1,0,'Offer','return'),(0,1,'Request'),(1,0,'ACK：租约与配置','return')],caption='IPv4常见初次获取过程；UDP客户端68/服务器67。续租、重绑定及中继场景另有条件。')
fields('ipv6-header','IPv6基本首部的逻辑字段',[[('版本',4),('流量类',8),('流标签',20)],[('有效载荷长度',16),('下一个首部',8),('跳数限制',8)],[('源地址：128bit（实际跨四个32bit行）',128)],[('目的地址：128bit（实际跨四个32bit行）',128)]],caption='地址行在此压缩高度显示，基本首部总长40 byte；不是把每个128bit地址误作32bit。')
grid('ipv6-address','IPv6压缩的可逆例子',[('原地址','2001:0db8:0000:0000:0000:0000:0000:0001'),('压缩','2001:db8::1'),('约束','双冒号只能使用一次，保证唯一还原')])
grid('transition','IPv4与IPv6的三类互通思路',[('双栈','节点支持两种协议'),('隧道','一个协议数据报装入另一协议载荷'),('转换','按规则映射协议与相关字段')])
grid('nat-table','NAPT状态表完成样例',[('内部端点1','10.0.0.2:5000 → 203.0.113.1:40001'),('内部端点2','10.0.0.3:5000 → 203.0.113.1:40002'),('返回分用','根据映射找到内网端点，不只看公网地址')])
grid('distance-vector','X到Z的邻居代价比较',[('经A','X-A=2，A-Z=4，总6'),('经B','X-B=5，B-Z=1，总6'),('结论','两条等价最优；若X-B=6则经A唯一最优')])
topology('dijkstra','Dijkstra完整带权图',{'a':(170,300,'A','router'),'b':(485,150,'B','router'),'c':(485,450,'C','router'),'d':(950,300,'D','router')},[('a','b','2'),('a','c','5'),('b','c','1'),('b','d','4'),('c','d','1')],caption='无向、非负边权；A起点距离依次确定A0、B2、C3、D4；到D的下一跳B。')
topology('as-routing','域内与域间路由的边界',{'a':(200,200,'AS1 / IGP','host'),'b':(950,200,'AS2 / IGP','host'),'c':(580,470,'AS3 / IGP','host')},[('a','b','BGP及策略'),('b','c','BGP及策略'),('a','c','域间路径')],caption='节点代表自治系统，不是单台路由器；各AS内部可采用RIP/OSPF等IGP。')
tree('multicast','三种交付范围','发送者的数据',['单播：单个目标','广播：规定广播域','组播：组成员集合'])
grid('qos','服务质量关注的不同量',[('吞吐','持续可交付的数据量'),('时延与抖动','等待尺度及其变化'),('丢失','丢弃比例和应用影响'),('资源机制','分类、调度、整形、准入')],cols=2)
tree('ports','运输层复用与分用','多个应用进程',['TCP端口空间','UDP端口空间','IP层承载','本地应用端点'])
fields('udp-header','UDP基本首部8byte',[[('源端口',16),('目的端口',16)],[('长度',16),('校验和',16)]],caption='UDP长度包括8byte首部及数据；校验计算使用伪首部，但伪首部不是此处真实发送字段。')
grid('checksum','16位反码和的回卷例',[('相加','FFFF +0001=10000'),('回卷','低16位0000 +高位1=0001'),('取反','校验和FFFE；再连同数据校验得到FFFF')])
fields('tcp-header','TCP基本首部的主要字段',[[('源端口',16),('目的端口',16)],[('序号',32)],[('确认号',32)],[('数据偏移',4),('保留',4),('控制标志',8),('窗口',16)],[('校验和',16),('紧急指针',16)]],caption='基本20byte；此为经典教材字段分组，控制位及保留位的具体分配需按协议版本。选项另加，数据偏移以4byte计。')
b=titlebar('TCP字节序号与ACK的完整例子','ISN=1000；本图不带SYN数据；每格长度在标签中说明。')
for x,w,t in [(65,155,'SYN\n序号1000'),(240,510,'500byte数据\n1001—1500'),(775,200,'FIN\n序号1501')]:b+=box(x,180,w,120,t)
b+=text(320,385,'SYN后ACK1001',18,width=25)+text(680,385,'数据后ACK1501',18,width=25)+text(890,455,'FIN后ACK1502',18,width=25)
register('tcp-sequence','TCP字节序号与控制占号','字节序号图',b,1100,520)
timing('tcp-loss','累计ACK停留在缺失字节处',['发送端','接收端'],[(0,1,'1001—1100'),(1,0,'ACK1101','return'),(0,1,'1101—1200丢失','lost'),(0,1,'1201—1300（可缓存）'),(1,0,'仍ACK1101：缺口未补','return')],caption='本图仅产生一次由该失序段触发的重复ACK示意，不把它直接算作三次重复ACK事件。')
grid('rto','RTT平滑计算完成样例',[('旧状态','SRTT100ms，偏差20ms'),('样本','R=140ms，α=1/8，β=1/4'),('新状态','SRTT105ms，偏差25ms'),('核心式','105+4×25=205ms；完整规范仍含下限等')],cols=2)
b=titlebar('TCP窗口：可新发量要扣除在途数据','rwnd=6000，cwnd=4000，已有2500byte未确认。')
b+=rect(80,190,900,100,'white',BLUE,0)+rect(80,190,562.5,100,'#e2e9f7',BLUE,0)+rect(642.5,190,337.5,100,'#d8eee6',TEAL,0)+text(350,245,'已在途2500byte',19,width=28)+text(805,245,'可新发1500byte',19,width=20)+text(540,390,'有效额度4000=min(rwnd,cwnd)',20,width=45)
register('tcp-windows','流量与拥塞窗口共同限制','窗口图',b,1100,470)
timing('zero-window','零窗口更新丢失与探测',['发送端','接收端'],[(1,0,'通告rwnd=0','return'),(1,0,'窗口重新打开的更新丢失','lost'),(0,1,'持久机制窗口探测'),(1,0,'通告当前窗口','return')])
grid('congestion-causes','网络拥塞与接收方流控',[('网络拥塞','队列、链路及转发资源不足'),('接收流控','接收缓冲及处理能力有限'),('发送约束','综合cwnd、rwnd及已在途量')])
curve('congestion-curve','理想RTT轮次：慢开始到拥塞避免',[(i+1,v)for i,v in enumerate([1,2,4,8,9,10,11,12])],'RTT轮次','cwnd（MSS）','初始1，ssthresh=8；本图采用达到阈值转线性增长的教学模型，无丢失，无接收窗口限制。',xticks=[1,4,8],yticks=[0,4,8,12])
curve('reno-events','超时后的教学窗口变化',[(i+1,v)for i,v in enumerate([8,9,10,11,12,1,2,4,6,7,8])],'RTT轮次（第5轮后超时）','cwnd（MSS）','超时前cwnd12，阈值置6，下一轮重置1；跨阈值截至6是本图演示约定，不是完整TCP实现。',yticks=[0,1,6,12])
timing('tcp-handshake','TCP三次握手的占号',['A（ISN1000）','B（ISN4000）'],[(0,1,'SYN，seq1000'),(1,0,'SYN+ACK，seq4000 ack1001','return'),(0,1,'ACK，seq1001 ack4001')])
timing('tcp-close','四段式正常关闭与半关闭',['主动A','被动B'],[(0,1,'FIN，seq1501'),(1,0,'ACK1502；B仍可发送','return'),(1,0,'B完成发送后FIN','return'),(0,1,'确认B的FIN；A进入TIME-WAIT')],caption='此图选择四段式场景；ACK与FIN可合并。B的FIN序号需根据其实际数据流另计，不能直接借用A的序号。')
b=titlebar('TCP典型状态路径（选择主路径）','两列分别是主动/被动关闭；省略同时打开等非本例分支。')
left=['ESTABLISHED','FIN-WAIT-1','FIN-WAIT-2','TIME-WAIT','CLOSED'];right=['ESTABLISHED','CLOSE-WAIT','LAST-ACK','CLOSED']
for x,arr in [(100,left),(700,right)]:
    for i,t in enumerate(arr):b+=box(x,110+i*110,300,70,t);b+=line(x+150,180+i*110,x+150,220+i*110)if i<len(arr)-1 else ''
b+=text(550,665,'TIME-WAIT典型等待2MSL；CLOSE-WAIT等待本地应用关闭。',18,width=65)
register('tcp-states','TCP主路径状态图','状态图',b,1150,720)
grid('ecn','ECN标记与响应链',[('端点能力','按协议协商具备ECN能力'),('网络标记','拥塞可用CE标记通知'),('接收反馈','按TCP相应机制反馈标记'),('发送响应','仍执行拥塞响应，不因标记免于控制')],cols=2)
grid('app-architecture','应用的三个比较维度',[('角色','客户—服务器或P2P'),('服务需求','可靠性、时延、吞吐与边界'),('消息规则','请求、响应、状态与次序')])
tree('dns-tree','DNS层次与委派','根区域',['顶级域示意：test','顶级域示意：org','顶级域示意：cn'],caption='层次示意，不表示根服务器存放所有主机地址；实际权威区域与域名层次不必一一等同。')
timing('dns-sequence','递归解析器代客户端迭代查询',['客户端','递归解析器','根/TLD','权威服务器'],[(0,1,'请求解析a.example.test'),(1,2,'逐级查询及取得委派'),(2,1,'返回下一权威线索','return'),(1,3,'查询目标记录'),(3,1,'权威回答/TTL','return'),(1,0,'返回结果并缓存','return')],caption='根/TLD合为一条参与者带仅为压缩布局；并非同一物理服务器。客户端递归请求与解析器迭代分别标明。')
grid('http-message','HTTP/1.1文本消息示例',[('请求行','GET /a HTTP/1.1'),('请求首部','Host: example.test'),('响应行','HTTP/1.1 200 OK'),('响应信息','首部、空行及按消息边界规定的实体')],cols=2)
timing('http-sequence','HTTP/1.x基础请求响应',['客户端','服务器'],[(0,1,'在已建立的相应连接上发送GET'),(1,0,'状态、首部与实体','return'),(0,1,'后续对象请求（持续连接例）'),(1,0,'后续响应','return')])
grid('http-versions','版本与运输关系',[('HTTP/1.1','持续连接，常见TCP承载'),('HTTP/2','多路复用与二进制帧，常见TCP'),('HTTP/3','QUIC承载，常见UDP；不加TCP握手')])
timing('cache-validation','缓存条件验证：未改变的表示',['客户端缓存','源服务器'],[(0,1,'带验证条件的请求'),(1,0,'304：不重复发送完整实体','return')],caption='新鲜缓存可不发验证请求；本图是需要验证且资源未改变的场景。')
timing('ftp','FTP控制与数据是不同连接',['客户端','FTP服务器'],[(0,1,'控制连接：命令（典型21）'),(1,0,'协商数据模式/端点','return'),(0,1,'按被动模式建立数据连接'),(1,0,'文件数据（方向依操作）','return')])
flow('mail','电子邮件的逻辑路径',['发送用户代理','发送邮件服务器','接收邮件服务器','接收用户代理'],caption='提交/中继通常涉及SMTP，读取可用POP3/IMAP；Webmail浏览器访问又有HTTP/HTTPS，角色不可互换。')
grid('p2p-cdn','分发下界完成例',[('客户服务器','max(10×100/20，100/10)=50s'),('P2P','max(100/20，100/10，1000/40)=25s'),('限定','理想下界，不是现实完成时间保证')])
timing('snmp','管理者、代理与MIB对象',['管理者','代理及MIB'],[(0,1,'Get：读取对象'),(1,0,'Response：结果','return'),(1,0,'事件通知（示意）','return')])
grid('playout','播放缓冲的取舍',[('到达抖动','分组间隔不规则'),('缓冲','先积累再按播放节奏取用'),('代价','减少部分抖动但增加端到端等待')])
grid('security-goals','四类安全目标',[('保密','未授权者不能读内容'),('完整','检测未授权改变'),('认证','核验身份或来源'),('可用','服务在需要时可获得')],cols=2)
flow('symmetric','共享密钥保护的基本关系',['A持有K','按算法及模式加密','密文经不可信链路','B用K解密'],caption='需要安全管理和分配K；算法公开并不等于密钥公开。')
grid('public-key','RSA玩具算例',[('参数','p5、q11、n55、φ40、e3、d27'),('加密','m7 → 7³mod55=13'),('解密','13²⁷mod55=7；无安全填充，仅为算术')])
timing('dh-exchange','Diffie–Hellman小数值练习',['A：a=6','B：b=15'],[(0,1,'p23,g5；公开A=8'),(1,0,'公开B=19','return'),(0,1,'双方各自得共享值2；不发送秘密a/b')],caption='最后一行用于说明计算结果，不表示真实协议发送共享秘密；未认证的交换不能阻止中间人。')
grid('hash-mac','四类完整性相关机制',[('CRC','无秘密，面向传输错误'),('散列','无密钥，摘要不能单独证明来源'),('MAC','共享秘密，认证完整性'),('签名','私钥生成，公钥验证')],cols=2)
flow('signature','签名与验证的分工',['消息及规定表示','私钥生成签名','消息＋签名','公钥验证'],caption='签名不自动隐藏消息；公钥身份绑定需要证书等信任机制。')
tree('certificate-chain','证书信任链示意','受信任根公钥',['验证中间CA证书','再验证服务器证书','检查名字、期限及用途'],caption='本图列出验证步骤，不把所有CA和服务器画成同一级签发关系；实际链按签名依次连接。')
timing('tls','TLS1.3常见完整握手概念',['客户端','服务器'],[(0,1,'ClientHello与密钥交换材料'),(1,0,'ServerHello及协商材料','return'),(1,0,'受保护的证书、签名及Finished','return'),(0,1,'验证后Finished'),(0,1,'保护后的应用数据')],caption='普通服务器证书认证的概念图，省略可选分支；并非对所有TLS版本都相同。')
fields('ipsec','隧道封装的逻辑组成',[[('外层IP',1),('保护信息',1),('内层IP数据报',3)]],caption='框宽只表示结构比例，非1/1/3bit的协议字段；实际长度由AH/ESP、算法和模式决定。')
grid('firewall','安全机制各自的边界',[('包过滤','地址、端口等字段规则'),('状态检测','结合会话状态'),('应用代理','理解相应应用语义'),('检测/防御','发现异常不等于证明没有攻击')],cols=2)
grid('wireless','无线环境的三类影响',[('衰减与遮挡','信号质量随传播环境变化'),('多径与干扰','影响接收判决'),('共享与移动','需要协调接入及变化的位置关系')])
topology('wlan-bss','两个BSS通过分配系统形成扩展',{'a':(170,160,'STA A','host'),'p':(400,320,'AP1','switch'),'q':(820,320,'AP2','switch'),'b':(1050,160,'STA B','host')},[('a','p','无线链路'),('p','q','分配系统'),('q','b','无线链路')],caption='图示基础设施型网络。BSS/ESS是逻辑组织，不代表所有链路具有相同媒体。')
grid('wifi-frame','802.11地址角色示例',[('STA→AP','接收者可为AP，最终目的可在分配系统另一端'),('多个地址字段','可区分收发与源/目的角色'),('核对条件','按To DS/From DS与帧类型解释，不能强套以太网两地址')])
flow('csma-ca','经典DCF接入条件关系',['侦听媒体','满足间隔','随机退避/忙时冻结','发送数据','等待链路ACK'],caption='此图是机制概览；带时间的冻结示例见下一图，不把流程箭头当精确时序。')
b=titlebar('退避计数冻结的完成示例','初始计数4；空闲时按时隙递减，忙时保持，重新满足间隔后继续。')
for i,(lbl,color)in enumerate([('4',TEAL),('3',TEAL),('2',TEAL),('忙：冻结2',RED),('忙：仍2',RED),('2',TEAL),('1',TEAL),('0：发送',TEAL)]):b+=box(30+i*135,170,125,90,lbl,color=color)
b+=text(565,390,'空闲时隙与忙区间为教学片段；并不表示忙区间也是一个固定退避时隙。',17,width=70)
register('wifi-backoff','无线退避冻结示意','时间格图',b,1150,460)
topology('hidden','隐藏站：A与C听不到彼此',{'a':(170,300,'A','host'),'b':(600,300,'B接收者','host'),'c':(1030,300,'C','host')},[('a','b','A可达B'),('b','c','C可达B')],caption='没有A—C侦听链路：两者可能同时向B发送并在B处冲突。')
timing('rts-cts','RTS/CTS/DATA/ACK的基本交换',['发送站A','接收站B'],[(0,1,'RTS'),(1,0,'SIFS后CTS','return'),(0,1,'SIFS后DATA'),(1,0,'SIFS后ACK','return')],caption='相邻发送之间须考虑实际发送、传播与间隔；听到预约者按持续时间设置NAV，不能据此保证所有碰撞消失。')
topology('mobile-ip','经典移动IP转送关系',{'a':(170,160,'通信对端','host'),'h':(550,160,'归属代理','switch'),'m':(950,450,'移动节点','host')},[('a','h','发往归属地址'),('h','m','隧道至转交地址'),('a','m','优化路径视方案而定')],caption='逻辑地址和当前位置分开。此为经典模型，不直接等同现代全部蜂窝网络架构。')
tree('cellular','蜂窝网络逻辑角色','移动通信',['终端与无线接入','小区与基站','核心网与移动管理','外部网络与应用'])
tree('sdn','SDN的控制与转发抽象','应用与策略',['控制器：逻辑控制','南向接口','转发设备：匹配动作'],caption='分工概览，三块不是同层并行替代关系；具体控制器到设备交互见流表图。')
timing('flow-table','表未命中后上送控制器的教学场景',['转发设备','控制器'],[(0,1,'未命中：按策略上送'),(1,0,'安装规则/指定动作','return'),(0,1,'后续状态或事件报告')],caption='本图明确采用上送模型；未命中行为不是所有流表的统一默认。')
grid('nfv','NFV的逻辑构成',[('网络功能软件','执行相应网络处理'),('基础设施资源','计算、存储与连接'),('管理编排','组织生命周期及资源，不替代数据转发')])
flow('function-chain','给定顺序的服务功能链',['流量分类','防火墙功能','负载分配功能','目的服务'],caption='仅为逻辑功能顺序，不涉及设备选型和部署实践；改变顺序可能改变语义。')
topology('leaf-spine','两叶两脊的完整连接例',{'s1':(390,160,'脊S1','switch'),'s2':(810,160,'脊S2','switch'),'l1':(300,440,'叶L1','switch'),'l2':(900,440,'叶L2','switch')},[('s1','l1','链路'),('s1','l2','链路'),('s2','l1','链路'),('s2','l2','链路')],caption='两条跨叶路径为L1-S1-L2与L1-S2-L2。几何交叉处不表示额外交换节点；主机接叶的关系见正文。')
grid('datacenter','数据中心网络的三个问题',[('流量模式','东西向与南北向'),('路径与容量','拓扑、多路径与超售'),('机制分工','连接拓扑不自动保证无拥塞')])
grid('newtech-map','新型网络技术的比较',[('SDN','控制与转发抽象、可编程'),('NFV','网络功能软件承载与编排'),('数据中心','大量节点的连接、路径和容量')])
# 对不具备固定字段宽度的概念图采用结构图，不标伪造的bit数。
flow('framing','帧的逻辑组成',['边界及首部','载荷','FCS及结束边界'],caption='逻辑结构示意，没有赋予具体协议字段长度；真实帧格式见PPP与Ethernet图。')
flow('ipsec','隧道的逻辑封装',['外层IP首部','保护相关信息','内层IP数据报'],caption='布局宽度不代表位数，实际长度依AH/ESP、算法和模式。')
timing('dh-exchange','Diffie–Hellman公开值交换',['A：a=6','B：b=15'],[(0,1,'p23,g5；公开值8'),(1,0,'公开值19','return')],caption='双方在本地算得共享值2，不在图中把秘密a、b或共享值当消息发送；未认证会有中间人风险。')
flow('certificate-chain','证书信任链的逐级验证',['信任根公钥','验证中间CA证书','用中间CA验证叶证书','核对身份及用途'],caption='每一步检验签名及约束，并非根直接给所有下级签名。')
flow('sdn','SDN的控制到转发关系',['应用与策略','控制器抽象','南向接口','转发设备匹配动作'],caption='逻辑控制与实际转发分工，控制器可有多个物理实例。')
