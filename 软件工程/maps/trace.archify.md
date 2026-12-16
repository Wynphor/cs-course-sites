# 一条需求怎样追踪到交付证据

R-BOR不仅是一句借书需求，它应连接分析模型、设计决定和验证结果。

@answer scope="本科软件工程教学案例；并非真实借阅业务系统"
@meta locale=zh-CN style=clean

## 活动如何衔接？ {#overview}

@workflow id=main-flow title="一条需求怎样追踪到交付证据"
| step0 | 借阅需求 | backend |
| step1 | 分析模型 | backend |
| step2 | 接口与事务 | backend |
| step3 | 测试证据 | backend |
| step4 | 发布记录 | backend |
| step0 > step1 | |
| step1 > step2 | |
| step2 > step3 | |
| step3 > step4 | |

@steps id=walkthrough
| note0 | 借阅需求 | 有效读者、少于5本、可借副本。 | main-flow | step0 |
| note1 | 分析模型 | DFD的P1、领域类和借阅交互。 | main-flow | step1 |
| note2 | 接口与事务 | 同一事务生成借阅并更新副本。 | main-flow | step2 |
| note3 | 测试证据 | 正常、上限、重复和竞争请求。 | main-flow | step3 |
| note4 | 发布记录 | 把需求、源版本、制品和报告关联。 | main-flow | step4 |

## 应保存哪些证据？ {#evidence}

| 维度 | 检查方式 |
| --- | --- |
| 依据 | 明确规则、模型及配置版本。 |
| 一致性 | 核对上下游使用相同标识和语义。 |
| 结果 | 把预期、实际与失败证据保留。 |
| 限制 | 说明假设、遗漏和残余风险。 |

## 怎样避免误读？ {#boundary}

此处箭头表示工程活动衔接，不是规范UML消息、DFD数据流或严格单向生命周期。实际工作可以根据反馈回到相关活动。
