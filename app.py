import streamlit as st
import requests
import json

# 你的密钥
API_KEY = "b6OnKk6ctzt0kWqOvh1s2K8p"
SECRET_KEY = "nxorG4wT3Iu6C6lILuvNqGBkVRu2tw9T"

def get_access_token():
    url = "https://aip.baidubce.com/oauth/2.0/token"
    params = {"grant_type": "client_credentials", "client_id": API_KEY, "client_secret": SECRET_KEY}
    return str(requests.post(url, params=params).json().get("access_token"))

def correct_text(text):
    url = "https://aip.baidubce.com/rpc/2.0/nlp/v1/ecnet?charset=UTF-8&access_token=" + get_access_token()
    payload = json.dumps({
        "text": text
    }, ensure_ascii=False)
    headers = {
        'Content-Type': 'application/json',
        'Accept': 'application/json'
    }
    response = requests.request("POST", url, headers=headers, data=payload.encode("utf-8"))
    response.encoding = "utf-8"
    return response.json()

# ---------------------- 前端界面 ----------------------
st.title("📝 AI 智能文本纠错助手")

# 显示学号和姓名
st.markdown("### 学号：423830112")
st.markdown("### 姓名：杜彦苇")
st.markdown("---")

# 输入框
input_text = st.text_area("请输入带错别字的文本：", value="我今天去吃了火郭，味道非长好。")

# 按钮
if st.button("开始 AI 纠错"):
    with st.spinner("AI 正在处理中..."):
        result = correct_text(input_text)
        # 修正：接口返回的正确字段是 correct_query
        if "item" in result and "correct_query" in result["item"]:
            st.success("✅ 纠错完成！")
            st.markdown(f"**原文本：** {input_text}")
            st.markdown(f"**修正后：** {result['item']['correct_query']}")
        else:
            st.error(f"❌ 调用失败：{result}")