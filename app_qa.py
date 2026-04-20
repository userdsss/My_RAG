import time
from My_RAG.rag import RagService
import streamlit as st
import config_data as config

st.title("智能客服")
st.divider()            # 分隔符
#初始化消息，让并存储message 让其不丢失  key是message value是一个字典 role是角色 content是内容
if "message" is not st.session_state:
    st.session_state["message"]=[{"role": "assistant","content": "你好，有什么可以帮助你？"}]
#防止频繁创建Rag对象
if "rag" is not st.session_state:
    st.session_state["rag"]=RagService()
#遍历message让历史消息在页面展示
for message in st.session_state["message"]:
    st.chat_message(message["role"]).write(message["content"])
# 在页面最下方提供用户输入栏
prompt = st.chat_input()

if prompt:

    st.chat_message("user").write(prompt)
    st.session_state["message"].append({"role": "user", "content": prompt})
    #因为流数据没办法写到session_state所以用一个capture把流数据里的内容粘贴到ai_res_list里
    ai_res_list = []
    with st.spinner("AI思考中..."):
        res_stream=st.session_state["rag"].chain().stream({"input":prompt},config.session_config)
                # yield

        def capture(generator, cache_list):
            for chunk in generator:
                cache_list.append(chunk)
                yield chunk

        st.chat_message("assistant").write_stream(capture(res_stream, ai_res_list))
        st.session_state["message"].append({"role": "assistant", "content": "".join(ai_res_list)})#"".join就是把列表的内容用空字符串连接起来

