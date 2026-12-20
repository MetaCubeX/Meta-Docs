# Naive

```{.yaml linenums="1"}
listeners:
  - name: naive-in-1
    type: naive
    port: 10823 # Поддерживает несколько портов или диапазонов портов, например 10823,10825-10827
    listen: 0.0.0.0
    # routing-mark: 0 # Только для Linux
    # rule: sub-rule-name1
    # proxy: DIRECT
    # Настройте хотя бы одного пользователя; входящий трафик можно сопоставить через IN-TYPE,NAIVE и IN-USER
    users:
      - username: alice
        password: change-me
    # По умолчанию прослушивается только tcp. tcp предоставляет HTTPS (HTTP/2, HTTP/1.1), udp — QUIC (HTTP/3)
    # Оба транспорта автоматически распознают UoT v1 и v2. Для передачи UDP-назначений не нужен дополнительный udp-листенер
    # Только в доверенных сетях можно прослушивать лишь tcp и опустить сертификат и закрытый ключ, чтобы использовать открытый HTTP/1.1
    network: ["tcp", "udp"]
    certificate: ./server.crt # Содержимое PEM или путь к файлу
    private-key: ./server.key # Содержимое PEM или путь к файлу
    # client-auth-type: require-and-verify # mTLS, настраивается так же, как trusttunnel
    # client-auth-cert: ./client-ca.crt
    # ech-key: ./ech.pem # Создаётся командой mihomo generate ech-keypair <открытый домен>
    # congestion-controller: bbr # Только для QUIC
    # cwnd: 32
    # bbr-profile: standard
```

[Общие поля](./index.md)

## port

Поддерживает несколько портов или диапазонов портов, например `10823,10825-10827`.

## users

Настройте хотя бы одного пользователя; входящий трафик можно сопоставить через `IN-TYPE,NAIVE` и `IN-USER`.

## network

По умолчанию прослушивается только `tcp`. `tcp` предоставляет HTTPS (HTTP/2, HTTP/1.1), `udp` — QUIC (HTTP/3). Оба транспорта автоматически распознают UoT v1 и v2; для передачи UDP-назначений не нужен дополнительный `udp`-листенер.

Только в доверенных сетях можно прослушивать лишь `tcp` и опустить сертификат и закрытый ключ, чтобы использовать открытый HTTP/1.1.

## certificate / private-key

Содержимое PEM или путь к файлу.

## client-auth-type

mTLS, настраивается так же, как trusttunnel.

## ech-key

Создаётся командой `mihomo generate ech-keypair <открытый домен>`.

## congestion-controller

Только для QUIC.
