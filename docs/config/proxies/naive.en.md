# Naive

```{.yaml linenums="1"}
proxies:
  - name: naive
    type: naive
    server: proxy.example.com
    port: 443
    username: username
    password: password
    # protocol: https # Default https; http and quic are also supported
    # udp: true # Allow routing to select this node to forward UDP; requires udp-over-tcp to be enabled too. Both default to false
    # udp-over-tcp: true # Forward UDP over CONNECT streams; the server must support UoT
    # udp-over-tcp-version: 1 # 1 or 2, default 1
    # sni: proxy.example.com # Optional. server is kept as the actual resolution and dial address
    # ech-opts: # Only for https and quic; when enabled, ECH negotiation must succeed
    #   enable: true
    #   # config: "..." # Base64-encoded ECHConfigList. When omitted, the HTTPS record of the proxy domain is queried
    #   # query-server-name: ech.example.com # Override only the ECH query name; defaults to sni, or server when sni is unset
    # idle-timeout: 600 # Stream idle ceiling in seconds, Android default 300. Checked every minute; the ceiling for expired or rotated tunnels is reduced to 1/10
    # tunnel-timeout: 1800 # Rotation period for HTTPS and QUIC tunnel partitions in seconds, Android default 600. On expiry the next dial rotates; existing streams continue to be usable
    # Both may be omitted; 0 uses the default. Empty ca uses the Chrome Root Store; PEM content replaces the trust root
    # ca: |
    #   -----BEGIN CERTIFICATE-----
    #   ...
    #   -----END CERTIFICATE-----
    # insecure-concurrency: 2 # Optional. Increasing the number of concurrent tunnels reduces protection against traffic analysis
    # extra-headers: "X-Example: value\r\nX-Other: value"
    # ip-version: dual
    # dialer-proxy: proxy-group
```

[Common fields](./index.md)

## protocol

Default `https`; `http` and `quic` are also supported.

## udp

Allows routing to select this node to forward UDP; requires `udp-over-tcp` to be enabled too. Both `udp` and `udp-over-tcp` default to `false`.

## udp-over-tcp

Forwards UDP over CONNECT streams; the server must support UoT.

## udp-over-tcp-version

`1` or `2`, default `1`.

## sni

Optional. `server` is kept as the actual resolution and dial address.

## ech-opts

Only for `https` and `quic`; when enabled, ECH negotiation must succeed.

### config

Base64-encoded ECHConfigList. When omitted, the HTTPS record of the proxy domain is queried.

### query-server-name

Overrides only the ECH query name; defaults to `sni`, or `server` when `sni` is unset.

## idle-timeout

Stream idle ceiling in seconds, Android default 300. Checked every minute; the ceiling for expired or rotated tunnels is reduced to 1/10.

## tunnel-timeout

Rotation period for HTTPS and QUIC tunnel partitions in seconds, Android default 600. On expiry the next dial rotates; existing streams continue to be usable.

Both this and `idle-timeout` may be omitted; `0` uses the default.

## ca

Empty uses the Chrome Root Store; PEM content replaces the trust root.

## insecure-concurrency

Optional. Increasing the number of concurrent tunnels reduces protection against traffic analysis.
