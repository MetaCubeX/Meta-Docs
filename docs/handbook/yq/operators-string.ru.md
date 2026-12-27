# Строки и кодирование

### Даты и время {: #dates-and-times }
Используйте `now` для текущего времени, `from_unix` и `to_unix` для секунд с эпохи Unix и `tz("UTC")` для определённого часового пояса. Результаты с `now` зависят от системных часов. Для именованных зон нужны данные часовых поясов на хосте.
Форматы времени используют [эталонное время](https://pkg.go.dev/time#Layout) Go. Например, `2006-01-02` означает год, месяц и день. Формат метки времени по умолчанию — RFC 3339: `2006-01-02T15:04:05Z07:00`. Чтобы разобрать другой формат, используйте `with_dtf(inputLayout; expression)`. Чтобы изменить вид вывода, используйте `format_datetime(outputLayout)`. Длительности используют единицы `h`, `m` и `s`. Длительность 24 часа записывается как `"24h"`.

**Переформатирование метки времени RFC 3339**
```bash
printf '%s\n' 'a: 2001-12-15T02:59:43.1Z' | mihomo yq '.a |= format_datetime("Monday, 02-Jan-06 at 3:04PM")' -
```
```yaml
a: Saturday, 15-Dec-01 at 2:59AM
```
**Разбор собственного формата**
```bash
mihomo yq '.a |= with_dtf("Monday, 02-Jan-06 at 3:04PM"; format_datetime("2006-01-02"))' - <<'YAML'
a: Saturday, 15-Dec-01 at 2:59AM
YAML
```
```yaml
a: 2001-12-15
```
**Определение дня недели**
```bash
printf '%s\n' 'a: 2001-12-15' | mihomo yq '.a | format_datetime("Monday")' -
```
```yaml
Saturday
```
**Запись текущего времени**
```bash
printf '%s\n' 'a: cool' | mihomo yq '.updated = now' -
```
Один возможный результат
```yaml
a: cool
updated: 2021-05-19T01:02:03Z
```
**Преобразование секунд Unix в UTC**
```bash
mihomo yq --null-input '1675301929 | from_unix | tz("UTC")'
```
```yaml
2023-02-02T01:38:49Z
```
**Преобразование текущего времени в секунды Unix**
```bash
mihomo yq --null-input 'now | to_unix'
```
Один возможный результат
```yaml
1621386123
```
**Отображение текущего времени в другой зоне**
```bash
printf '%s\n' 'a: cool' | mihomo yq '.updated = (now | tz("Australia/Sydney"))' -
```
Один возможный результат
```yaml
a: cool
updated: 2021-05-19T11:02:03+10:00
```
**Смена зоны с собственным форматом**
```bash
mihomo yq '.a |= with_dtf("Monday, 02-Jan-06 at 3:04PM MST"; tz("Australia/Sydney"))' - <<'YAML'
a: Saturday, 15-Dec-01 at 2:59AM GMT
YAML
```
```yaml
a: Saturday, 15-Dec-01 at 1:59PM AEDT
```
**Прибавление двух часов и смена зоны**
```bash
mihomo yq '.a |= with_dtf("Monday, 02-Jan-06 at 3:04PM MST"; . + "2h" | tz("Australia/Sydney"))' - <<'YAML'
a: Saturday, 15-Dec-01 at 2:59AM GMT
YAML
```
```yaml
a: Saturday, 15-Dec-01 at 3:59PM AEDT
```
**Прибавление длительности**
```bash
printf '%s\n' 'a: 2021-01-01T00:00:00Z' | mihomo yq '.a += "3h10m"' -
```
```yaml
a: 2021-01-01T03:10:00Z
```
**Вычитание длительности**
```bash
printf '%s\n' 'a: 2021-01-01T03:10:00Z' | mihomo yq '.a -= "3h10m"' -
```
```yaml
a: 2021-01-01T00:00:00Z
```
**Прибавление длительности с собственным форматом**
```bash
mihomo yq 'with_dtf("Monday, 02-Jan-06 at 3:04PM MST"; .a += "3h1m")' - <<'YAML'
a: Saturday, 15-Dec-01 at 2:59AM GMT
YAML
```
```yaml
a: Saturday, 15-Dec-01 at 6:00AM GMT
```
**Сочетание арифметики и преобразования часового пояса**
```bash
mihomo yq 'with_dtf("Monday, 02-Jan-06 at 3:04PM MST"; .a = (.a + "3h1m" | tz("Australia/Perth")))' - <<'YAML'
a: Saturday, 15-Dec-01 at 2:59AM GMT
YAML
```
```yaml
a: Saturday, 15-Dec-01 at 2:00PM AWST
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Строки {: #strings }
В выражении в двойных кавычках `\(expression)` вставляет значение выражения. Используйте `--string-interpolation=false`, чтобы отключить это. `upcase` и `downcase` меняют регистр, `trim` удаляет окружающие пробелы, а `startswith` и `endswith` проверяют литеральный текст.
Используйте `split(separator)` и `join(separator)` для перехода между строками и массивами. При сопоставлении и замене шаблоны используют [регулярные выражения Go](https://pkg.go.dev/regexp/syntax). Добавьте `(?i)` в начало шаблона для поиска без учёта регистра.

| Выражение | Результат |
| --- | --- |
| `test("cat")` | Логическое значение, указывающее на наличие совпадения. |
| `match("cat")` | Сведения о первом совпадении, включая смещения и группы захвата. |
| `match("cat"; "g")` | Сведения о каждом совпадении. При необходимости соберите в квадратные скобки. |
| `capture("(?P<name>[a-z]+)")` | Отображение именованных захватов. |
| `sub("(cat)"; "${1}s")` | Текст с заменой совпавших подстрок на группу захвата 1. |

О многострочных строках shell см. [сохранение кавычек и переводов строк в конце](tips.md#preserve-quotes-and-trailing-newlines).

**Интерполяция значений в текст**
```bash
mihomo yq '.message = "I like \(.value) and \(.another)"' - <<'YAML'
value: things
another: stuff
YAML
```
```yaml
value: things
another: stuff
message: I like things and stuff
```
**Интерполяция отображения**
```bash
mihomo yq '.message = "I like \(.value)"' - <<'YAML'
value:
  an: apple
YAML
```
```yaml
value:
  an: apple
message: 'I like an: apple'
```
**Преобразование в верхний регистр**
```bash
printf '%s\n' 'água' | mihomo yq 'upcase' -
```
```yaml
ÁGUA
```
**Преобразование в нижний регистр**
```bash
printf '%s\n' 'ÁgUA' | mihomo yq 'downcase' -
```
```yaml
água
```
**Объединение строк**
```bash
mihomo yq 'join("; ")' - <<'YAML'
- cat
- meow
- 1
- null
- true
YAML
```
```yaml
cat; meow; 1; ; true
```
**Удаление пробелов**
```bash
mihomo yq '.[] | trim' - <<'YAML'
- ' cat'
- 'dog '
- ' cow cow '
- horse
YAML
```
```yaml
cat
dog
cow cow
horse
```
**Проверка первого совпадения**
```bash
printf '%s\n' 'foo bar foo' | mihomo yq 'match("foo")' -
```
```yaml
string: foo
offset: 0
length: 3
captures: []
```
**Игнорирование регистра**
```bash
printf '%s\n' 'foo bar FOO' | mihomo yq '[match("(?i)foo"; "g")]' -
```
```yaml
- string: foo
  offset: 0
  length: 3
  captures: []
- string: FOO
  offset: 8
  length: 3
  captures: []
```
**Сбор групп захвата**
```bash
printf '%s\n' 'abc abc' | mihomo yq '[match("(ab)(c)"; "g")]' -
```
```yaml
- string: abc
  offset: 0
  length: 3
  captures:
    - string: ab
      offset: 0
      length: 2
    - string: c
      offset: 2
      length: 1
- string: abc
  offset: 4
  length: 3
  captures:
    - string: ab
      offset: 4
      length: 2
    - string: c
      offset: 6
      length: 1
```
**Сопоставление именованных групп**
```bash
printf '%s\n' 'foo bar foo foo  foo' | mihomo yq '[match("foo (?P<bar123>bar)? foo"; "g")]' -
```
```yaml
- string: foo bar foo
  offset: 0
  length: 11
  captures:
    - string: bar
      offset: 4
      length: 3
      name: bar123
- string: foo  foo
  offset: 12
  length: 8
  captures:
    - string: null
      offset: -1
      length: 0
      name: bar123
```
**Сбор именованных захватов в отображение**
```bash
printf '%s\n' 'xyzzy-14' | mihomo yq 'capture("(?P<a>[a-z]+)-(?P<n>[0-9]+)")' -
```
```yaml
a: xyzzy
n: "14"
```
**Сопоставление один раз**
```bash
printf '%s\n' 'cat cat' | mihomo yq 'match("cat")' -
```
```yaml
string: cat
offset: 0
length: 3
captures: []
```
**Сопоставление всех вхождений**
```bash
printf '%s\n' 'cat cat' | mihomo yq '[match("cat"; "g")]' -
```
```yaml
- string: cat
  offset: 0
  length: 3
  captures: []
- string: cat
  offset: 4
  length: 3
  captures: []
```
**Проверка префикса**
```bash
mihomo yq '.[] | startswith("cat")' - <<'YAML'
- cat
- dog
- caterpillar
YAML
```
```yaml
true
false
true
```
**Проверка суффикса**
```bash
mihomo yq '.[] | select(.name | endswith("b"))' - <<'YAML'
- name: bob
- name: deb
- name: alice
YAML
```
```yaml
name: bob
name: deb
```
**Проверка регулярного выражения**
```bash
mihomo yq '.[] | test("at")' - <<'YAML'
- cat
- dog
YAML
```
```yaml
true
false
```
**Замена текста**
```bash
printf '%s\n' 'a: dogs are great' | mihomo yq '.a |= sub("dogs", "cats")' -
```
```yaml
a: cats are great
```
**Замена группой захвата**
```bash
mihomo yq '.[] |= sub("(a)", "${1}r")' - <<'YAML'
a: cat
b: heat
YAML
```
```yaml
a: cart
b: heart
```
**Преобразование строк с тегами**
```bash
mihomo yq '.[] |= sub("(a)", "${1}r")' - <<'YAML'
a: !horse cat
b: !goat heat
YAML
```
```yaml
a: !horse cart
b: !goat heart
```
**Разбиение строки**
```bash
printf '%s\n' 'cat; meow; 1; ; true' | mihomo yq 'split("; ")' -
```
```yaml
- cat
- meow
- "1"
- ""
- "true"
```
**Разбиение без подходящего разделителя**
```bash
printf '%s\n' 'word' | mihomo yq 'split("; ")' -
```
```yaml
- word
```
**Преобразование значений в строки**
```bash
mihomo yq '.[] |= to_string' - <<'YAML'
- 1
- true
- null
- ~
- cat
- an: object
- - array
  - 2
YAML
```
```yaml
- "1"
- "true"
- "null"
- "~"
- cat
- "an: object"
- "- array\n- 2"
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Кодирование и декодирование {: #encode-and-decode }
Преобразуйте узел в строку или разберите строку в узел внутри выражения. Это позволяет редактировать документ, встроенный в скаляр. Для целых файлов используйте [параметры формата](formats.md#formats).

| Format | Decode a string | Encode a value |
| --- | --- | --- |
| YAML | `from_yaml`, `@yamld` | `to_yaml`, `to_yaml(4)`, `@yaml` |
| JSON | `from_json`, `@jsond` | `to_json`, `to_json(0)`, `@json` |
| Base64 | `@base64d` | `@base64` |
| Base64url | `@base64urld` | `@base64url` |
| Компонент запроса URI | `@urid` | `@uri` |
| Строка shell | — | `@sh` |

`to_yaml` и `to_json` по умолчанию используют отступ 2; `@json` использует 0. Декодеры внутри выражения `from_json` и `from_yaml` используют общий парсер YAML. Используйте `-p=json`, чтобы разбирать поток JSON с помощью декодера JSON. Считайте операторы Base64 преобразованием текста UTF-8. Оператор строк shell экранирует текст для слова shell. О полном документе присваиваний см. [переменные shell](formats.md#shell-variables).

**Кодирование значения как строки JSON**
```bash
mihomo yq '.b = (.a | to_json)' - <<'YAML'
a:
  cool: thing
YAML
```
```yaml
a:
  cool: thing
b: |
  {
    "cool": "thing"
  }
```
**Кодирование компактного JSON**
```bash
mihomo yq '.b = (.a | to_json(0))' - <<'YAML'
a:
  cool: thing
YAML
```
```yaml
a:
  cool: thing
b: '{"cool":"thing"}'
```
**Использование сокращённой записи компактного JSON**
```bash
mihomo yq '.b = (.a | @json)' - <<'YAML'
a:
  cool: thing
YAML
```
```yaml
a:
  cool: thing
b: '{"cool":"thing"}'
```
**Декодирование строки JSON**
```bash
mihomo yq '.a | from_json | ... style=""' - <<'YAML'
a: '{"cool":"thing"}'
YAML
```
```yaml
cool: thing
```
**Кодирование значения как строки YAML**
```bash
mihomo yq '.b = (.a | to_yaml)' - <<'YAML'
a:
  cool:
    bob: dylan
YAML
```
```yaml
a:
  cool:
    bob: dylan
b: |
  cool:
    bob: dylan
```
**Выбор отступа YAML**
```bash
mihomo yq '.b = (.a | to_yaml(8))' - <<'YAML'
a:
  cool:
    bob: dylan
YAML
```
```yaml
a:
  cool:
    bob: dylan
b: |
  cool:
          bob: dylan
```
**Декодирование строки YAML**
```bash
mihomo yq '.b = (.a | from_yaml)' - <<'YAML'
a: 'foo: bar'
YAML
```
```yaml
a: 'foo: bar'
b:
  foo: bar
```
**Изменение многострочной строки YAML**
```bash
mihomo yq '.a |= (from_yaml | .foo = "cat" | to_yaml)' - <<'YAML'
a: |
  foo: bar
  baz: dog

YAML
```
```yaml
a: |
  foo: cat
  baz: dog
```
**Изменение однострочной строки YAML**
```bash
mihomo yq '.a |= (from_yaml | .foo = "cat" | to_yaml)' - <<'YAML'
a: 'foo: bar'
YAML
```
```yaml
a: 'foo: cat'
```
**Кодирование текста в Base64**
```bash
printf '%s\n' 'coolData: a special string' | mihomo yq '.coolData | @base64' -
```
```yaml
YSBzcGVjaWFsIHN0cmluZw==
```
**Кодирование документа в Base64**
```bash
printf '%s\n' 'a: apple' | mihomo yq '@yaml | @base64' -
```
```yaml
YTogYXBwbGUK
```
**Экранирование компонента URI**
```bash
printf '%s\n' 'coolData: this has & special () characters *' | mihomo yq '.coolData | @uri' -
```
```yaml
this+has+%26+special+%28%29+characters+%2A
```
**Декодирование компонента URI**
```bash
printf '%s\n' 'this+has+%26+special+%28%29+characters+%2A' | mihomo yq '@urid' -
```
```yaml
this has & special () characters *
```
**Экранирование строки shell**
```bash
mihomo yq '.coolData | @sh' - <<'YAML'
coolData: strings with spaces and a 'quote'
YAML
```
```yaml
strings' with spaces and a '\'quote\'
```
**Декодирование текста Base64**
```bash
printf '%s\n' 'coolData: V29ya3Mgd2l0aCBVVEYtMTYg8J+Yig==' | mihomo yq '.coolData | @base64d' -
```
```yaml
Works with UTF-16 😊
```
**Декодирование документа YAML в кодировке Base64**
```bash
printf '%s\n' 'coolData: YTogYXBwbGUK' | mihomo yq '.coolData |= (@base64d | from_yaml)' -
```
```yaml
coolData:
  a: apple
```
**Кодирование строки в Base64url**
```bash
printf '%s\n' 'coolData: "Works with UTF-16 \U0001F60A"' | mihomo yq '.coolData | @base64url' -
```
```yaml
V29ya3Mgd2l0aCBVVEYtMTYg8J-Yig==
```
**Декодирование строки Base64url**
```bash
printf '%s\n' 'coolData: V29ya3Mgd2l0aCBVVEYtMTYg8J-Yig==' | mihomo yq '.coolData | @base64urld' -
```
```yaml
Works with UTF-16 😊
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)