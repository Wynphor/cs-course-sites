# 结构化分析到结构化设计的模型映射

把第 5 章分析模型（做什么）逐条映射为第 6 章设计模型金字塔（怎么做），避免考场漏连线。

@answer scope="左圆环为 SA（核心数据字典），右金字塔自下而上为 SD（数据→体系结构→接口→过程）；严格还原 Slide 69 原图 4 组连线。"
@meta locale=zh-CN style=clean

## 核心步骤如何衔接？ {#overview}

@workflow id=main-flow title="结构化分析到结构化设计的模型映射"
| step0 | 数据对象/E-R/数据字典 | backend |
| step1 | DFD功能模型 | backend |
| step2 | 处理/状态/控制说明 | backend |
| step3 | 数据·体系结构·接口设计 | backend |
| step4 | 过程设计(三图) | backend |
| step0 > step1 | |
| step1 > step2 | |
| step2 > step3 | |
| step3 > step4 | |

@steps id=walkthrough
| note0 | 数据对象/E-R/数据字典 | 左侧三项汇合绕图下方指向底层的数据设计与数据库模式。 | main-flow | step0 |
| note1 | DFD功能模型 | DFD 向右分别指向体系结构设计（变换/事务分析）和接口设计。 | main-flow | step1 |
| note2 | 处理/状态/控制说明 | 处理规格说明、状态转换图与控制规格说明右侧汇合指向顶层过程设计。 | main-flow | step2 |
| note3 | 数据·体系结构·接口设计 | 概要设计确定数据模式、模块层次结构图（HIPO/SC）与三类接口。 | main-flow | step3 |
| note4 | 过程设计(三图) | 详细设计使用程序流程图、N-S盒图（6种结构）、PAD图与PDL表达算法。 | main-flow | step4 |

## 考场核对清单 {#checklist}

| 检查项 | 核对要点 |
| --- | --- |
| 术语对齐 | 严格按最新课件口径书写名称与分类。 |
| 边界完整 | 确认条件、无效类、汇聚结点与循环出口无遗漏。 |
| 交叉验算 | 用例结果、流图公式与三图执行路径需反向走读核对。 |

## 说明与边界 {#boundary}

本交互图解用于梳理重点大题的解题步骤与关系，具体定义、课件原例与勘误提示请回到主讲义对应小节阅读。
