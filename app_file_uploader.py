"""
基于streamlit完成WEB网页上传服务
Streamlit:当WEB发生变动，则代码重新执行一边
"""
import time
import streamlit as st
from knowledge_base import KnowledgeBaseServer


#添加网页标题
st.title("知识库更新服务")

#file_uploader
uploader_file = st.file_uploader(
    "请上传TXT文件",
    type=["txt", "csv", "xlsx", "xls"],
    accept_multiple_files=False,  # 是否允许上传多个文件，False表示只允许单个上传
)


if "service" not in st.session_state:
    st.session_state["service"] = KnowledgeBaseServer()

if uploader_file is not None:
    #提取文件信息
    file_name = uploader_file.name
    file_type = uploader_file.type
    file_size = uploader_file.size/1024  #单位KB

    st.subheader(f"文件名: {file_name}")
    st.write(f"格式: {file_type} | 大小: {file_size:.2f}")

    #get.value -> bytes字节数组 -> decode(utf-8)
    text = uploader_file.getvalue().decode("utf-8")

    st.write(f"文件内容预览（前200字符）: {text[:200]}...")

    with st.spinner("载入知识库中..."):               #显示加载动画
        time.sleep(1)
        #上传文件
        result = st.session_state["service"].upload_by_str(text,file_name)
    st.write(result)

    # 显示当前向量数据库中的文档数量
    doc_count = st.session_state["service"].chroma._collection.count()
    st.write(f"当前向量数据库中文档总数: {doc_count}")
