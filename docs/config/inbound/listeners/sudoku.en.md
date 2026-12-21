# Sudoku

Sudoku has two versions, v1 and v2, sharing `type: sudoku` with no version field: an inbound with `users` is v2, and one without is v1. v2 implements the [tsudoku](https://github.com/SUDOKU-ASCII/tsudoku) protocol and uses X25519 keys.

## v1 configuration example

```{.yaml linenums="1"}
listeners:
- name: sudoku-in-1 # Inbound name. It can be matched by an inbound rule.
  type: sudoku # Inbound type.
  port: 8443 # Only a single port is supported
  listen: 0.0.0.0 # Listening address.
  # routing-mark: 0 # Sets the routing-mark for the listening socket (Linux only)
  key: "<server_key>" # Public key from a Sudoku-generated ED25519 key pair, or any UUID used as a shared key
  aead-method: chacha20-poly1305 # chacha20-poly1305, aes-128-gcm, or none (not recommended; none provides no AEAD protection)
  padding-min: 1 # Minimum padding ratio (0-100)
  padding-max: 15 # Maximum padding ratio (0-100, must be >= padding-min)
  table-type: prefer_ascii # prefer_ascii, prefer_entropy, up_ascii_down_entropy, or up_entropy_down_ascii
  # custom-table: xpxvvpvv # Custom byte layout containing 2 x, 2 p, and 4 v characters; applies only to the entropy direction
  # custom-tables: ["xpxvvpvv", "vxpvxvvp"] # List of byte layouts for rotation; overrides custom-table when non-empty
  handshake-timeout: 5 # Optional, in seconds
  enable-pure-downlink: false # false uses bandwidth-optimized downlink; true uses pure Sudoku downlink
  httpmask:
    disable: false # true disables all HTTP masking and tunneling
    mode: legacy # legacy (default), stream (split-stream), poll, auto (stream first, then poll), or ws (WebSocket tunnel)
    # path-root: "" # First-level HTTP tunnel path prefix; both sides must match. For example, "aabbcc" or "/aabbcc/" maps to /aabbcc/session, /aabbcc/stream, /aabbcc/api/v1/upload, and /aabbcc/ws
  # Optionally pass rejected HTTPMask traffic to another service sharing the same port:
  # fallback: "127.0.0.1:80"
  # Legacy-compatible forms of the httpmask fields:
  # disable-http-mask: false
  # http-mask-mode: legacy
  # path-root: ""
  # mux-option:
  #   padding: true
  #   brutal:
  #     enabled: true
  #     up: 1000 # Mbps by default
  #     down: 1000
```

## v2 configuration example

```{.yaml linenums="1"}
listeners:
- name: sudoku-in-v2 # Inbound name. It can be matched by an inbound rule.
  type: sudoku # Inbound type.
  port: 8443 # Single port; v2 also listens for native UDP on the same port
  listen: 0.0.0.0 # Listening address.
  key: "<server_private_key>" # server private key, PrivateKey from mihomo generate sudoku-v2-keypair
  users: # presence of this field selects v2
    - key: "<user_credential>" # user credential, Credential from mihomo generate sudoku-v2-user
      alias: alice # optional username for logs and IN-USER rules; defaults to the UID in hex
  # padding-rate: 0  # shared by v1 and v2
  # udp-mode: "on"   # on (default, native UDP on the same port) / off / force
  httpmask:
    disable: false
```

Generate the server key pair with `mihomo generate sudoku-v2-keypair` and the user key and credential with `mihomo generate sudoku-v2-user`; both commands also print a ready-to-copy Lazy-Config.

[General Fields](./index.md)

## key

v1: Public key from a Sudoku-generated ED25519 key pair, or any UUID used as a shared key.

v2: The server private key, the `PrivateKey` printed by `mihomo generate sudoku-v2-keypair`.

## users

v2 only. List of users; its presence selects v2. Each user:

- `key`: the user credential, the `Credential` printed by `mihomo generate sudoku-v2-user`.
- `alias`: optional username for logs and IN-USER rules; defaults to the UID in hex.

## aead-method

v1 only. Available values: `chacha20-poly1305`, `aes-128-gcm`, and `none`. Using `none` is discouraged because it provides no AEAD protection.

## padding-min / padding-max

v1 only. Minimum / maximum padding ratio (0-100); `padding-max` must be greater than or equal to `padding-min`. v2 uses `padding-rate` instead.

## padding-rate

Shared by v1 and v2. Padding ratio in the range `0`-`1`, default `0`. Each write picks a random padding probability between `0` and this value.

## udp-mode

v2 only.

- `on` (default): native UDP is served on the same port.
- `off`: UDP also goes through the TCP session.
- `force`: only native UDP is served and TCP is not listened on; intended for clients with `udp-mode: force`. httpmask cannot be enabled and fallback has no effect.

## handshake-timeout

v1 only. Optional, in seconds.

## table-type

v1 only. `prefer_ascii`, `prefer_entropy`, `up_ascii_down_entropy`, or `up_entropy_down_ascii`. v2 does not read this field.

## custom-table / custom-tables

v1 only. Custom byte layouts (`x`/`v`/`p`), applied only to the entropy direction; a non-empty `custom-tables` overrides `custom-table`.

## enable-pure-downlink

v1 only. Selects the downlink mode: `false` uses bandwidth-optimized downlink, while `true` uses pure Sudoku downlink.

## httpmask

Enabled by default in v1. In v2 it is enabled only when this object is present and not `disable`d, and v2 recognizes only `disable`.

### httpmask.disable

Whether to disable all HTTP masking / tunneling.

### httpmask.mode

v1 only. Optional: `legacy` (default), `stream` (split-stream), `poll`, `auto` (stream first, then poll), `ws` (WebSocket tunnel). `stream`/`poll`/`auto`/`ws` support CDN or reverse proxy usage.

### httpmask.path-root

v1 only. First-level path prefix for the HTTP tunnel endpoint. Both sides must match. For example, `aabbcc` or `/aabbcc/` maps to `/aabbcc/session`, `/aabbcc/stream`, `/aabbcc/api/v1/upload`, and `/aabbcc/ws`.

## fallback

Optional. In v1 it forwards raw bytes of connectable requests to another service, commonly to share a port. In v2 it handles connections that fail the handshake and can share a port with another service.
