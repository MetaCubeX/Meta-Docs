# Mieru

```{.yaml linenums="1"}
listeners:
- name: mieru-in-1
  type: mieru
  port: 10818
  listen: 0.0.0.0
  # routing-mark: 0 # Sets the routing-mark for the listening socket (Linux only)
  transport: TCP # Supports TCP or UDP
  users:
    username1: password1
    username2: password2
  # A base64 string used to fine-tune network behavior
  # traffic-pattern: ""
  # user-hint-is-mandatory: false # Deprecated
  # Close the underlying TCP connection after both upstream and downstream have been idle for this many seconds. Minimum is 60.
  # tcp-idle-timeout: 1800
```

[General Fields](./index.md)
