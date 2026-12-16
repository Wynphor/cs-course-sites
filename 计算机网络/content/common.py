"""计算机网络讲义作者接口。正文均在 chapter*.py，图形在 figures.py。"""
from html import escape as esc

CHAPTERS=[]
def chapter(n,title,question):
    obj=dict(n=n,title=title,question=question,sections=[]);CHAPTERS.append(obj);return obj
def p(text): return '<p>'+text+'</p>'
def h(title,text): return '<h3>'+title+'</h3>'+p(text)
def table(headers,rows):
    return '<div class="table-wrap"><table><thead><tr>'+''.join('<th>'+str(x)+'</th>' for x in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(x)+'</td>' for x in row)+'</tr>' for row in rows)+'</tbody></table></div>'
def steps(items): return '<ol class="steps">'+''.join('<li>'+x+'</li>' for x in items)+'</ol>'
def note(text,title='理解与边界'): return '<aside class="note"><strong>'+title+'</strong>'+p(text)+'</aside>'
def code(text,lang='伪代码'): return '<div class="code-label">'+lang+'</div><pre><code>'+esc(text)+'</code></pre>'
def formula(text): return '<div class="formula">'+text+'</div>'
def add(ch,key,title,lead,body,figs=(),terms=(),question='',answer='',level='本科核心',sources=('textbook','ietf'),interactive=''):
    ch['sections'].append(dict(id=key,title=title,lead=lead,html=body,figures=list(figs),terms=list(terms),question=question or '解释本节方法解决什么问题，并说明它的适用边界。',answer=answer or lead,level=level,sources=list(sources),interactive=interactive))
