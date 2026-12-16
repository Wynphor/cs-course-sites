# DNS查询：谁负责继续询问

客户端向解析器请求递归服务，解析器可通过迭代取得权威结果。

@answer scope="本科网络原理的明确限定教学模型"
@meta locale=zh-CN style=clean

## 怎样读图？ {#diagram-panel}

@sequence id=dns-flow title="解析过程"
| actor client | 客户端 | frontend |
| actor resolver | 递归解析器 | backend |
| actor auth | 权威服务器 | database |
| client | resolver | 查询域名 |
| resolver | auth | 已取得委派后查询记录 |
| auth | resolver | 记录与TTL | return |
| resolver | client | 返回并缓存结果 | return |

## 哪些条件不能省略？ {#scope}

| 项目 | 本图约定 |
| --- | --- |
| 角色 | 客户端要求递归，解析器可以迭代查询。 |
| 委派 | 本图省略根和TLD委派的展开，先取得权威位置再查询。 |
| 缓存 | 记录按TTL缓存，不假设每次都从根重查。 |
