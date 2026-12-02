# 设备售后知识问答引用验收系统

面向设备售后知识库交付，按设备型号、手册版本和转人工要求回放问答样例。交付人员可以从逐题报告中区分引错手册、引用未知文档和应转未转三种问题。

## 检查回答引用的手册版本

运行环境为 Python 3.11 或更高版本。

```sh
python portfolio/manual_acceptance.py
```

回放 4 条模拟响应。要求使用 A 型第 2 版手册时，同型号旧版、同版本其他型号分别被标出。引用当版手册的回答和无引用的转人工回答通过。

## 实现与文档

- [查看核心源码 · manual_acceptance.py](portfolio/manual_acceptance.py)
- [RAGFlow 业务实现](internal/agent/retrievalbridge/enhancer.go)
- [接口、输入格式与示例](portfolio/README.md)

## 开源组件与许可

RAGFlow 提供文档检索与问答服务。 [RAGFlow 固定版本](https://github.com/infiniflow/ragflow/tree/45ee88e5b56f4bba627b5d65467b9d05581b869f) · [构建文档](README.upstream.md) · [许可说明](LICENSE)
