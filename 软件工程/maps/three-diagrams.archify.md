# 过程设计三图转换与结构化映射路线

把任意一种过程设计图先还原为缩进 PDL，再按 5 种控制结构模板无差错转绘为目标图。

@answer scope="三图转换考核的是控制结构等价性，不是机械复制框线。"
@meta locale=zh-CN style=clean

## 核心步骤如何衔接？ {#overview}

@workflow id=main-flow title="过程设计三图转换与结构化映射路线"
| step0 | 识别最外层结构 | backend |
| step1 | 译为缩进PDL | backend |
| step2 | 画程序流程图 | backend |
| step3 | 画N-S盒图 | backend |
| step4 | 画PAD图与核对 | backend |
| step0 > step1 | |
| step1 > step2 | |
| step2 > step3 | |
| step3 > step4 | |

@steps id=walkthrough
| note0 | 识别最外层结构 | 先找出顶层顺序、选择或循环边界（如 Slide 126 为 a → Until x6 → j）。 | main-flow | step0 |
| note1 | 译为缩进PDL | 用统一缩进标清 IF/ELSE 与 WHILE/DO-UNTIL 嵌套，避免图形跳线干扰。 | main-flow | step1 |
| note2 | 画程序流程图 | 注意开始/结束框、判断条件“是/否”标注与先判/后判循环回边位置。 | main-flow | step2 |
| note3 | 画N-S盒图 | 取消所有箭头：While 用左上 L 形框，Do-Until 用右下反 L 形框，调用外部子函数用框内椭圆。 | main-flow | step3 |
| note4 | 画PAD图与核对 | 一条竖线代表一层，向右展开嵌套，画完反向走读验证执行顺序等价。 | main-flow | step4 |

## 考场核对清单 {#checklist}

| 检查项 | 核对要点 |
| --- | --- |
| 术语对齐 | 严格按最新课件口径书写名称与分类。 |
| 边界完整 | 确认条件、无效类、汇聚结点与循环出口无遗漏。 |
| 交叉验算 | 用例结果、流图公式与三图执行路径需反向走读核对。 |

## 说明与边界 {#boundary}

本交互图解用于梳理重点大题的解题步骤与关系，具体定义、课件原例与勘误提示请回到主讲义对应小节阅读。
