# Naive

```{.yaml linenums="1"}
proxies:
  - name: naive
    type: naive
    server: proxy.example.com
    port: 443
    username: username
    password: password
    # protocol: https
    # udp: true
    # udp-over-tcp: true
    # udp-over-tcp-version: 1
    # sni: proxy.example.com
    # ech-opts:
    #   enable: true
    #   config: "..."
    #   query-server-name: ech.example.com
    # idle-timeout: 600
    # tunnel-timeout: 1800
    # ca: |
    #   -----BEGIN CERTIFICATE-----
    #   ...
    #   -----END CERTIFICATE-----
    # insecure-concurrency: 2
    # extra-headers: "X-Example: value\r\nX-Other: value"
    # ip-version: dual
    # dialer-proxy: proxy-group
```

[通用字段](./index.md)

## name

必须，代理名称，不可重复。

## type

必须，代理节点类型，此处为 `naive`。

## server

必须，代理节点服务器（域名/IP）。

## port

必须，代理节点端口。

## username

认证用户名。

## password

认证密码。

## protocol

默认 `https`，也支持 `http` 和 `quic`。

## udp

允许路由选择此节点转发 UDP，需同时开启 `udp-over-tcp`。`udp` 与 `udp-over-tcp` 默认均为 `false`。

## udp-over-tcp

通过 CONNECT 流转发 UDP，服务端需支持 UoT。

## udp-over-tcp-version

可选 `1`、`2`，默认 `1`。

## sni

可选。保留 `server` 作为实际解析、拨号地址。

## ech-opts

仅适用于 `https` 和 `quic`，开启后必须成功协商 ECH。

### config

Base64 编码的 ECHConfigList。省略时查询代理域名的 HTTPS 记录。

### query-server-name

仅覆盖 ECH 查询名，默认使用 `sni`，未填 `sni` 时使用 `server`。

## idle-timeout

流空闲上限，单位为秒，Android 默认 300。每分钟检查一次，已过期或已轮换的隧道上限缩短为 1/10。

## tunnel-timeout

HTTPS 和 QUIC 隧道分区的轮换周期，单位为秒，Android 默认 600。到期后下一次拨号轮换，已有流可继续使用。

与 `idle-timeout` 均可省略，填 `0` 使用默认值。

## ca

留空使用 Chrome Root Store，填写 PEM 内容可替换信任根。

## insecure-concurrency

可选。增加并发隧道数会降低流量分析防护。
