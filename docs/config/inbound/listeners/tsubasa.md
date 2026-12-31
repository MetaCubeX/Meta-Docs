# Tsubasa

!!! warning
    注意，Tsubasa 入站仅接收 Streams TCP 和 UDP，同一端口自动识别普通 UDP、obfs 和 QUIC 外观

    原版 `tsubasa-tun` 客户端仅传输 IP 包，`tsubasa-client` 仅转发 UDP 负载，均不支持 Streams，无法使用此入站

    `yamabiko` 客户端需在 `[streams]` 下设置 `tcp = true` 和 `udp = true`

```{.yaml linenums="1"}
listeners:
  - name: tsubasa-in
    type: tsubasa
    listen: 0.0.0.0
    port: 15300 # 多端口示例 "15300-15307"。各端口共享会话，可向客户端通告最多 64 个端口
    password: "<请替换为两端一致的随机长密码>"
    # users: # users 和 peers 合计最多 64 条凭据，可与共享 password 并用，密码不能重复
    #   alice: "<请替换为 alice 的密码>"
    #   bob: "<请替换为 bob 的密码>"
    # peers: # 同名用户可以同时使用多个密码。轮换完成后，用条目内的 refuse 单独停用旧密码
    #   - username: carol
    #     password: "<请替换为 carol 的旧密码>"
    #     refuse: "旧密码已停用"
    #   - username: carol
    #     password: "<请替换为 carol 的新密码>"
    # refuse: # 按用户名拒绝 users 和 peers 中该用户的所有密码，原因不能为空
    #   bob: "账号已停用"
    mtu: 1452
    # idle: 2m # 普通会话的空闲超时。可恢复的会话最多保留 24h
    # 休眠会话共用 64 MiB 的估算内存预算，超出预算时优先回收最久未活动的会话； 达到会话数上限时，从占用会话最多的凭据中优先回收未使用、闲置最久的会话
    # conn-window: 64M # 每个连接的总接收窗口，服务端默认 64 MiB
    # max-rate: 100M # 本监听器所有客户端共享的流发送速率，默认不限速
    # window、policy、stream-window、stream-send-buffer、tail-repair 和 reorder 相关选项同出站
    fec: false # fec-gen、fec-flush、fec-min、fec-max、fec-target、fec-adapt、harq 同出站
    # cc: true # 让 UDP 数据报走流内拥塞控制
    # obfs-prefix: tls # 指定 obfs 回包前缀，默认 none
    # look-site: auto # 默认使用已认证客户端的 SNI 和端口 443，也可指定 "example.com:443"
    # 站点采样和普通 QUIC 回落均通过 INNER 转发，访问由路由规则控制。设为 none 可关闭两者
```

[通用字段](./index.md)
