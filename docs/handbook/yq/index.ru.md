# yq for mihomo

Используйте `yq` для чтения, фильтрации, редактирования и объединения структурированных данных из командной строки. Это руководство предназначено для yq, интегрированного в mihomo.

## Основы использования {: #basic-usage }

Приведённое ниже выражение читает YAML из стандартного ввода и выбирает запись, у которой `name` равно `Foo`. Конечный `-` предписывает yq читать из стандартного ввода.

```bash
yq '.[] | select(.name == "Foo")' - <<'YAML'
- name: Foo
  numBuckets: 0
- name: Bar
  numBuckets: 0
YAML
```

Результат:

```yaml
name: Foo
numBuckets: 0
```

## Содержание {: #contents }

- [Команды](commands.md) · [Файлы выражений](commands.md#expression-files) · [Справочник по флагам](commands.md#flag-reference) · [Безопасность](commands.md#security)
- [Форматы](formats.md) · [Форматирование вывода](formats.md#output-formatting) · [Front matter](formats.md#front-matter)
- [JSON и JSON Lines](formats.md#json-and-json-lines) · [Base64](formats.md#base64) · [Base64url](formats.md#base64url) · [URI-кодирование](formats.md#uri-encoding) · [Переменные Shell](formats.md#shell-variables)
- [Рецепты](recipes.md) · [Советы и устранение неполадок](tips.md)
- [Указатель операторов](operator-index.md) · [Операторы](operators-traverse.md)
