# 测试组织：从依据到验证结果

流程活动可以迭代，缺陷反馈会触发计划和用例更新。

@answer scope="软件测试课程方法说明；依据本地课件整理"
@meta locale=zh-CN style=clean

## 活动如何衔接？ {#flow}

@workflow id=learning-flow title="测试组织"
| n0 | 分析测试需求 | backend |
| n1 | 制定测试计划 | backend |
| n2 | 设计测试用例 | backend |
| n3 | 执行与跟踪 | backend |
| n4 | 总结测试结果 | backend |
| n0 > n1 | |
| n1 > n2 | |
| n2 > n3 | |
| n3 > n4 | |

## 每一步应检查什么？ {#checks}

| 关注点 | 检查内容 |
| --- | --- |
| 依据 | 明确需求、规格或源代码版本。 |
| 过程 | 写出选择方法与构造用例的理由。 |
| 结果 | 预期结果明确，覆盖分母可解释。 |
| 局限 | 注明不可行组合和仍未覆盖的情况。 |
