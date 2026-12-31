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
    password: "<replace with a long random password shared by both ends>"
    # users: # users and peers together allow up to 64 credentials, and can be used alongside the shared password; passwords must not duplicate
    #   alice: "<replace with alice's password>"
    #   bob: "<replace with bob's password>"
    # peers: # The same username can have multiple passwords. After rotation, use refuse within the entry to disable the old password individually
    #   - username: carol
    #     password: "<replace with carol's old password>"
    #     refuse: "old password disabled"
    #   - username: carol
    #     password: "<replace with carol's new password>"
    # refuse: # Deny all passwords of that username in users and peers; the reason must not be empty
    #   bob: "account disabled"
    mtu: 1452
    # idle: 2m # Idle timeout for ordinary sessions. Resumable sessions are kept for up to 24h
    # Dormant sessions share an estimated memory budget of 64 MiB; when the budget is exceeded, the least recently active sessions are reclaimed first; when the session limit is reached, unused, longest-idle sessions are reclaimed first from the credentials holding the most sessions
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
