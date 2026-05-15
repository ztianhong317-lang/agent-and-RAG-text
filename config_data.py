


md5_path = md5_path = r"C:\Users\32416\IdeaProjects\PythonProject\RAG项目实例\md5.txt"


#Chroma
collection_name ="rag"
persist_directory = r"C:\Users\32416\IdeaProjects\PythonProject\RAG项目实例\chroma_db"

#spliter
chunk_size = 1000
chunk_overlap = 100
separators =["\n", "\n\n", ".", "?", "!", " ", ""]
min_split_char_nubmer = 1000

#
simlarity_threshold = 2             #检索返回匹配的文档数量

#
embedding_model_name = "text-embedding-v4"
chat_model_name = "qwen3-max"

session_config = {
        "configurable": {
            "session_id": "default_user"
        }
    }