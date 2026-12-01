# 水工试验槽的近床回声与排沙核定

fixtures/program.txt 保存工位规程。fixtures/records.json 保存与之对应的合成设备能力及记录。

## 交换约定

深度单位米。频带由 low/high 表示，response 为归一化强度。sand 与 bubble 为双频响应的允许比，不直接等于浓度。bins 给单层断面面积，sample 为独立干砂克每升，flux 按实流速和面积加总。关瓶的 target 与 closedDepth 分开。

## 读取资料

fixtures/wire.json 含两次 TCP 连接的分片，十六进制内容拼接后为 UTF-8 的换行分隔 JSON。测试只用回环地址重新传送字节。channel 标明记录种类，session 是来源局部键，record 为原记录。分片边界没有消息含义。

使用 Python 3.11.2 和标准库。运行 python3 -m unittest discover 核对输入及回环通信，运行 python3 read_input.py 查看输入摘要。读取入口也接受同结构资料目录。manifest.json 保存规程和记录原件的 SHA-256。
