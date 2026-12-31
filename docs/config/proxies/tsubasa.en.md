# Tsubasa

!!! warning
    Note that the Tsubasa outbound only supports Streams TCP and UDP ( wire v2, based on the independent v313.34 implementation )

    To connect to an original server, use `tsubasa-tun -mode server` and enable `-streams` (`streams = true` in the configuration file)

    The original `tsubasa-server` only supports fixed-destination UDP forwarding and does not support Streams, so it cannot be used with this outbound

```{.yaml linenums="1"}
proxies:
  - name: tsubasa
    type: tsubasa
    server: example.com
    port: 15300
    # ports: 443,8443-8445
    password: "<replace with a long random password shared by both ends>"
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

[Common fields](./index.md)

## name

Required, proxy name. Must be unique.

## type

Required, proxy node type; here it is `tsubasa`.

## server

Required, proxy node server (domain/IP).

## port

Proxy node port; may be omitted when `ports` is set.

## password

A random long password shared by both ends.

## udp

Whether to allow UDP through the proxy. Default: `false`.

## paths

Maximum number of paths carrying traffic in each direction, from `1` to `16`. More ports may be used during handshake and probing.

## ports

When set, `port` may be omitted and only the listed ports are used, at most `8`, ignoring the ports advertised by the server. Also applies to backup servers.

## also

Other addresses of the same server. When a port is omitted, it follows the server's port selection; an explicit port applies only to that forwarding address.

## servers

Independent backup servers sharing the password. Existing streams must be re-established after switching servers.

## keepalive

`0` disables periodic keepalive. With the QUIC look, values of `15s` or greater use `27s`.

## hop

Periodically rotate connections and resume streams. Defaults to `15m` with the QUIC look and off in other modes; `0` disables it.

## mtu

Maximum outer UDP payload, from `508` to `65507`; at least `1250` with the QUIC look.

## window

IPv4 total packet length range to avoid, e.g. `"340-560"`. The length includes the IP and UDP headers.

## policy

`auto` selects automatically, `padup` pads upward, and `split` fragments UDP datagrams.

## calibrate

Recalibrate when specific packet lengths are persistently lost; may update manually configured ranges.

## calibrate-sizes

Example initial probe UDP payload lengths, in bytes.

## calibrate-min

Lower bound of probe lengths.

## calibrate-max

Upper bound of probe lengths, defaulting to `mtu`; actual probing is also limited by the path MTU.

## calibrate-repeat

Number of initial probes per length.

## calibrate-timeout

Time to wait for a response in each round.

## calibrate-interval

Base interval for periodic recalibration.

## pmtu

Also probe the maximum packet length that passes during calibration.

## conn-window

Total receive window, at least `256K`. Window and buffer sizes use binary K, M, G units.

## stream-window

Per-stream receive window. Defaults to 1/4 of the total window and grows up to 1/2; when set manually, this value is the upper limit.

## stream-send-buffer

When explicitly set, the upper limit on the send buffer of each TCP stream. By default, 8 MiB is shared among streams with pending data, with a minimum of 32 KiB per stream.

## max-rate

Total stream send rate, including IP and UDP headers, in bit/s with decimal k, M, G units. Unlimited by default.

## tail-repair

When disabled, stream repair packets are sent only when packet loss is detected.

## reorder

Reorder UDP datagrams at the receiver. Clients with multiple paths always reorder.

## reorder-hold

Time to wait for a missing datagram.

## reorder-depth

Reorder depth, rounded up to a power of two.

## cc

Send UDP datagrams in stream packets under stream congestion control; recommended on both ends.

## fec

UDP error correction, must be enabled on both ends. Prefers sliding-window correction when supported.

The following options are only used for group-based error correction negotiated with older peers.

## fec-gen

Source packets per group, from `1` to `1024`; at most `256` in short-header mode.

## fec-flush

Maximum wait before closing a partial group.

## fec-min

Minimum number of repair packets requested per group from the peer; `0` adjusts automatically.

## fec-max

Upper limit of repair packets requested per group from the peer; defaults to `fec-gen`.

## fec-target

Target fraction of received datagrams still lost after recovery.

## fec-adapt

Interval for adjusting redundancy requests based on reception.

## harq

When enabled on both ends, additional repair packets may be requested.

## obfs

Raw UDP is used by default. Only one of `obfs` and `look` can be selected.

## obfs-prefix

`none` or `tls`; `tls` only adds a TLS record header.

## autotune

When `obfs` is enabled, periodically compare packet loss between the two prefixes.

## look

Raw UDP is used by default. Only one of `obfs` and `look` can be selected.

## look-name

Preferred domains for the QUIC look handshake, separated by commas or spaces; selected from built-in sites by default.

## renew-flows

Under the QUIC look, prefer replacing the outer UDP connection when a path stops receiving responses, preserving the session and existing streams.

## hello

Use dual-key ClientHello on the first attempt, then select automatically based on the server response.

## rests

Pause keepalive when the QUIC session is idle with no open streams, and resume on demand.

## dialer-proxy

The upstream proxy must support UDP.
