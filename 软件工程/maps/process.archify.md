# 工程活动如何形成可信的交付

工程活动围绕需求与验证反复衔接；每一步都要形成可检查的产物。

@answer scope="本科软件工程教学案例；并非真实借阅业务系统"
@meta locale=zh-CN style=clean

## 活动如何衔接？ {#overview}

@workflow id=main-flow title="工程活动如何形成可信的交付"
| step0 | 理解问题 | backend |
| step1 | 规定验收 | backend |
| step2 | 选择设计 | backend |
| step3 | 实现与验证 | backend |
| step4 | 运行与反馈 | backend |
| step0 > step1 | |
| step1 > step2 | |
| step2 > step3 | |
| step3 > step4 | |

@steps id=walkthrough
| note0 | 理解问题 | 边界、相关者与规则来自问题证据。 | main-flow | step0 |
| note1 | 规定验收 | 把成功条件写成可验证条目。 | main-flow | step1 |
| note2 | 选择设计 | 用质量场景比较方案与代价。 | main-flow | step2 |
| note3 | 实现与验证 | 把规则落实到代码与检查证据。 | main-flow | step3 |
| note4 | 运行与反馈 | 观察实际效果，评估新变更。 | main-flow | step4 |

## 应保存哪些证据？ {#evidence}

| 维度 | 检查方式 |
| --- | --- |
| 依据 | 明确规则、模型及配置版本。 |
| 一致性 | 核对上下游使用相同标识和语义。 |
| 结果 | 把预期、实际与失败证据保留。 |
| 限制 | 说明假设、遗漏和残余风险。 |

## 怎样避免误读？ {#boundary}

此处箭头表示工程活动衔接，不是规范UML消息、DFD数据流或严格单向生命周期。实际工作可以根据反馈回到相关活动。
