# TCP连接建立：序号从哪里开始

SYN各占一个序号，最后的纯ACK不额外占号。

@answer scope="本科网络原理的明确限定教学模型"
@meta locale=zh-CN style=clean

## 怎样读图？ {#diagram-panel}

@sequence id=tcp-flow title="三次握手"
| actor a | A主机 | frontend |
| actor b | B主机 | backend |
| a | b | SYN seq1000 |
| b | a | SYN ACK seq4000 ack1001 | return |
| a | b | ACK seq1001 ack4001 |

## 哪些条件不能省略？ {#scope}

| 项目 | 本图约定 |
| --- | --- |
| 序号 | SYN各占一个序号，纯ACK不占号。 |
| 初值 | A的ISN为1000，B的ISN为4000。 |
| 时序 | 不将箭头长度当精确时延；丢失及同时打开见正文。 |
