# Tsubasa

!!! warning
    注意，Tsubasa 出站仅支持 Streams TCP 和 UDP（ wire v2，参考 v313.34 独立实现 ）

    对接原版服务端时，请使用 `tsubasa-tun -mode server` 并开启 `-streams`（配置文件中设置 `streams = true`）

    原版 `tsubasa-server` 仅支持固定目标的 UDP 转发，不支持 Streams，无法与此出站配合使用

```{.yaml linenums="1"}
proxies:
  - name: tsubasa
    type: tsubasa
    server: example.com
    port: 15300
    # ports: 443,8443-8445
    password: "<请替换为两端一致的随机长密码>"
    udp: true
    paths: 1
    # also: ["2001:db8::1", "192.0.2.10:15301"]
    # servers: ["backup.example.com:15300"]
    # keepalive: 15s
    # hop: 15m
    mtu: 1452
    # window: auto
    # policy: auto
    # calibrate: true
    # calibrate-sizes: [64, 128, 256, 512, 896, 1152, 1400]
    # calibrate-min: 48
    # calibrate-max: 1452
    # calibrate-repeat: 3
    # calibrate-timeout: 600ms
    # calibrate-interval: 5m
    # pmtu: true
    # conn-window: 32M
    # stream-window: 8M
    # stream-send-buffer: 8M
    # max-rate: 100M
    # tail-repair: true
    # reorder: true
    # reorder-hold: 40ms
    # reorder-depth: 256
    # cc: true
    fec: false
    # fec-gen: 16
    # fec-flush: 25ms
    # fec-min: 0
    # fec-max: 16
    # fec-target: 0.001
    # fec-adapt: 2s
    # harq: true
    # obfs: true
    # obfs-prefix: none
    # autotune: 5m
    # look: quic
    # look-name: www.cloudflare.com,www.example.org
    # renew-flows: true
    # hello: browser
    # rests: true
    # dialer-proxy: proxy
```

[通用字段](./index.md)

## name

必须，代理名称，不可重复。

## type

必须，代理节点类型，此处为 `tsubasa`。

## server

必须，代理节点服务器（域名/IP）。

## port

代理节点端口，设置 `ports` 后可省略。

## password

两端一致的随机长密码。

## udp

是否允许 UDP 通过代理，默认为 `false`。

## paths

每个方向同时承载流量的路径上限，范围 `1` 到 `16`。握手和探测期间可能使用更多端口。

## ports

设置后可省略 `port`，仅使用这里列出的端口，最多 `8` 个，忽略服务端通告。备用服务器同样适用。

## also

同一服务器的其他地址。省略端口时沿用服务器的端口选择，显式端口仅用于该转发地址。

## servers

共享密码的独立备用服务器。切换服务器后，已有流需重新建立。

## keepalive

`0` 关闭定时保活。QUIC 外观下，配置值大于等于 `15s` 时使用 `27s`。

## hop

定期换连接并恢复流。QUIC 外观默认 `15m`，其他模式默认关闭，`0` 关闭。

## mtu

外层 UDP 负载上限，范围 `508` 到 `65507`，QUIC 外观至少 `1250`。

## window

可指定需要避开的 IPv4 总包长范围，如 `"340-560"`，长度包含 IP 和 UDP 头。

## policy

`auto` 自动选择，`padup` 向上填充，`split` 对 UDP 数据报分片。

## calibrate

发现特定包长持续丢失时重新校准，可能更新手动设置的范围。

## calibrate-sizes

初始探测的 UDP 负载长度示例，单位为字节。

## calibrate-min

探测长度下限。

## calibrate-max

探测长度上限，默认取 `mtu`，实际探测还受路径 MTU 限制。

## calibrate-repeat

每种长度的初始探测次数。

## calibrate-timeout

每轮等待响应的时间。

## calibrate-interval

定期重新校准的基准间隔。

## pmtu

校准时同时探测可通过的最大包长。

## conn-window

总接收窗口，至少 `256K`。窗口和缓冲区使用 K、M、G（二进制）。

## stream-window

单流接收窗口。默认从总窗口的 `1/4` 起，最多增至 `1/2`，手动设置时以该值为上限。

## stream-send-buffer

显式设置时为每条 TCP 流的发送缓冲上限。默认由有待发送数据的流均分 8 MiB，每条流至少 32 KiB。

## max-rate

流发送总速率，计入 IP 和 UDP 头，单位为 bit/s，支持 k、M、G（十进制），默认不限速。

## tail-repair

关闭后仅在发现丢包时发送流修复包。

## reorder

接收端重排 UDP 数据报。客户端使用多路径时始终重排。

## reorder-hold

等待缺失数据报的时间。

## reorder-depth

重排深度，向上取整到 2 的幂。

## cc

让 UDP 数据报走流内拥塞控制，建议两端同时设置。

## fec

UDP 纠错，需两端开启。支持时优先使用滑动窗口纠错。

以下参数仅用于与旧版对端协商的分组纠错。

## fec-gen

每组源包数，范围 `1` 到 `1024`，短头模式至多 `256`。

## fec-flush

未满一组时最多等待的时间。

## fec-min

请求对端每组至少发送的修复包数，`0` 自动调节。

## fec-max

请求对端每组发送的修复包数上限，默认与 `fec-gen` 相同。

## fec-target

期望本端收到的数据报经恢复后的丢失比例。

## fec-adapt

根据接收情况调整冗余请求的间隔。

## harq

双方均开启时，可请求额外修复包。

## obfs

默认使用原始 UDP。`obfs` 和 `look` 只能选择一种。

## obfs-prefix

`none` 或 `tls`，`tls` 只添加 TLS 记录头。

## autotune

开启 `obfs` 时，定期比较两种前缀的丢包情况。

## look

默认使用原始 UDP。`obfs` 和 `look` 只能选择一种。

## look-name

QUIC 外观握手优先使用的域名，多个域名用逗号或空格分隔，默认从内置站点选择。

## renew-flows

QUIC 外观下，路径不再收到回应时优先更换外层 UDP 连接，保留会话和已有流。

## hello

第一次就使用双密钥 ClientHello，之后根据服务端响应自动选择。

## rests

QUIC 空闲且没有打开的流时暂停保活，按需恢复会话。

## dialer-proxy

上游代理需支持 UDP。
