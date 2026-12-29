# Sudoku

Sudoku 有 v1 和 v2 两个版本，共用 `type: sudoku`，没有版本字段：出站填写 `server-key` 即为 v2，不填为 v1。v2 实现了 [tsudoku](https://github.com/SUDOKU-ASCII/tsudoku) 协议，使用 X25519 密钥。

## v1 配置示例

```{.yaml linenums="1"}
proxies:
  - name: sudoku
    type: sudoku
    server: 1.2.3.4
    port: 443
    key: "<client_key>"
    aead-method: chacha20-poly1305
    padding-min: 2
    padding-max: 7
    table-type: prefer_ascii
    # custom-table: xpxvvpvv
    # custom-tables: ["xpxvvpvv", "vxpvxvvp"]
    # multiplex: "off"
    httpmask:
      disable: false
      mode: legacy
      tls: true
      host: ""
      path-root: ""
      multiplex: "off"
    enable-pure-downlink: false
```

## v2 配置示例

```{.yaml linenums="1"}
proxies:
  - name: sudoku-v2
    type: sudoku
    server: 1.2.3.4
    port: 443
    key: "<client_private_key>"       # 用户私钥，mihomo generate sudoku-v2-user 输出的 PrivateKey
    server-key: "<server_public_key>" # 服务端公钥，mihomo generate sudoku-v2-keypair 输出的 PublicKey；填写即为 v2
    # padding-rate: 0  # v1 与 v2 通用；v2 用本项替代 padding-min / padding-max
    # udp-mode: "on"   # on（默认）/ off / force
    # conns: 2
    table-type: prefer_ascii # v2 仅支持 prefer_ascii 或 prefer_entropy
    httpmask:
      disable: false
      # tls: true
      # host: ""
```

服务端密钥对用 `mihomo generate sudoku-v2-keypair` 生成，用户密钥与凭据用 `mihomo generate sudoku-v2-user` 生成；两个命令都会同时输出可直接复制的懒人配置（Lazy-Config）。

[通用字段](./index.md)

## name

必须，代理名称，不可重复。

## type

必须，代理节点类型，此处为 `sudoku`。

## server

必须，代理节点服务器（域名/IP）。

## port

必须，代理节点端口。

## key

v1：如果使用 sudoku 生成的 ED25519 密钥对，填写密钥对中的私钥，否则填入和服务端相同的 uuid。

v2：填写用户私钥，即 `mihomo generate sudoku-v2-user` 输出的 `PrivateKey`；服务端用该命令输出的 `Credential` 作为对应用户的 `key`（见[入站配置](../inbound/listeners/sudoku.md#users)）。

## server-key

仅 v2。服务端公钥，即 `mihomo generate sudoku-v2-keypair` 输出的 `PublicKey`。填写此项即为 v2；不填为 v1。

## aead-method

仅 v1。可选值：`chacha20-poly1305`、`aes-128-gcm`、`none`。不建议使用 `none`，因为它不提供 AEAD 保护。

## padding-min / padding-max

仅 v1。`padding-min` 为最小填充率（0-100），`padding-max` 为最大填充率（0-100，必须大于或等于 `padding-min`）。v2 改用 `padding-rate`。

## padding-rate

v1 与 v2 通用。填充率，范围 `0`-`1`，默认 `0`。每次写入会从 `0` 到该值之间随机取一个填充概率。v2 中用本项替代 `padding-min` / `padding-max`。

## udp-mode

仅 v2。

- `on`（默认）：UDP 走原生 UDP / QUIC，与 TCP 使用同一端口。
- `off`：UDP 也走 TCP 会话。
- `force`：TCP 与 UDP 都走原生 UDP / QUIC；可配合 HTTP/3。

## conns

仅 v2。会话池大小，默认 `2`。

## table-type

v1：可选 `prefer_ascii`、`prefer_entropy`、`up_ascii_down_entropy`、`up_entropy_down_ascii`。

v2：仅支持 `prefer_ascii` 或 `prefer_entropy`，整条会话使用同一种布局；服务端接受任一布局。

## custom-table

仅 v1。可选，自定义字节布局，必须包含 2 个 x、2 个 p、4 个 v，可随意组合；只对 entropy 方向生效。

## custom-tables

仅 v1。可选，自定义字节布局列表（x/v/p），非空时覆盖 `custom-table`。

## multiplex

仅 v1。可选：`off`（默认）、`auto`（仅复用 HTTPMask 底层连接）、`on`（在原始 TCP 或 HTTPMask 上启用 Sudoku 单会话多目标 mux）。

## httpmask

v1 默认开启。v2 仅在写出本项且未 `disable` 时开启，且 v2 只识别 `disable`、`tls`、`host`。

### httpmask.disable

是否禁用所有 HTTP 伪装 / 隧道。

### httpmask.mode

仅 v1。可选：`legacy`（默认）、`stream`（split-stream）、`poll`、`auto`（先 stream 再 poll）、`ws`（WebSocket 隧道）。stream/poll/auto/ws 支持走 CDN / 反代。

### httpmask.tls

可选：仅在 v1 的 mode 为 stream/poll/auto/ws 时生效；`true` 强制 https，`false` 强制 http（不会根据端口自动推断）。

### httpmask.host

可选：覆盖 Host/SNI（支持 example.com 或 example.com:443）。v1 仅在 mode 为 stream/poll/auto/ws 时生效；v2 只影响域名，实际仍连接 `server:port`。

### httpmask.path-root

仅 v1。HTTP 隧道端点一级路径前缀（双方需一致），例如 "aabbcc" => /aabbcc/session、/aabbcc/stream、/aabbcc/api/v1/upload、/aabbcc/ws。

### httpmask.multiplex

仅 v1。兼容旧配置；设置时优先于顶层 `multiplex`。

## enable-pure-downlink

仅 v1。选择下行模式：`false` 为带宽优化下行，`true` 为纯 Sudoku 下行。该配置需要与服务端保持一致。
