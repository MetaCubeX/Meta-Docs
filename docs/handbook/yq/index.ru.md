# yq for mihomo

Используйте `yq` для чтения, фильтрации, редактирования и объединения структурированных данных из командной строки. Это руководство предназначено для yq, интегрированного в mihomo.

## Содержание {: #contents }

- [Как работают выражения](#how-expressions-work)
- [Команды](commands.md) · [Файлы выражений](commands.md#expression-files) · [Справочник по флагам](commands.md#flag-reference) · [Безопасность](commands.md#security)
- [Форматы](formats.md) · [Форматирование вывода](formats.md#output-formatting) · [Front matter](formats.md#front-matter)
- [JSON и JSON Lines](formats.md#json-and-json-lines) · [Base64](formats.md#base64) · [Base64url](formats.md#base64url) · [URI-кодирование](formats.md#uri-encoding) · [Переменные Shell](formats.md#shell-variables)
- [Рецепты](recipes.md) · [Советы и устранение неполадок](tips.md)
- [Указатель операторов](operator-index.md) · [Операторы](operators-traverse.md)

## Как работают выражения {: #how-expressions-work }

Выражение обрабатывает последовательность узлов. Каждый узел имеет значение и может нести ключ, родителя, путь, YAML-тег, комментарии и расположение в исходном коде. Точка `.` означает текущий узел, конвейер `|` передаёт результаты одной операции следующей.

Заключите конвейер в квадратные скобки, чтобы собрать его результаты в один массив.

```bash
yq '[.root.items[] | select(.type == "fruit") | .name]' fruit.yml
```

```yaml
- apple
- banana
```

### Выбор способа присваивания {: #choosing-an-assignment }

В `.a = .b` обе стороны видят входные данные присваивания: значение соседнего узла `.b` копируется в `.a`. В `.a |= .b` правая часть выполняется отдельно для каждой цели, поэтому читается `.a.b`. Используйте `|=`, когда нужно преобразовать предыдущее значение.

```bash
printf '%s\n' 'a: {b: inner}' 'b: outer' | yq '.a = .b' -
# a: outer
# b: outer

printf '%s\n' 'a: {b: inner}' 'b: outer' | yq '.a |= .b' -
# a: inner
# b: outer
```

Конвейер имеет низкий приоритет. В первой команде ниже присваивание получает только отобранное отображение. Во второй скобки делают всю выборку целью присваивания, и результат включает каждый элемент документа. Это различие особенно важно при использовании `-i`.

```bash
yq '.root.items[] | select(.name == "apple") | .name = "pear"' fruit.yml
yq '(.root.items[] | select(.name == "apple") | .name) = "pear"' fruit.yml
```

Используйте [with](operators-update.md#with), чтобы внести несколько изменений в один выбранный узел, или [variables](operators-system.md#variables), чтобы другая часть документа оставалась в области видимости.
