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
    # 下面两项为mTLS配置项，如果client-auth-type设置为 "verify-if-given" 或 "require-and-verify" 则client-auth-cert必须不为空
    # client-auth-type: "" # 可选值：""、"request"、"require-any"、"verify-if-given"、"require-and-verify"
    # client-auth-cert: string # 证书 PEM 格式，或者 证书的路径
    # ech-key: ./ech.pem # 由 mihomo generate ech-keypair <明文域名> 生成
    # congestion-controller: bbr # 仅适用于 QUIC，可选值：cubic、new_reno、bbr_meta_v1、bbr_meta_v2、bbr（bbr 等价于 bbr_meta_v2）
    # cwnd: 32 # 初始拥塞窗口大小，单位为包，为 0 时使用默认值 32
    # bbr-profile: standard # 仅对 bbr/bbr_meta_v2 生效，可选值：standard（默认）、conservative、aggressive
```

[通用字段](./index.md)
