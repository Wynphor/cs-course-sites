# 软件测试黑盒与白盒核心解题路线

按重点文档梳理黑盒（等价类# / 边界值）与白盒（逻辑覆盖# / 基本路径与流图映射）标准步骤。

@answer scope="本路线聚焦复习重点文档标记的测试考点，不代表跳过静态检查或测试一般步骤。"
@meta locale=zh-CN style=clean

## 核心步骤如何衔接？ {#overview}

@workflow id=main-flow title="软件测试黑盒与白盒核心解题路线"
| step0 | 等价类划分# | backend |
| step1 | 边界值分析 | backend |
| step2 | 逻辑覆盖6级# | backend |
| step3 | 控制流图映射 | backend |
| step4 | McCabe基本路径 | backend |
| step0 > step1 | |
| step1 > step2 | |
| step2 > step3 | |
| step3 > step4 | |

@steps id=walkthrough
| note0 | 等价类划分# | 先建表编号；有效类合并覆盖，每个无效类单独设计 1 条用例防错误掩盖。 | main-flow | step0 |
| note1 | 边界值分析 | 针对取值范围与个数取边界内与刚刚超界的值；输出条件同样适用。 | main-flow | step1 |
| note2 | 逻辑覆盖6级# | 语句→判定→条件→判定/条件→条件组合→路径；记住条件覆盖不一定含判定覆盖。 | main-flow | step2 |
| note3 | 控制流图映射 | 合并顺序语句、选择加汇聚结点；PDL 复合条件 OR/AND 必须拆成多个判定结点。 | main-flow | step3 |
| note4 | McCabe基本路径 | 用区域数、E−N+2、P+1 三公式交叉核验 V(G)，再导出独立路径与测试用例。 | main-flow | step4 |

## 考场核对清单 {#checklist}

| 检查项 | 核对要点 |
| --- | --- |
| 术语对齐 | 严格按最新课件口径书写名称与分类。 |
| 边界完整 | 确认条件、无效类、汇聚结点与循环出口无遗漏。 |
| 交叉验算 | 用例结果、流图公式与三图执行路径需反向走读核对。 |

## 说明与边界 {#boundary}

本交互图解用于梳理重点大题的解题步骤与关系，具体定义、课件原例与勘误提示请回到主讲义对应小节阅读。
