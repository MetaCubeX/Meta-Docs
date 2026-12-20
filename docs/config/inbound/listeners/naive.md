# Naive

```{.yaml linenums="1"}
listeners:
  - name: naive-in-1
    type: naive
    port: 10823 # 支持多个端口或端口范围，例如 10823,10825-10827
    listen: 0.0.0.0
    # routing-mark: 0 # 仅支持 Linux
    # rule: sub-rule-name1
    # proxy: DIRECT
    # 至少配置一个用户，可通过 IN-TYPE,NAIVE 和 IN-USER 匹配入站流量。
    users:
      - username: alice
        password: change-me
    # 默认仅监听 tcp。tcp 提供 HTTPS（HTTP/2、HTTP/1.1），udp 提供 QUIC（HTTP/3）。
    # 两种传输均自动识别 UoT v1 和 v2。转发 UDP 目标无需额外监听 udp。
    # 仅在可信网络中，可只监听 tcp 并省略证书和私钥以使用明文 HTTP/1.1。
    network: ["tcp", "udp"]
    certificate: ./server.crt # PEM 内容或文件路径
    private-key: ./server.key # PEM 内容或文件路径
    # client-auth-type: require-and-verify # mTLS，配置方式同 trusttunnel
    # client-auth-cert: ./client-ca.crt
    # ech-key: ./ech.pem # 由 mihomo generate ech-keypair <明文域名> 生成
    # congestion-controller: bbr # 仅适用于 QUIC
    # cwnd: 32
    # bbr-profile: standard
```

[通用字段](./index.md)

## port

支持多个端口或端口范围，例如 `10823,10825-10827`。

## users

至少配置一个用户，可通过 `IN-TYPE,NAIVE` 和 `IN-USER` 匹配入站流量。

## network

默认仅监听 `tcp`。`tcp` 提供 HTTPS（HTTP/2、HTTP/1.1），`udp` 提供 QUIC（HTTP/3）。两种传输均自动识别 UoT v1 和 v2，转发 UDP 目标无需额外监听 `udp`。

仅在可信网络中，可只监听 `tcp` 并省略证书和私钥以使用明文 HTTP/1.1。

## certificate / private-key

PEM 内容或文件路径。

## client-auth-type

mTLS，配置方式同 trusttunnel。

## ech-key

由 `mihomo generate ech-keypair <明文域名>` 生成。

## congestion-controller

仅适用于 QUIC。
