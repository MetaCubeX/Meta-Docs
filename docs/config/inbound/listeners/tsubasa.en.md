# Tsubasa

!!! warning
    Note that the Tsubasa inbound only accepts Streams TCP and UDP; ordinary UDP, obfs, and the QUIC look are automatically recognized on the same port

    The original `tsubasa-tun` client only transports IP packets, and `tsubasa-client` only forwards UDP payloads; neither supports Streams and neither can use this inbound

    `yamabiko` clients must set `tcp = true` and `udp = true` under `[streams]`

```{.yaml linenums="1"}
listeners:
  - name: tsubasa-in
    type: tsubasa
    listen: 0.0.0.0
    port: 15300 # Multi-port example "15300-15307". All ports share sessions and can advertise up to 64 ports to clients
    password: "<请替换为两端一致的随机长密码>"
    # users: # users and peers together allow up to 64 credentials, and can be used alongside the shared password; passwords must not duplicate
    #   alice: "<请替换为 alice 的密码>"
    #   bob: "<请替换为 bob 的密码>"
    # peers: # The same username can have multiple passwords. After rotation, use refuse within the entry to disable the old password individually
    #   - username: carol
    #     password: "<请替换为 carol 的旧密码>"
    #     refuse: "旧密码已停用"
    #   - username: carol
    #     password: "<请替换为 carol 的新密码>"
    # refuse: # Deny all passwords of that username in users and peers; the reason must not be empty
    #   bob: "账号已停用"
    mtu: 1452
    # idle: 2m # Idle timeout for ordinary sessions. Resumable sessions are kept for up to 24h
    # Dormant sessions share an estimated memory budget of 64 MiB. When the budget or session limit is exceeded, least recently active sessions are reclaimed first
    # conn-window: 64M # Total receive window per connection; 64 MiB by default on servers
    # max-rate: 100M # Stream send rate shared by all clients of this listener; unlimited by default
    # window, policy, stream-window, stream-send-buffer, tail-repair, and reorder options are the same as on the outbound
    fec: false # fec-gen, fec-flush, fec-min, fec-max, fec-target, fec-adapt, and harq are the same as on the outbound
    # cc: true # Send UDP datagrams in stream packets under stream congestion control
    # obfs-prefix: tls # Specify the obfs reply prefix, none by default
    # look-site: auto # Uses the authenticated client's SNI and port 443 by default; "example.com:443" can also be specified
    # Site sampling and ordinary QUIC fallback are both forwarded via INNER, with access controlled by routing rules. Set to none to disable both
```

[Common fields](./index.md)
