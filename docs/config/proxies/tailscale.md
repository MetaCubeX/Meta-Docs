# Tailscale

```{.yaml linenums="1"}
proxies:
  - name: "tailscale"
    type: tailscale
    hostname: mihomo
    auth-key: tskey-auth-xxxx
    # advertise-tags: [tag:mihomo]
    control-url: https://controlplane.tailscale.com
    state-dir: ./tailscale
    ephemeral: false
    udp: true
    accept-routes: true
    exit-node: 100.64.0.1
    exit-node-allow-lan-access: true
    dialer-proxy: "ss1"
    interface-name: "WLAN"
    routing-mark: 6666
    ip-version: ipv4-prefer
```

!!! note
    和其他代理协议一样，tailscale 只是一个可选代理节点。只有当你通过规则、策略组或其他路由方式把流量指向这个节点时，对应流量才会走 Tailscale。
    
    此外，所有类型的 proxy 都只会在其匹配上的第一个链接触发的时候才会开始链接（即并不会随 Mihomo 同步启动），所以第一次访问 Tailscale 节点超时是正常情况，请多次尝试直到 Tailscale 正常加载完成。

## name

必须，代理名称，不可重复。

## type

必须，固定为 `tailscale`。

## hostname

可选，Tailscale 设备名。不填写时由 `tsnet` 处理。

## auth-key

可选，Tailscale 或 Headscale 的登录密钥。不填写时，首次启动会在日志中输出交互式登录 URL。也可填写不会过期的 OAuth client secret，此时必须配置 `advertise-tags`。生成的 auth key 默认为 ephemeral，可追加参数：`tskey-client-xxxx?ephemeral=false&preauthorized=true`。

## advertise-tags

可选，注册时申请的 ACL tags。使用 OAuth client secret 作为 `auth-key` 时必须配置此字段。

## control-url

可选，自定义 Tailscale control server 或 Headscale 地址。

## state-dir

可选，`tsnet` 状态目录，默认值为 `tailscale`。

## ephemeral

可选，是否作为 ephemeral node 登录，默认值为 `false`。

## udp

可选，是否启用 UDP，默认值为 `false`。

## accept-routes

可选，是否接受 Tailnet 中发布的 subnet routes。

## exit-node

可选，使用指定 exit node。可以填写节点 IP，也可以填写 `auto:any`。

当目标不在 Tailscale 路由内时，连接会直接报错，不会回退到直连。访问公网需要配置可用的 `exit-node`，或接受覆盖目标网段的 subnet routes。

## exit-node-allow-lan-access

可选，使用 exit node 时是否允许访问本地 LAN。

## dialer-proxy

可选，一个出站代理的标识。当值不为空时，将使用指定的 proxy 发出 Tailscale 控制面和 DERP/STUN 等连接。

## interface-name

可选，指定出站网卡。

## routing-mark

可选，Linux 下配置 fwmark。

## ip-version

可选，指定出站使用的 IP 版本。

可选值：`dual`/`ipv4`/`ipv6`/`ipv4-prefer`/`ipv6-prefer`。
