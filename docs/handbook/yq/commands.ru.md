# Команды {: #commands }
```text
mihomo yq [eval | e] [flags] [expression] [file ...]
mihomo yq eval-all [flags] [expression] [file ...]
mihomo yq ea [flags] [expression] [file ...]
mihomo yq help [command]
```
### Вычисление {: #evaluate }
`eval` (псевдоним `e`) используется по умолчанию. Он читает каждый документ в порядке следования файлов, выполняет выражение над этим документом и выводит результаты, прежде чем перейти к следующему. Если выражение опущено, выводятся входные данные — как при использовании `.`. При вводе по конвейеру mihomo yq определяет завершающий `-` автоматически. Явно укажите `-`, чтобы поместить поток среди других файлов.
```bash
mihomo yq fruit.yml
mihomo yq e '.root.items | length' fruit.yml
printf '%s\n' 'root: {items: []}' | mihomo yq '.root.items | length' fruit.yml -
mihomo yq eval --help
```
### Вычисление всех {: #evaluate-all }
`eval-all` (псевдоним `ea`) загружает все документы из всех входных источников в память и выполняет одно выражение над ними. Используйте его, когда операции нужно видеть несколько документов. Для больших входных данных, которые можно обрабатывать независимо, `eval` расходует меньше памяти.
```bash
# Merge two single-document files, with local values taking precedence
mihomo yq ea 'select(fi == 0) * select(fi == 1)' base.yml local.yml

# Apply an overlay from standard input
printf '%s\n' 'enabled: true' | mihomo yq ea 'select(fi == 0) * select(fi == 1)' base.yml -

# Fold any number of documents in the order the shell supplies them
mihomo yq ea '. as $doc ireduce ({}; . * $doc)' config/*.yml

# Collect all documents into a single array
mihomo yq ea '[.]' base.yml local.yml
```
`fi` — это [индекс файла](operators-system.md#file-operators), а `di` — [индекс документа](operators-system.md#document-index) внутри файла. Два файла могут содержать по документу с `di == 0`. Для последовательности наложений используйте [reduce](operators-update.md#reduce). [Параметры слияния](operators-aggregate.md#multiply-and-merge) управляют обработкой массивов, новых полей и пользовательских тегов.
### Файлы выражений {: #expression-files }
Сохраните длинное выражение в `edit.yq`. Его можно разбить на несколько строк и использовать `#` для комментариев вне строк.
```text
# Keep the original document and update only fruit.
with(.root.items[] | select(.type == "fruit");
  .name |= upcase |
  .name style = "double"
)
```
```bash
mihomo yq --from-file edit.yq fruit.yml
mihomo yq edit.yq fruit.yml
```
Если первый аргумент — существующий файл с расширением `.yq`, он считается файлом выражения. В Unix автономный сценарий может начинаться с `#!/usr/bin/env yq` и становиться исполняемым командой `chmod +x edit.yq`. Сохраняйте расширение `.yq`. Если выражение похоже на имя существующего файла, используйте `--expression`. Перед позиционными аргументами, начинающимися с дефиса, ставьте `--`, например `mihomo yq -n -- '-1 + 2'`.
### Справочник по флагам {: #flag-reference }
Логические флаги принимают `=true` или `=false`. Используйте `mihomo yq --help` для просмотра параметров используемого бинарного файла и `mihomo yq help eval-all` для справки по конкретной команде.

| Параметр | Действие |
| --- | --- |
| `-h`, `--help` | Вывести справку. |
| `-V`, `--version` | Вывести информацию о версии. |
| `-v`, `--verbose` | Записывать подробную диагностику в стандартный поток ошибок. |
| `--debug-node-info` | Проверить узлы и их метаданные. |
| `--expression EXPR` | Явно задать выражение. |
| `--from-file FILE` | Прочитать выражение из файла. |
| `-n`, `--null-input` | Вычислять без входных данных. Имена файлов опускаются. |
| `-i`, `--inplace` | Заменить первый именованный файл результатом. Первый входной источник должен быть файлом. |
| `-e`, `--exit-status` | Выйти со статусом 1, если нет результатов или все результаты равны null или false. |
| `-p`, `--input-format FORMAT` | Выбрать декодер. По умолчанию `auto`. |
| `-o`, `--output-format FORMAT` | Выбрать кодер. По умолчанию `auto`. Используйте `-o=json` вместо устаревших `-j` или `--tojson`. |
| `-f`, `--front-matter MODE` | `extract` или `process` заголовок YAML первого входного источника. |
| `-I`, `--indent N` | Задать отступ. По умолчанию 2 пробела. Укажите 0 для компактного JSON. |
| `-P`, `--prettyPrint` | Сбросить стили YAML, эквивалентно `... style = ""`. |
| `-r`, `--unwrapScalar` | Выводить скалярные значения без кавычек, цветов и комментариев. Для YAML включено по умолчанию. |
| `-C`, `--colors` | Принудительно включить цветной вывод. |
| `-M`, `--no-colors` | Отключить цветной вывод. |
| `-N`, `--no-doc` | Не выводить разделители документов YAML. |
| `-0`, `--nul-output` | Разделять результаты символом NUL. Если распакованный скаляр содержит NUL, возникает ошибка. |
| `-c`, `--yaml-compact-seq-indent` | Считать маркер последовательности `- ` частью отступа. |
| `--header-preprocess` | Собирать ведущие комментарии и разделители перед вычислением. Включено по умолчанию. |
| `--yaml-fix-merge-anchor-to-spec` | Использовать исправленный приоритет ключа слияния. В mihomo yq, интегрированном в mihomo, выключено по умолчанию. |
| `--string-interpolation` | Вычислять `\(expression)` в строках выражений. Включено по умолчанию. |
| `--shell-key-separator TEXT` | Соединять компоненты пути переменной shell этим текстом. По умолчанию `_`. |
| `--security-disable-env-ops` | Отключить `env`, `strenv` и `envsubst`. |
| `--security-disable-file-ops` | Отключить операторы загрузки файлов. |
| `--security-enable-system-operator` | Разрешить `system` запускать внешние программы. Выключено по умолчанию. |
| `--security-force-never-escape-shell-output` | При `-o=shell -r` подавлять экранирование значений. Небезопасно для выполнения в shell. |

### Безопасность {: #security }
Относитесь к выражениям как к коду. Передавайте пользовательские значения через `strenv` или как входные данные. Для имени поля используйте динамический ключ, например `.[strenv(KEY)]`. Применяйте `eval(strenv(EXPR))` только к доверенным выражениям.
```bash
KEY=name mihomo yq '.root.items[0][strenv(KEY)]' fruit.yml
mihomo yq --security-disable-env-ops --security-disable-file-ops '.root.items' fruit.yml
```
Ограничения на [переменные окружения](operators-system.md#environment-variables) и [операторы загрузки файлов](operators-system.md#load) не затрагивают обработку файлов из командной строки, файлы выражений и `-i`. Включённый оператор [system](operators-system.md#system) может запускать программы с правами и окружением самого процесса. При обработке ненадёжных выражений держите его отключённым. Перед использованием вывода shell в сценарии проверьте его как текст.