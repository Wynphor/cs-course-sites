"""软件工程讲义作者接口（对齐最新版 9 份课件与复习重点文档）。"""
from html import escape as esc

CHAPTERS = []

def chapter(n, title, question, code=None, priority='key', scope_note=''):
    obj = dict(
        n=n,
        code=code or str(n).zfill(2),
        title=title,
        question=question,
        priority=priority,
        scope_note=scope_note,
        sections=[],
    )
    CHAPTERS.append(obj)
    return obj

def p(text):
    return '<p>' + text + '</p>'

def h(title, text):
    return '<h3>' + title + '</h3>' + p(text)

def h3(title):
    return '<h3>' + title + '</h3>'

def ul(items):
    return '<ul>' + ''.join('<li>' + x + '</li>' for x in items) + '</ul>'

def table(headers, rows):
    return (
        '<div class="table-wrap"><table><thead><tr>'
        + ''.join('<th>' + str(x) + '</th>' for x in headers)
        + '</tr></thead><tbody>'
        + ''.join('<tr>' + ''.join('<td>' + str(x) + '</td>' for x in row) + '</tr>' for row in rows)
        + '</tbody></table></div>'
    )

def steps(items):
    return '<ol class="steps">' + ''.join('<li>' + x + '</li>' for x in items) + '</ol>'

def note(text, title='理解与边界'):
    return '<aside class="note"><strong>' + title + '</strong>' + p(text) + '</aside>'

def errata(text, title='课件原稿勘误提示'):
    return '<aside class="note errata"><strong>' + title + '</strong>' + p(text) + '</aside>'

def pitfall(items, title='考场易错与避坑'):
    return '<aside class="note pitfall"><strong>' + title + '</strong>' + ul(items) + '</aside>'

def code(text, lang='伪代码 / PDL'):
    return '<div class="code-label">' + lang + '</div><pre><code>' + esc(text) + '</code></pre>'

def formula(text):
    return '<div class="formula">' + text + '</div>'

def add(
    ch,
    key,
    title,
    lead,
    body,
    figs=(),
    terms=(),
    question='',
    answer='',
    level='考试重点',
    priority='key',
    sources=(),
    interactive='',
    nav='',
):
    if not sources:
        # fallback to chapter's natural courseware source key
        cmap = {1: 'ch1', 2: 'ch2', 3: 'ch3', 4: 'ch4', 5: 'ch5', 6: 'ch6', 7: 'ch7', 8: 'ch10', 9: 'ch11'}
        sources = (cmap.get(ch['n'], 'focus'),)
    ch['sections'].append(
        dict(
            id=key,
            title=title,
            nav=nav or title,
            lead=lead,
            html=body,
            figures=list(figs),
            terms=list(terms),
            question=question or '归纳本节在课件中的核心定义与常见考点。',
            answer=answer or lead,
            level=level,
            priority=priority,
            sources=list(sources),
            interactive=interactive,
        )
    )
