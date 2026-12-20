# Naive

```{.yaml linenums="1"}
proxies:
  - name: naive
    type: naive
    server: proxy.example.com
    port: 443
    username: username
    password: password
    # protocol: https
    # udp: true
    # udp-over-tcp: true
    # udp-over-tcp-version: 1
    # sni: proxy.example.com
    # ech-opts:
    #   enable: true
    #   config: "..."
    #   query-server-name: ech.example.com
    # idle-timeout: 600
    # tunnel-timeout: 1800
    # ca: |
    #   -----BEGIN CERTIFICATE-----
    #   ...
    #   -----END CERTIFICATE-----
    # insecure-concurrency: 2
    # extra-headers: "X-Example: value\r\nX-Other: value"
    # ip-version: dual
    # dialer-proxy: proxy-group
```

[Общие поля](./index.md)

## name

Обязательно, имя прокси, не должно повторяться.

## type

Обязательно, тип прокси-узла, здесь `naive`.

## server

Обязательно, сервер прокси-узла (домен/IP).

## port

Обязательно, порт прокси-узла.

## username

Имя пользователя для аутентификации.

## password

Пароль для аутентификации.

## protocol

По умолчанию `https`; также поддерживаются `http` и `quic`.

## udp

Разрешает маршрутизации выбрать этот узел для передачи UDP; требуется также включить `udp-over-tcp`. Оба параметра, `udp` и `udp-over-tcp`, по умолчанию `false`.

## udp-over-tcp

Передаёт UDP через CONNECT-поток; сервер должен поддерживать UoT.

## udp-over-tcp-version

`1` или `2`, по умолчанию `1`.

## sni

Необязательно. `server` сохраняется как фактический адрес для разрешения и установления соединения.

## ech-opts

Только для `https` и `quic`; при включении согласование ECH должно пройти успешно.

### config

ECHConfigList в кодировке Base64. Если не указан, запрашивается HTTPS-запись домена прокси.

### query-server-name

Переопределяет только имя запроса ECH; по умолчанию `sni`, а если `sni` не задан — `server`.

## idle-timeout

Предел времени простоя потока в секундах, по умолчанию в Android 300. Проверка раз в минуту; для истёкших или обновлённых туннелей предел уменьшается до 1/10.

## tunnel-timeout

Период ротации разделов туннелей HTTPS и QUIC в секундах, по умолчанию в Android 600. По истечении ротация происходит при следующем подключении; существующие потоки продолжают работать.

Этот параметр и `idle-timeout` можно опустить; `0` означает значение по умолчанию.

## ca

Пустой параметр использует Chrome Root Store; содержимое PEM заменяет корень доверия.

## insecure-concurrency

Необязательно. Увеличение числа параллельных туннелей снижает защиту от анализа трафика.
