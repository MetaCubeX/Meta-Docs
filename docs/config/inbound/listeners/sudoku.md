# Sudoku

Sudoku 有 v1 和 v2 两个版本，共用 `type: sudoku`，没有版本字段：入站填写 `users` 即为 v2，不填为 v1。v2 实现了 [tsudoku](https://github.com/SUDOKU-ASCII/tsudoku) 协议，使用 X25519 密钥。

## v1 配置示例

```{.yaml linenums="1"}
listeners:
- name: sudoku-in-1 # 入站名称，可用于匹配入站规则
  type: sudoku # 入站类型
  port: 8443 # 仅支持单端口
  listen: 0.0.0.0 # 监听地址
  # routing-mark: 0 # 为监听 socket 设置 routing-mark（仅支持 Linux）
  key: "<server_key>" # ED25519 密钥对的公钥，或使用任意 uuid 作为 key
  aead-method: chacha20-poly1305 # chacha20-poly1305、aes-128-gcm、none（不建议；none 不提供 AEAD 保护）
  padding-min: 1 # 最小填充率（0-100）
  padding-max: 15 # 最大填充率（0-100，必须 >= padding-min）
  table-type: prefer_ascii # prefer_ascii、prefer_entropy、up_ascii_down_entropy、up_entropy_down_ascii
  # custom-table: xpxvvpvv # 自定义字节布局，包含 2 x、2 p、4 v；只对 entropy 方向生效
  # custom-tables: ["xpxvvpvv", "vxpvxvvp"] # 用于多表轮换；非空时覆盖 custom-table
  handshake-timeout: 5 # 可选（秒）
  enable-pure-downlink: false # false=带宽优化下行；true=纯 Sudoku 下行
  httpmask:
    disable: false # true 禁用所有 HTTP 伪装 / 隧道
    mode: legacy # legacy（默认）、stream（split-stream）、poll、auto（先 stream 再 poll）、ws（WebSocket 隧道）
    # path-root: "" # HTTP 隧道端点一级路径前缀（双方需一致），例如 "aabbcc" 或 "/aabbcc/" => /aabbcc/session、/aabbcc/stream、/aabbcc/api/v1/upload、/aabbcc/ws
  # 可选：当启用 HTTPMask 且识别到“像 HTTP 但不符合 tunnel/auth”的请求时，将原始字节透传给 fallback（常用于与其他服务共端口）：
  # fallback: "127.0.0.1:80"
  # 以下为 httpmask 对象的兼容写法：
  # disable-http-mask: false
  # http-mask-mode: legacy
  # path-root: ""
  # mux-option:
  #   padding: true
  #   brutal:
  #     enabled: true
  #     up: 1000 # 默认 Mbps
  #     down: 1000
```

## v2 配置示例

```{.yaml linenums="1"}
listeners:
- name: sudoku-in-v2 # 入站名称，可用于匹配入站规则
  type: sudoku # 入站类型
  port: 8443 # 单端口；v2 还会在同一端口监听原生 UDP
  listen: 0.0.0.0 # 监听地址
  key: "<server_private_key>" # 服务端私钥，mihomo generate sudoku-v2-keypair 输出的 PrivateKey
  users: # 填写即为 v2
    - key: "<user_credential>" # 用户凭据，mihomo generate sudoku-v2-user 输出的 Credential
      alias: alice # 可选用户名，用于日志和 IN-USER 规则；默认取 UID 的十六进制
  # padding-rate: 0  # v1 与 v2 通用
  # udp-mode: "on"   # on（默认，同端口提供原生 UDP）/ off / force
  httpmask:
    disable: false
```

服务端密钥对用 `mihomo generate sudoku-v2-keypair` 生成，用户密钥与凭据用 `mihomo generate sudoku-v2-user` 生成；两个命令都会同时输出可直接复制的懒人配置（Lazy-Config）。

[通用字段](./index.md)

## key

v1：如果使用 sudoku 生成的 ED25519 密钥对，此处是密钥对中的公钥，也可以使用任意 uuid 作为 key。

v2：填写服务端私钥，即 `mihomo generate sudoku-v2-keypair` 输出的 `PrivateKey`。

## users

仅 v2。用户列表；填写此项即为 v2。每个用户：

- `key`：用户凭据，即 `mihomo generate sudoku-v2-user` 输出的 `Credential`。
- `alias`：可选用户名，用于日志和 IN-USER 规则；默认取 UID 的十六进制。

## aead-method

仅 v1。可选值：`chacha20-poly1305`、`aes-128-gcm`、`none`。不建议使用 `none`，因为它不提供 AEAD 保护。

## padding-min / padding-max

仅 v1。最小 / 最大填充率（0-100），`padding-max` 必须大于或等于 `padding-min`。v2 改用 `padding-rate`。

## padding-rate

v1 与 v2 通用。填充率，范围 `0`-`1`，默认 `0`。每次写入会从 `0` 到该值之间随机取一个填充概率。

## udp-mode

仅 v2。

- `on`（默认）：在同一端口提供原生 UDP。
- `off`：UDP 也走 TCP 会话。
- `force`：只提供原生 UDP，不监听 TCP，仅供 `udp-mode: force` 的客户端使用；此时不能开启 httpmask，fallback 不起作用。

## handshake-timeout

仅 v1。可选，单位秒。

## table-type

仅 v1。可选 `prefer_ascii`、`prefer_entropy`、`up_ascii_down_entropy`、`up_entropy_down_ascii`。v2 不读取此项。

## custom-table / custom-tables

仅 v1。自定义字节布局（x/v/p），只对 entropy 方向生效；`custom-tables` 非空时覆盖 `custom-table`。

## enable-pure-downlink

仅 v1。选择下行模式：`false` 为带宽优化下行，`true` 为纯 Sudoku 下行。

## httpmask

v1 默认开启。v2 仅在写出本项且未 `disable` 时开启，且 v2 只识别 `disable`。

### httpmask.disable

是否禁用所有 HTTP 伪装 / 隧道。

### httpmask.mode

仅 v1。可选：`legacy`（默认）、`stream`（split-stream）、`poll`、`auto`（先 stream 再 poll）、`ws`（WebSocket 隧道）。stream/poll/auto/ws 支持走 CDN / 反代。

### httpmask.path-root

仅 v1。HTTP 隧道端点一级路径前缀（双方需一致），例如 "aabbcc" 或 "/aabbcc/" => /aabbcc/session、/aabbcc/stream、/aabbcc/api/v1/upload、/aabbcc/ws。

## fallback

可选。v1：用于把可连接请求的原始字节透传给其他服务（常用于共端口）。v2：用于握手失败的连接，可与其他服务共端口。
