# Mieru

```{.yaml linenums="1"}
listeners:
- name: mieru-in-1
  type: mieru
  port: 10818
  listen: 0.0.0.0
  # routing-mark: 0 # 为监听socket设置routing-mark（仅支持linux）
  transport: TCP # 支持 TCP 或者 UDP
  users:
    username1: password1
    username2: password2
  # 一个 base64 字符串用于微调网络行为
  # traffic-pattern: ""
  # user-hint-is-mandatory: false # 已废弃
  # 在上行和下行同时空闲这个秒数后，关闭底层TCP连接。最小值为60。
  # tcp-idle-timeout: 1800
```

[通用字段](./index.md)
