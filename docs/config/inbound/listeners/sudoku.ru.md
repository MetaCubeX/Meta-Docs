# Sudoku

Sudoku существует в двух версиях, v1 и v2, которые используют один и тот же `type: sudoku` без поля версии: inbound с `users` — это v2, без него — v1. v2 реализует протокол [tsudoku](https://github.com/SUDOKU-ASCII/tsudoku) и использует ключи X25519.

## Пример конфигурации v1

```{.yaml linenums="1"}
listeners:
- name: sudoku-in-1 # Имя входящего соединения, может использоваться для сопоставления с правилами входящих соединений
  type: sudoku # Тип входящего соединения
  port: 8443 # Поддерживается только один порт
  listen: 0.0.0.0 # Адрес прослушивания
  # routing-mark: 0 # Устанавливает routing-mark для прослушивающего сокета (только в Linux)
  key: "<server_key>" # Открытый ключ из пары ED25519 или любой UUID в качестве ключа
  aead-method: chacha20-poly1305 # chacha20-poly1305, aes-128-gcm или none (не рекомендуется; none не обеспечивает защиту AEAD)
  padding-min: 1 # Минимальный коэффициент заполнения (0-100)
  padding-max: 15 # Максимальный коэффициент заполнения (0-100, должен быть >= padding-min)
  table-type: prefer_ascii # prefer_ascii, prefer_entropy, up_ascii_down_entropy или up_entropy_down_ascii
  # custom-table: xpxvvpvv # Раскладка из 2 x, 2 p и 4 v; действует только для направления entropy
  # custom-tables: ["xpxvvpvv", "vxpvxvvp"] # Список раскладок для ротации; если не пуст, переопределяет custom-table
  handshake-timeout: 5 # Опционально, в секундах
  enable-pure-downlink: false # false = оптимизированный по пропускной способности режим; true = чистый нисходящий канал Sudoku
  httpmask:
    disable: false # true отключает всю HTTP-маскировку и туннелирование
    mode: legacy # legacy (по умолчанию), stream (split-stream), poll, auto (сначала stream, затем poll), ws (туннель WebSocket)
    # path-root: "" # Префикс пути первого уровня HTTP-туннеля, должен совпадать на обеих сторонах. Например, "aabbcc" или "/aabbcc/" соответствует /aabbcc/session, /aabbcc/stream, /aabbcc/api/v1/upload и /aabbcc/ws
  # При отклонении HTTPMask исходные данные можно передать другому сервису на том же порту:
  # fallback: "127.0.0.1:80"
  # Совместимые варианты записи параметров объекта httpmask:
  # disable-http-mask: false
  # http-mask-mode: legacy
  # path-root: ""
  # mux-option:
  #   padding: true
  #   brutal:
  #     enabled: true
  #     up: 1000 # по умолчанию в Mbps
  #     down: 1000
```

## Пример конфигурации v2

```{.yaml linenums="1"}
listeners:
- name: sudoku-in-v2 # Имя входящего соединения, может использоваться для сопоставления с правилами входящих соединений
  type: sudoku # Тип входящего соединения
  port: 8443 # Один порт; v2 также слушает нативный UDP на этом же порту
  listen: 0.0.0.0 # Адрес прослушивания
  key: "<server_private_key>" # приватный ключ сервера, PrivateKey из mihomo generate sudoku-v2-keypair
  users: # наличие поля включает v2
    - key: "<user_credential>" # учётные данные пользователя, Credential из mihomo generate sudoku-v2-user
      alias: alice # опциональное имя для журналов и правил IN-USER; по умолчанию — UID в шестнадцатеричном виде
  # padding-rate: 0  # общее для v1 и v2
  # udp-mode: "on"   # on (по умолчанию, нативный UDP на том же порту) / off / force
  httpmask:
    disable: false
```

Пару ключей сервера создайте командой `mihomo generate sudoku-v2-keypair`, а ключ и учётные данные пользователя — `mihomo generate sudoku-v2-user`; обе команды также выводят готовую к копированию Lazy-Config.

[Общие поля](./index.md)

## key

v1: открытый ключ из пары ED25519, сгенерированной sudoku, или любой UUID в качестве ключа.

v2: приватный ключ сервера — `PrivateKey`, выведенный `mihomo generate sudoku-v2-keypair`.

## users

Только v2. Список пользователей; наличие поля включает v2. Каждый пользователь:

- `key`: учётные данные пользователя — `Credential`, выведенный `mihomo generate sudoku-v2-user`.
- `alias`: опциональное имя для журналов и правил IN-USER; по умолчанию — UID в шестнадцатеричном виде.

## aead-method

Только v1. Возможные значения: `chacha20-poly1305`, `aes-128-gcm`, `none`. Использование `none` не рекомендуется, поскольку этот режим не обеспечивает защиту AEAD.

## padding-min / padding-max

Только v1. Минимальный / максимальный коэффициент заполнения (0-100); `padding-max` должен быть не меньше `padding-min`. В v2 используется `padding-rate`.

## padding-rate

Общее для v1 и v2. Коэффициент заполнения в диапазоне `0`-`1`, по умолчанию `0`. При каждой записи случайным образом выбирается вероятность заполнения от `0` до этого значения.

## udp-mode

Только v2.

- `on` (по умолчанию): нативный UDP предоставляется на том же порту.
- `off`: UDP также идёт через TCP-сессию.
- `force`: предоставляется только нативный UDP, TCP не прослушивается; предназначено для клиентов с `udp-mode: force`. httpmask не может быть включён, fallback не действует.

## handshake-timeout

Только v1. Опционально, в секундах.

## table-type

Только v1. `prefer_ascii`, `prefer_entropy`, `up_ascii_down_entropy` или `up_entropy_down_ascii`. v2 не читает это поле.

## custom-table / custom-tables

Только v1. Пользовательские раскладки байтов (x/v/p), действуют только для направления entropy; непустой `custom-tables` переопределяет `custom-table`.

## enable-pure-downlink

Только v1. Выбирает режим нисходящего канала: `false` использует оптимизированный по пропускной способности режим, `true` — чистый нисходящий канал Sudoku.

## httpmask

В v1 включён по умолчанию. В v2 включается только если объект присутствует и не отключён через `disable`, при этом v2 распознаёт только `disable`.

### httpmask.disable

Отключать ли всю HTTP-маскировку и туннелирование.

### httpmask.mode

Только v1. Опционально: `legacy` (по умолчанию), `stream` (split-stream), `poll`, `auto` (сначала stream, затем poll), `ws` (туннель WebSocket). Режимы `stream`/`poll`/`auto`/`ws` поддерживают работу через CDN или обратный прокси.

### httpmask.path-root

Только v1. Префикс пути первого уровня для HTTP-туннеля, должен совпадать на обеих сторонах. Например, `aabbcc` или `/aabbcc/` соответствует `/aabbcc/session`, `/aabbcc/stream`, `/aabbcc/api/v1/upload`, `/aabbcc/ws`.

## fallback

Опционально. В v1 передаёт исходные данные подключаемых запросов другому сервису, часто для совместного использования порта. В v2 обрабатывает соединения, у которых не удалось выполнить рукопожатие, и может работать с другим сервисом на том же порту.
