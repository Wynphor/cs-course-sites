# 分层交付：逻辑对等与实际路径

同层协议在逻辑上对等，数据实际经过下层和链路。

@answer scope="本科网络原理的明确限定教学模型"
@meta locale=zh-CN style=clean

## 怎样读图？ {#diagram-panel}

@workflow id=stack title="封装路径"
| app | 应用消息 | frontend |
| trans | 运输首部 | backend |
| ip | IP数据报 | backend |
| frame | 链路帧 | database |
| app > trans | |
| trans > ip | |
| ip > frame | |

## 哪些条件不能省略？ {#scope}

| 项目 | 本图约定 |
| --- | --- |
| 路径 | 实际数据经过下层，同层协议是逻辑关系。 |
| 首尾部 | 图仅列主要首部，链路可能还添加尾部。 |
| 职责 | IP提供主机间数据报交付，运输层区分应用进程。 |
