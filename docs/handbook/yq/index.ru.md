# yq for mihomo

Используйте `yq` для чтения, фильтрации, редактирования и объединения структурированных данных из командной строки. Это руководство предназначено для yq, интегрированного в mihomo.

## Основы использования {: #basic-usage }

Официальный бинарник mihomo содержит встроенную подкоманду `yq` — вызывайте её как `mihomo yq`, отдельная установка yq не требуется. Передайте выражение первым аргументом `mihomo yq`; конечный `-` означает стандартный ввод.

Чтобы прочитать параметр, передайте его ключ в качестве выражения. Пример ниже считывает значение `port`:

```bash
mihomo yq '.port' - <<'YAML'
port: 7890
mode: rule
YAML
```

Результат:

```yaml
7890
```

Чтобы изменить параметр, присвойте новое значение через `=`. Пример ниже устанавливает `port` в 7891 и выводит результат в стандартный поток:

```bash
mihomo yq '.port = 7891' - <<'YAML'
port: 7890
mode: rule
YAML
```

Результат:

```yaml
port: 7891
mode: rule
```

Чтобы изменить файл конфигурации напрямую, укажите имя файла последним аргументом с `-i` для записи на место:

```bash
mihomo yq -i '.port = 7891' config.yaml
```

Выполните `mihomo yq --help`, чтобы увидеть все флаги. Дополнительные возможности — в содержании ниже.

## Содержание {: #contents }

- [Команды](commands.md) · [Файлы выражений](commands.md#expression-files) · [Справочник по флагам](commands.md#flag-reference) · [Безопасность](commands.md#security)
- [Форматы](formats.md) · [Форматирование вывода](formats.md#output-formatting) · [Front matter](formats.md#front-matter)
- [JSON и JSON Lines](formats.md#json-and-json-lines) · [Base64](formats.md#base64) · [Base64url](formats.md#base64url) · [URI-кодирование](formats.md#uri-encoding) · [Переменные Shell](formats.md#shell-variables)
- [Рецепты](recipes.md) · [Советы и устранение неполадок](tips.md)
- [Указатель операторов](operator-index.md) · [Операторы](operators-traverse.md)
