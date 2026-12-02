# 设备售后知识问答引用验收系统

面向设备售后知识库交付，按设备型号、手册版本和转人工要求回放问答样例。交付人员可以从逐题报告中区分引错手册、引用未知文档和应转未转三种问题。

**[查看核心源码 · `manual_acceptance.py`](portfolio/manual_acceptance.py)**

## 快速运行

在本仓库根目录运行。环境要求：Python 3.11 或更高版本。

```sh
python portfolio/manual_acceptance.py
```

## 验证范围

回放 4 条模拟响应。要求使用 A 型第 2 版手册时，同型号旧版、同版本其他型号分别被标出。引用当版手册的回答和无引用的转人工回答通过。

[输入格式、接口说明与更多用法](portfolio/README.md)

## 接口与来源

本仓库包含 ragflow 工程快照，本页介绍的实现位于 `portfolio/`。[原工程说明](README.upstream.md) · [来源与对应版本](portfolio/UPSTREAM.md)
