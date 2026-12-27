# Форматы {: #formats }

| Формат и псевдонимы | Чтение | Запись | Типичное применение |
| --- | --- | --- | --- |
| `auto`, `a` | Да | Да | Выбрать формат по имени первого входного файла. |
| `yaml`, `y`, `yml` | Да | Да | Документы YAML, включая потоки, разделённые `---`. |
| `json`, `j` | Да | Да | Значения JSON и потоки последовательных значений JSON. |
| `base64` | Да | Да | Текст со стандартным алфавитом Base64. |
| `base64url` | Да | Да | Текст с алфавитом Base64, безопасным для URL. |
| `uri` | Да | Да | Компонент запроса URL. |
| `shell`, `s`, `sh` | Нет | Да | Присваивания переменных shell. |

Когда оба формата равны `auto`, mihomo yq использует распознанное расширение первого входа для обоих направлений. Стандартный ввод и неизвестные расширения по умолчанию считаются YAML. Все файлы в команде используют один декодер. При явно заданном `-p` и автоматическом выводе mihomo yq, интегрированный в mihomo, записывает YAML для совместимости и может выдать предупреждение в стандартный поток ошибок. Задавайте оба флага, чтобы преобразование было предсказуемым, особенно для файлов `.ndjson` и `.jsonl`.
```bash
mihomo yq -p=yaml -o=json '.' fruit.yml
mihomo yq -p=json -o=yaml -P '.' data.json
mihomo yq -p=json -o=json -I=0 '.' events.ndjson
```
Когда закодированные данные находятся внутри поля, используйте операторы [кодирования и декодирования](operators-string.md#encode-and-decode).
### Форматирование вывода {: #output-formatting }
При выводе в терминал цвет включается автоматически. Используйте `-C` для страничного просмотра с поддержкой цвета и `-M` для обычного текста. Круговая обработка YAML сохраняет многие комментарии, кавычки, якоря и стили. При перезаписи документа размещение макета и комментария может измениться. mihomo yq, интегрированный в mihomo, использует библиотеку Go YAML v3. Используйте имена якорей вроде `&remember_name`, поскольку точка в имени якоря может вызвать ошибку разбора.
```bash
printf '%s\n' '{fruit: [apple, pear]}' | mihomo yq -P -I=4 '.' -
```
```yaml
fruit:
    - apple
    - pear
```
Тот же флаг отступа применяется и к JSON.
```bash
printf '%s\n' '{fruit: [apple, pear]}' | mihomo yq -o=json -I=4 '.' -
```
```json
{
    "fruit": [
        "apple",
        "pear"
    ]
}
```
Используйте `-c` для компактной последовательности и `-r=false`, чтобы сохранить стиль и комментарий скаляра.
```bash
printf '%s\n' '{fruit: [apple, pear]}' | mihomo yq -P -c '.' -
```
```yaml
fruit:
- apple
- pear
```
```bash
printf '%s\n' 'fruit: "apple" # ripe' | mihomo yq -r=false '.fruit' -
```
```yaml
"apple" # ripe
```
Для многострочного YAML `-N` подавляет границы `---`. Используйте [split_doc](operators-advanced.md#split-into-documents), чтобы поместить каждое совпадение в отдельный документ потока вывода. Используйте `-0`, чтобы сохранить многострочные строки как отдельные записи shell.
### Фронт-метаданные {: #front-matter }
Сохраните этот файл Markdown как `page.md`.
```markdown
---
title: Orchard
draft: true
---
# Apples

Pick the red ones.
```
`extract` выводит только обработанный заголовок YAML. `process` также записывает закрывающий разделитель и основную часть.
```bash
mihomo yq -f=extract '.draft = false' page.md
```
```yaml
---
title: Orchard
draft: false
```
```bash
mihomo yq -f=process '.draft = false' page.md
```
```markdown
---
title: Orchard
draft: false
---
# Apples

Pick the red ones.
```
В качестве фронт-метаданных обрабатывается только первый вход. Чтобы изменить несколько файлов, запустите отдельную команду для каждого. Перед добавлением `-i` просмотрите результат.
```bash
find . -name '*.md' -exec mihomo yq -f=process '.updated_at = now' {} \;
```
### JSON и JSON Lines {: #json-and-json-lines }
Для обычного JSON используйте `-p=json`, включая последовательные значения и JSON Lines (NDJSON). Декодер использует `encoding/json` из Go. Лишние запятые могут вызвать ошибку разбора. Каждое значение верхнего уровня — это документ со своим `di`.
Используйте `-o=json -I=0`, чтобы выводить по одному компактному значению на строку. Если потребитель ожидает один массив JSON, соберите результаты через `[expression]` или используйте `mihomo yq ea -o=json '[.]'` для нескольких документов. При записи JSON комментарии исчезают, а псевдонимы раскрываются. Чтобы получить блочный YAML из JSON, добавьте `-P -o=yaml`.

**Чтение объекта JSON**
```bash
printf '%s\n' '{"cat": "meow"}' | mihomo yq -p=json -o=yaml -
```
```yaml
cat: meow
```
**Чтение вложенного JSON**
```bash
printf '%s\n' '{"a":"Easy! as one two three","b":{"c":2,"d":[3,4]}}' | mihomo yq -p=json -o=yaml -
```
```yaml
a: Easy! as one two three
b:
  c: 2
  d:
    - 3
    - 4
```
**Запись JSON**
```bash
printf '%s\n' 'cat: meow' | mihomo yq -o=json '.' -
```
```json
{
  "cat": "meow"
}
```
**Запись компактного JSON**
```bash
printf '%s\n' 'cat: meow # this is a comment, and it will be dropped.' | mihomo yq -o=json -I=0 '.' -
```
```json
{"cat":"meow"}
```
**Отбрасывание комментариев YAML**
```bash
printf '%s\n' 'cat: meow # this is a comment, and it will be dropped.' | mihomo yq -o=json '.' -
```
```json
{
  "cat": "meow"
}
```
**Раскрытие псевдонимов**
```bash
mihomo yq -o=json '.' - <<'YAML'
cat: &ref meow
anotherCat: *ref
YAML
```
```json
{
  "cat": "meow",
  "anotherCat": "meow"
}
```
**Запись нескольких результатов**
```bash
printf '%s\n' 'things: [{stuff: cool}, {whatever: cat}]' | mihomo yq -o=json -I=0 '.things[]' -
```
```text
{"stuff":"cool"}
{"whatever":"cat"}
```
**Сохранение нуля в конце чисел с плавающей точкой**
```bash
printf '%s\n' 'percentiles: [50.0, 95.0, 99.0, 99.9]' | mihomo yq -o=json -I=0 '.' -
```
```json
{"percentiles":[50.0,95.0,99.0,99.9]}
```
**Круговая обработка JSON Lines**
```bash
mihomo yq -p=json -o=json -I=0 - <<'JSON'
{"this": "is a multidoc json file"}
{"each": ["line is a valid json document"]}
{"a number": 4}

JSON
```
```text
{"this":"is a multidoc json file"}
{"each":["line is a valid json document"]}
{"a number":4}
```
**Чтение последовательных многострочных значений JSON**
```bash
mihomo yq -p=json -o=json -I=2 - <<'JSON'
{
	"this": "is a multidoc json file"
}
{
	"it": [
		"has",
		"consecutive",
		"json documents"
	]
}
{
	"a number": 4
}

JSON
```
```text
{
  "this": "is a multidoc json file"
}
{
  "it": [
    "has",
    "consecutive",
    "json documents"
  ]
}
{
  "a number": 4
}
```
**Обновление документа по индексу**
```bash
mihomo yq -p=json -o=json -I=0 '(select(di == 1) | .each ) += "cool"' - <<'JSON'
{"this": "is a multidoc json file"}
{"each": ["line is a valid json document"]}
{"a number": 4}

JSON
```
```text
{"this":"is a multidoc json file"}
{"each":["line is a valid json document","cool"]}
{"a number":4}
```
**Обновление документов, содержащих определённое поле**
```bash
mihomo yq -p=json -o=json -I=0 '(select(has("each")) | .each ) += "cool"' - <<'JSON'
{"this": "is a multidoc json file"}
{"each": ["line is a valid json document"]}
{"a number": 4}

JSON
```
```text
{"this":"is a multidoc json file"}
{"each":["line is a valid json document","cool"]}
{"a number":4}
```
**Преобразование JSON Lines в документы YAML**
```bash
mihomo yq -p=json -o=yaml - <<'JSON'
{"this": "is a multidoc json file"}
{"each": ["line is a valid json document"]}
{"a number": 4}

JSON
```
```yaml
this: is a multidoc json file
---
each:
  - line is a valid json document
---
a number: 4
```
### Base64 {: #base64 }
Используйте `-p=base64` для декодирования потока текста и `-o=base64` для кодирования строки. Декодер удаляет окружающие пробелы. Чтобы закодировать всё отображение, сначала сериализуйте его через `@yaml` или `@json`. О преобразованиях внутри документа см. [кодирование и декодирование](operators-string.md#encode-and-decode).

**Декодирование текста**
```bash
printf '%s\n' 'YSBzcGVjaWFsIHN0cmluZw==' | mihomo yq -p=base64 -oy '.' -
```
```yaml
a special string
```
**Декодирование текста UTF-8**
```bash
printf '%s\n' 'V29ya3Mgd2l0aCBVVEYtMTYg8J+Yig==' | mihomo yq -p=base64 -oy '.' -
```
```yaml
Works with UTF-16 😊
```
**Удаление окружающих пробелов**
```bash
mihomo yq -p=base64 -oy '.' - <<'TEXT'

 YSBzcGVjaWFsIHN0cmluZw==

TEXT
```
```yaml
a special string
```
**Кодирование текста**
```bash
printf '%s\n' '"a special string"' | mihomo yq -o=base64 '.' -
```
```text
YSBzcGVjaWFsIHN0cmluZw==
```
**Кодирование поля**
```bash
printf '%s\n' 'coolData: "a special string"' | mihomo yq -o=base64 '.coolData' -
```
```text
YSBzcGVjaWFsIHN0cmluZw==
```
### Base64url {: #base64url }
Base64url использует `-` и `_` вместо `+` и `/`. Кодер включает заполнение. Декодер, безопасный для URL, принимает текст с заполнением и без него.

**Декодирование текста**
```bash
printf '%s\n' 'YSBzcGVjaWFsIHN0cmluZw==' | mihomo yq -p=base64url -oy '.' -
```
```yaml
a special string
```
**Декодирование текста UTF-8**
```bash
printf '%s\n' 'V29ya3Mgd2l0aCBVVEYtMTYg8J-Yig==' | mihomo yq -p=base64url -oy '.' -
```
```yaml
Works with UTF-16 😊
```
**Декодирование символов, безопасных для URL**
```bash
printf '%s\n' 'Pj4tPz8_' | mihomo yq -p=base64url -oy '.' -
```
```yaml
>>-???
```
**Удаление окружающих пробелов**
```bash
mihomo yq -p=base64url -oy '.' - <<'TEXT'

 YSBzcGVjaWFsIHN0cmluZw==

TEXT
```
```yaml
a special string
```
**Кодирование текста**
```bash
printf '%s\n' '"a special string"' | mihomo yq -o=base64url '.' -
```
```text
YSBzcGVjaWFsIHN0cmluZw==
```
**Кодирование поля**
```bash
printf '%s\n' 'coolData: "a special string"' | mihomo yq -o=base64url '.coolData' -
```
```text
YSBzcGVjaWFsIHN0cmluZw==
```
### URI-кодирование {: #uri-encoding }
Формат URI экранирует отдельный компонент запроса. Пробелы становятся `+`, а литеральный плюс — `%2B`. Применяйте его к отдельным значениям URL.
```bash
mihomo yq -n -o=uri '"a b+c&d"'
```
```text
a+b%2Bc%26d
```
```bash
printf '%s' 'a+b%2Bc%26d' | mihomo yq -p=uri -o=yaml '.' -
```
```text
a b+c&d
```
### Переменные shell {: #shell-variables }
`-o=shell` превращает пути в имена переменных. Индексы массивов становятся компонентами пути. У пустых коллекций нет конечных значений для вывода; конечное значение null даёт пустое присваивание. Ключи нормализуются в идентификаторы shell, поэтому разные ключи могут получить одинаковое имя. Подберите разделитель, подходящий для используемых ключей.
Значения, требующие кавычек, экранируются даже при `-r`. Избегайте передачи сгенерированных присваиваний в `eval`. Для одного аргумента в собственной строке см. `@sh` в разделе [кодирование и декодирование](operators-string.md#encode-and-decode).

**Преобразование путей в имена переменных**
```bash
mihomo yq -o=shell - <<'YAML'
# comment
name: Mike Wazowski
eyes:
  color: turquoise
  number: 1
friends:
  - James P. Sullivan
  - Celia Mae
YAML
```
```text
name='Mike Wazowski'
eyes_color=turquoise
eyes_number=1
friends_0='James P. Sullivan'
friends_1='Celia Mae'
```
**Нормализация необычных символов ключей**
```bash
mihomo yq -o=shell - <<'YAML'
ascii_=_symbols: replaced with _
"ascii_	_controls": dropped (this example uses \t)
nonascii_א_characters: dropped
effort_expeñded_tò_preserve_accented_latin_letters: moderate (via unicode NFKD)

YAML
```
```text
ascii___symbols='replaced with _'
ascii__controls='dropped (this example uses \t)'
nonascii__characters=dropped
effort_expended_to_preserve_accented_latin_letters='moderate (via unicode NFKD)'
```
**Обработка пустых значений и коллекций**
```bash
mihomo yq -o=shell - <<'YAML'
empty:
  value:
  array: []
  map:   {}
YAML
```
```text
empty_value=
```
**Экранирование апострофов**
```bash
mihomo yq -o=shell - <<'YAML'
name: Miles O'Brien
YAML
```
```text
name='Miles O'"'"'Brien'
```
**Сохранение метасимволов shell в кавычках при `-r`**
```bash
mihomo yq -o=shell -r - <<'YAML'
app: myservice
cmd: "one; two"
sub: "$(date)"
YAML
```
```text
app=myservice
cmd='one; two'
sub='$(date)'
```
**Выбор разделителя путей**
```bash
mihomo yq -o=shell --shell-key-separator="__" - <<'YAML'
my_app:
  db_config:
    host: localhost
    port: 5432
YAML
```
```text
my_app__db_config__host=localhost
my_app__db_config__port=5432
```