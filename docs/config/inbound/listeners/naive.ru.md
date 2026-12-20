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
    # Следующие два параметра настраивают mTLS; если для client-auth-type установлено значение "verify-if-given" или "require-and-verify", client-auth-cert не должен быть пустым
    # client-auth-type: "" # Возможные значения: "", "request", "require-any", "verify-if-given", "require-and-verify"
    # client-auth-cert: string # Сертификат в формате PEM или путь к сертификату
    # ech-key: ./ech.pem # Создаётся командой mihomo generate ech-keypair <открытый домен>
    # congestion-controller: bbr # Только для QUIC; доступные значения: cubic, new_reno, bbr_meta_v1, bbr_meta_v2, bbr (bbr эквивалентен bbr_meta_v2)
    # cwnd: 32 # Начальный размер окна перегрузки в пакетах; 0 означает значение по умолчанию 32
    # bbr-profile: standard # Действует только для bbr/bbr_meta_v2; доступные значения: standard (по умолчанию), conservative, aggressive
```

[Общие поля](./index.md)
