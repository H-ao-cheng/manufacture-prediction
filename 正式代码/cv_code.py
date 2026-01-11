import requests
token="pat_013KLeh7hIWr4JQnbwszfGB9diB2qM14KDNsjWUnnKdajBslgWMRBCrJM4as7B76"
url = "https://api.coze.cn/v1/workflow/stream_run"
headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}
payload = {
    "workflow_id": "7534569608197357568",
    "parameters": {
        
      "input":"数据处理代码.py",
      "theme":"数据分析处理"
    },
}

# 启用流式请求
response = requests.post(url, headers=headers, json=payload, stream=True)

# 逐行读取流式响应
for line in response.iter_lines():
    if line:
        print("收到数据:", line.decode('utf-8'))  # 解码字节流为字符串

