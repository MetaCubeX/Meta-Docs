# Sudoku

Sudoku существует в двух версиях, v1 и v2, которые используют один и тот же `type: sudoku` без поля версии: outbound с `server-key` — это v2, без него — v1. v2 реализует протокол [tsudoku](https://github.com/SUDOKU-ASCII/tsudoku) и использует ключи X25519.

## Пример конфигурации v1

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

## Пример конфигурации v2

```{.yaml linenums="1"}
proxies:
  - name: sudoku-v2
    type: sudoku
    server: 1.2.3.4
    port: 443
    key: "<client_private_key>"       # приватный ключ пользователя, PrivateKey из mihomo generate sudoku-v2-user
    server-key: "<server_public_key>" # публичный ключ сервера, PublicKey из mihomo generate sudoku-v2-keypair; наличие поля включает v2
    # padding-rate: 0  # общее для v1 и v2; в v2 заменяет padding-min / padding-max
    # udp-mode: "on"   # on (по умолчанию) / off / force
    # conns: 2
    table-type: prefer_ascii # в v2 поддерживаются только prefer_ascii или prefer_entropy
    httpmask:
      disable: false
      # tls: true
      # host: ""
```

Пару ключей сервера создайте командой `mihomo generate sudoku-v2-keypair`, а ключ и учётные данные пользователя — `mihomo generate sudoku-v2-user`; обе команды также выводят готовую к копированию Lazy-Config.

[Общие поля](./index.md)

## name

Обязательно, имя прокси, не должно повторяться.

## type

Обязательно, тип прокси-узла, здесь `sudoku`.

## server

Обязательно, сервер прокси-узла (домен/IP).

## port

Обязательно, порт прокси-узла.

## key

v1: если вы используете пару ключей ED25519, сгенерированную sudoku, укажите приватный ключ из пары, иначе используйте тот же UUID, что и на сервере.

v2: укажите приватный ключ пользователя — `PrivateKey`, выведенный `mihomo generate sudoku-v2-user`. Сервер использует `Credential` из этой команды как `key` соответствующего пользователя (см. [конфигурацию inbound](../inbound/listeners/sudoku.ru.md#users)).

## server-key

Только v2. Публичный ключ сервера — `PublicKey`, выведенный `mihomo generate sudoku-v2-keypair`. Наличие поля включает v2, отсутствие — v1.

## aead-method

Только v1. Возможные значения: `chacha20-poly1305`, `aes-128-gcm`, `none`. Использование `none` не рекомендуется, поскольку этот режим не обеспечивает защиту AEAD.

## padding-min / padding-max

Только v1. `padding-min` — минимальный коэффициент заполнения (0-100), `padding-max` — максимальный (0-100), он должен быть не меньше `padding-min`. В v2 используется `padding-rate`.

## padding-rate

Общее для v1 и v2. Коэффициент заполнения в диапазоне `0`-`1`, по умолчанию `0`. При каждой записи случайным образом выбирается вероятность заполнения от `0` до этого значения. В v2 заменяет `padding-min` / `padding-max`.

## udp-mode

Только v2.

- `on` (по умолчанию): UDP идёт через нативный UDP / QUIC, используя тот же порт, что и TCP.
- `off`: UDP также идёт через TCP-сессию.
- `force`: и TCP, и UDP идут через нативный UDP / QUIC; можно сочетать с HTTP/3.

## conns

Только v2. Размер пула сессий, по умолчанию `2`.

## table-type

v1: `prefer_ascii`, `prefer_entropy`, `up_ascii_down_entropy` или `up_entropy_down_ascii`.

v2: только `prefer_ascii` или `prefer_entropy`, одна раскладка для всей сессии; сервер принимает любую из них.

## custom-table

Только v1. Опциональная пользовательская раскладка байтов. Она должна содержать 2 `x`, 2 `p` и 4 `v` в любой комбинации и действует только для направления entropy.

## custom-tables

Только v1. Опциональный список пользовательских раскладок байтов (x/v/p); если список не пуст, он переопределяет `custom-table`.

## multiplex

Только v1. Необязательно: `off` (по умолчанию), `auto` (повторно использует только нижележащее соединение HTTPMask), `on` (включает Sudoku mux с несколькими целями в одном сеансе поверх raw TCP или HTTPMask).

## httpmask

В v1 включён по умолчанию. В v2 включается только если объект присутствует и не отключён через `disable`; v2 распознаёт только `disable`, `tls` и `host`.

### httpmask.disable

Отключать ли всю HTTP-маскировку и туннелирование.

### httpmask.mode

Только v1. Опционально: `legacy` (по умолчанию), `stream` (split-stream), `poll`, `auto` (сначала stream, затем poll), `ws` (туннель WebSocket). Режимы `stream`/`poll`/`auto`/`ws` поддерживают работу через CDN или обратный прокси.

### httpmask.tls

Опционально: в v1 действует только в режимах `stream`/`poll`/`auto`/`ws`; `true` принудительно включает HTTPS, `false` — HTTP без автоматического определения по порту.

### httpmask.host

Опционально: переопределяет Host/SNI (поддерживает `example.com` или `example.com:443`). В v1 действует только в режимах `stream`/`poll`/`auto`/`ws`; в v2 влияет только на домен, а подключение всё равно выполняется к `server:port`.

### httpmask.path-root

Только v1. Префикс пути первого уровня для HTTP-туннеля (должен совпадать на обеих сторонах), например `aabbcc` соответствует `/aabbcc/session`, `/aabbcc/stream`, `/aabbcc/api/v1/upload`, `/aabbcc/ws`.

### httpmask.multiplex

Только v1. Параметр для совместимости со старой конфигурацией. Если задан, имеет приоритет над верхнеуровневым `multiplex`.

## enable-pure-downlink

Только v1. Выбирает режим нисходящего канала: `false` использует оптимизированный по пропускной способности режим, `true` — чистый нисходящий канал Sudoku. Настройка должна совпадать с сервером.
