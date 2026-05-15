"""
知识库
"""
import datetime
import os
import config_data as config
import hashlib
from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from datetime import datetime


def check_md5(md5_str: str):
    """
    检查传入的md5字符串是否已经被处理过了
    return False则未处理
    """
    if not os.path.exists(config.md5_path):
        #if进入表示文件不存在，则未处理过md5值
        open(config.md5_path,"w",encoding="utf-8").close()
        return False
    else :
        for line in open(config.md5_path,"r",encoding="utf-8").readlines():
            line = line.strip()         #去掉换行和空格
            if line == md5_str:
                return True         #已处理过

    return False

def save_md5(md5_str: str):
    """将传入的md5字符串，记录的文件中保存"""
    with open (config.md5_path,"a",encoding="utf-8") as f:
        f.write(md5_str+"\n")


def get_string_md5(input_str: str,encoding="utf-8"):
    """将传入字符串的转换为md5字符串"""
    #将字符串转换为types字节数组
    str_types = input_str.encode(encoding=  encoding)
    #创建md5对象
    md5_obj = hashlib.md5()     #创建md5对象
    md5_obj.update(str_types)   #更新md5对象
    md5_hex = md5_obj.hexdigest()   #得到md5十六进制字符串

    return md5_hex


class KnowledgeBaseServer(object):
    def __init__(self):
        #如果文件加不存在，则创建，否则不创建
        os.makedirs(config.persist_directory,exist_ok=True)

        self.chroma = Chroma(
            collection_name=config.collection_name,     #数据库表名
            embedding_function=DashScopeEmbeddings(model="text-embedding-v4"),
            persist_directory=config.persist_directory      #数据库文件存放的位置
        )  #向量储存的实例Chroma数据库的对象
        self.spliter = RecursiveCharacterTextSplitter(
            chunk_size=config.chunk_size,       #分割后文本段长度
            chunk_overlap=config.chunk_overlap,  #分割后文本段重叠长度
            separators = config.separators,    #自然语言分词符
            length_function=len,
        ) #文本分割器的对象

    def upload_by_str(self,data,failname):
        """将传入的字符串向量化，存入向量数据库中"""
        #先得到传入字符串的md5值
        md5_hex = get_string_md5(data)

        if check_md5(md5_hex):
            return"[跳过]内容已经存在知识库中"

        if len( data) > config.min_split_char_nubmer:
            knowledge_chunks: list[str]=self.spliter.split_text(data)
        else:
            knowledge_chunks = [data]

        metadata = {
            "source": failname,
            #2025.01-01 00:00:00
            "create_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "operator":"zhang",
        }

        self.chroma.add_texts(
                #iterable ->list/tuple
                knowledge_chunks,
                metadatas=[metadata for _ in knowledge_chunks],
             )
        save_md5(md5_hex)

        return "[成功]内容已经成功载入向量数据库"






if __name__== "__main__":
   service = KnowledgeBaseServer()
