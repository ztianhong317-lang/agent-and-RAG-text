# RAG 知识库问答系统

基于 LangChain + Qwen + Chroma 构建的本地知识库 RAG 问答系统，支持上传文档、语义检索和多轮对话。

## 技术栈

- **框架**：LangChain
- **大模型**：Qwen（通义千问）
- **向量数据库**：Chroma
- **前端**：Streamlit
- **其他**：RecursiveCharacterTextSplitter、FileChatMessageHistory、MD5 去重

## 功能特性

- 支持网页端上传 txt 文档，自动分段向量化写入本地 Chroma 数据库
- MD5 去重，相同文档不重复入库
- 基于 LangChain 构建完整 RAG 链路，集成 Qwen 大模型实现检索增强回答
- 支持流式思维链输出
- 会话历史持久化存储，支持多轮连续追问

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置环境变量
1、搜索"环境变量" → 编辑系统环境变量
2、点"环境变量" → 新建
3、变量名：DASHSCOPE_API_KEY，变量值：你的密钥
### 3. 启动应用

```bash
streamlit run app_qa.py
```

## 项目结构
├── app_file_uploader.py   # 文档上传与入库
├── app_qa.py              # 问答主界面
├── rag.py                 # RAG 链路核心逻辑
├── vector_stores.py       # 向量数据库管理
├── knowledge_base.py      # 知识库管理
├── config_data.py         # 配置项
└── file_history_store.py  # 会话历史管理
