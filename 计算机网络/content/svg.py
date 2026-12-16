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
    n=len(labels);w=max(1000,n*177+40);body=titlebar(title,'概念过程示意 · 协议时序另用带时间方向的时序图')
    for i,s in enumerate(labels):
        x=30+i*177;body+=box(x,115,145,86,s)
        if i<n-1:
            body+=line(x+145,158,x+177,158)
            if edge_labels:body+=text(x+160,108,edge_labels[i],14,width=5)
    loops=set()
    if k in loops:
        body+=path(f'M{30+(n-1)*177+72},201 V250 H102 V201',TEAL,True)+text(w/2,282,'基于结果检视并调整下一轮',15,color=TEAL,width=40)
    register(k,title,'概念过程图',body,w,315 if k in loops else 255,caption)
def tree(k,title,root,children,caption=''):
    n=len(children);w=max(1000,n*205+40);cx=w/2;b=titlebar(title,'分类或包含关系 · 连线不表示执行顺序')+box(cx-110,95,220,65,root)
    b+=line(cx,160,cx,195,marker='')+line(130,195,30+(n-1)*205+100,195,marker='')
    for i,s in enumerate(children):
        x=30+i*205;b+=line(x+100,195,x+100,225,marker='')+box(x,225,200,95,s)
    register(k,title,'分类／层次图',b,w,365,caption)
def grid(k,title,cells,caption='',cols=3):
    w=1100;rows=math.ceil(len(cells)/cols);b=titlebar(title,'比较相邻概念 · 适用条件和例子见正文')
    gap=22;cw=(1040-gap*(cols-1))/cols
    for i,(head,detail) in enumerate(cells):
        x=30+(i%cols)*(cw+gap);y=95+(i//cols)*155;b+=rect(x,y,cw,135,'white','#cbd7e3')+text(x+18,y+29,head,18,'start',TEAL,width=int(cw/19),weight='650')+text(x+18,y+62,detail,16,'start',width=int(cw/17)-1)
    register(k,title,'对照示意',b,w,110+rows*155,caption)

