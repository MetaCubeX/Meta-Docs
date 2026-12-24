# Документы и метаданные

### Разбиение на документы {: #split-into-documents }
Каждому результату назначьте собственную границу документа в потоке вывода. Чтобы вывести по одному документу YAML на каждый элемент массива, сначала выполните итерацию с `.[]`. О управлении разделителями см. [форматирование вывода](formats.md#output-formatting).

**Разбиение пустого входа**
```bash
mihomo yq --null-input 'split_doc'
```
Нет вывода.

**Вывод одного документа на элемент массива**
```bash
mihomo yq '.[] | split_doc' - <<'YAML'
- a: cat
- b: dog
YAML
```
```yaml
a: cat
---
b: dog
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Якоря и псевдонимы {: #anchors-and-aliases }
Читайте или устанавливайте имя якоря YAML или псевдонима без ведущих `&` или `*`. `explode(path)` заменяет псевдонимы их значениями и удаляет якоря под выбранным путём. Перед извлечением фрагмента используйте `explode(.)`, иначе фрагмент будет ссылаться на якоря вне его.
Ключ слияния `<<` из YAML 1.1 по-прежнему широко используется. mihomo yq, интегрированный в mihomo, сохраняет обычный `<<:` и явно заданный тег `!!merge`. Два режима влияют как на обход, так и на раскрытие.
- `--yaml-fix-merge-anchor-to-spec=false` выбирает поведение по умолчанию (устаревшее). Более поздний ключ слияния может переопределить локальное поле.
- `--yaml-fix-merge-anchor-to-spec=true` отдаёт приоритет локальным полям. Для списка объединяемых отображений более ранние отображения имеют приоритет над более поздними. Этот режим также обрабатывает встроенные отображения слияния.
Сравните одинаковые входы при обоих режимах в разделе [обход и чтение](operators-traverse.md#traverse-and-read).

**Объединение одного отображения**
```bash
mihomo yq '.[4] | explode(.)' - <<'YAML'
- &CENTRE
  x: 1
  y: 2
- &LEFT
  x: 0
  y: 2
- &BIG
  r: 10
- &SMALL
  r: 1
- <<: *CENTRE
  r: 10
YAML
```
```yaml
x: 1
y: 2
r: 10
```
**Чтение имени якоря**
```bash
printf '%s\n' 'a: &billyBob cat' | mihomo yq '.a | anchor' -
```
```yaml
billyBob
```
**Установка имени якоря**
```bash
printf '%s\n' 'a: cat' | mihomo yq '.a anchor = "foobar"' -
```
```yaml
a: &foobar cat
```
**Вычисление имени якоря по цели**
```bash
mihomo yq '.a anchor |= .b' - <<'YAML'
a:
  b: cat
YAML
```
```yaml
a: &cat
  b: cat
```
**Чтение имени псевдонима**
```bash
mihomo yq '.a | alias' - <<'YAML'
b: &billyBob meow
a: *billyBob
YAML
```
```yaml
billyBob
```
**Установка псевдонима**
```bash
mihomo yq '.a alias = "meow"' - <<'YAML'
b: &meow purr
a: cat
YAML
```
```yaml
b: &meow purr
a: *meow
```
**Попытка использовать пустое имя псевдонима**
```bash
mihomo yq '.a alias = ""' - <<'YAML'
b: &meow purr
a: cat
YAML
```
```yaml
b: &meow purr
a: cat
```
**Вычисление псевдонима по цели**
```bash
mihomo yq '.a alias |= .f' - <<'YAML'
b: &meow purr
a:
  f: meow
YAML
```
```yaml
b: &meow purr
a: *meow
```
**Раскрытие псевдонимов и удаление якорей**
```bash
mihomo yq 'explode(.f)' - <<'YAML'
f:
  a: &a cat
  b: *a
YAML
```
```yaml
f:
  a: cat
  b: cat
```
**Раскрытие документа без якорей**
```bash
printf '%s\n' 'a: mike' | mihomo yq 'explode(.a)' -
```
```yaml
a: mike
```
**Раскрытие псевдонимов, используемых как ключи**
```bash
mihomo yq 'explode(.f)' - <<'YAML'
f:
  a: &a cat
  *a: b
YAML
```
```yaml
f:
  a: cat
  cat: b
```
**Раскрытие и обновление одного поля**
```bash
mihomo yq '.thingOne |= (explode(.) | sort_keys(.)) * {"value": false}' - <<'YAML'
item_value: &item_value
  value: true
thingOne:
  name: item_1
  <<: *item_value
thingTwo:
  name: item_2
  <<: *item_value
YAML
```
```yaml
item_value: &item_value
  value: true
thingOne:
  name: item_1
  value: false
thingTwo:
  name: item_2
  <<: *item_value
```
**Раскрытие ключей слияния в устаревшем режиме**
```bash
mihomo yq --yaml-fix-merge-anchor-to-spec=false 'explode(.)' - <<'YAML'
foo: &foo
  a: foo_a
  thing: foo_thing
  c: foo_c
bar: &bar
  b: bar_b
  thing: bar_thing
  c: bar_c
foobarList:
  b: foobarList_b
  <<:
    - *foo
    - *bar
  c: foobarList_c
foobar:
  c: foobar_c
  <<: *foo
  thing: foobar_thing
YAML
```
```yaml
foo:
  a: foo_a
  thing: foo_thing
  c: foo_c
bar:
  b: bar_b
  thing: bar_thing
  c: bar_c
foobarList:
  b: bar_b
  thing: foo_thing
  c: foobarList_c
  a: foo_a
foobar:
  c: foo_c
  a: foo_a
  thing: foobar_thing
```
**Объединение нескольких отображений в устаревшем режиме**
```bash
mihomo yq --yaml-fix-merge-anchor-to-spec=false '.[4] | explode(.)' - <<'YAML'
- &CENTRE
  x: 1
  y: 2
- &LEFT
  x: 0
  y: 2
- &BIG
  r: 10
- &SMALL
  r: 1
- <<:
    - *CENTRE
    - *BIG
YAML
```
```yaml
r: 10
x: 1
y: 2
```
**Переопределение унаследованного поля в устаревшем режиме**
```bash
mihomo yq --yaml-fix-merge-anchor-to-spec=false '.[4] | explode(.)' - <<'YAML'
- &CENTRE
  x: 1
  y: 2
- &LEFT
  x: 0
  y: 2
- &BIG
  r: 10
- &SMALL
  r: 1
- <<:
    - *BIG
    - *LEFT
    - *SMALL
  x: 1
YAML
```
```yaml
r: 10
x: 1
y: 2
```
**Раскрытие ключей слияния с исправленным приоритетом**
```bash
mihomo yq --yaml-fix-merge-anchor-to-spec=true 'explode(.)' - <<'YAML'
foo: &foo
  a: foo_a
  thing: foo_thing
  c: foo_c
bar: &bar
  b: bar_b
  thing: bar_thing
  c: bar_c
foobarList:
  b: foobarList_b
  <<:
    - *foo
    - *bar
  c: foobarList_c
foobar:
  c: foobar_c
  <<: *foo
  thing: foobar_thing
YAML
```
```yaml
foo:
  a: foo_a
  thing: foo_thing
  c: foo_c
bar:
  b: bar_b
  thing: bar_thing
  c: bar_c
foobarList:
  b: foobarList_b
  a: foo_a
  thing: foo_thing
  c: foobarList_c
foobar:
  c: foobar_c
  a: foo_a
  thing: foobar_thing
```
**Объединение нескольких отображений с исправленным приоритетом**
```bash
mihomo yq --yaml-fix-merge-anchor-to-spec=true '.[4] | explode(.)' - <<'YAML'
- &CENTRE
  x: 1
  y: 2
- &LEFT
  x: 0
  y: 2
- &BIG
  r: 10
- &SMALL
  r: 1
- <<:
    - *CENTRE
    - *BIG
YAML
```
```yaml
x: 1
y: 2
r: 10
```
**Переопределение унаследованного поля с исправленным приоритетом**
```bash
mihomo yq --yaml-fix-merge-anchor-to-spec=true '.[4] | explode(.)' - <<'YAML'
- &CENTRE
  x: 1
  y: 2
- &LEFT
  x: 0
  y: 2
- &BIG
  r: 10
- &SMALL
  r: 1
- <<:
    - *BIG
    - *LEFT
    - *SMALL
  x: 1
YAML
```
```yaml
r: 10
y: 2
x: 1
```
**Раскрытие встроенного отображения слияния**
```bash
mihomo yq --yaml-fix-merge-anchor-to-spec=true 'explode(.) | sort_keys(.)' - <<'YAML'
a:
  b: &b 42
<<:
  c: *b
YAML
```
```yaml
a:
  b: 42
c: 42
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Комментарии {: #comments }
Читайте или устанавливайте комментарии до, рядом или после узла. Парсер может привязать комментарий к ключу отображения или первому элементу массива. Используйте `...` и `is_key`, чтобы найти его. Установка `... comments = ""` очищает все три вида комментариев на ключах и значениях.

**Установка строчного комментария**
```bash
printf '%s\n' 'a: cat' | mihomo yq '.a line_comment="single"' -
```
```yaml
a: cat # single
```
**Комментирование записи отображения или массива**
```bash
mihomo yq '(.a | key) line_comment="single"' - <<'YAML'
a:
  b: things
YAML
```
```yaml
a: # single
  b: things
```
**Вычисление комментария по каждой цели**
```bash
mihomo yq '.. line_comment |= .' - <<'YAML'
a: cat
b: dog
YAML
```
```yaml
a: cat # cat
b: dog # dog
```
**Поиск комментария на ключе отображения**
Сам по себе путь не различает ключ и значение. Проверяйте `isKey` вместе с тремя полями комментариев.
```bash
mihomo yq '[... | {"p": path | join("."), "isKey": is_key, "hc": headComment, "lc": lineComment, "fc": footComment}]' - <<'YAML'
hello: # hello-world-comment
  message: world
YAML
```
```yaml
- p: ""
  isKey: false
  hc: ""
  lc: ""
  fc: ""
- p: hello
  isKey: true
  hc: ""
  lc: hello-world-comment
  fc: ""
- p: hello
  isKey: false
  hc: ""
  lc: ""
  fc: ""
- p: hello.message
  isKey: true
  hc: ""
  lc: ""
  fc: ""
- p: hello.message
  isKey: false
  hc: ""
  lc: ""
  fc: ""
```
**Чтение комментария ключа отображения**
```bash
mihomo yq '.hello | key | line_comment' - <<'YAML'
hello: # hello-world-comment
  message: world
YAML
```
```yaml
hello-world-comment
```
**Поиск комментария на элементе массива**
Здесь головной комментарий принадлежит первому элементу последовательности.
```bash
mihomo yq '[... | {"p": path | join("."), "isKey": is_key, "hc": headComment, "lc": lineComment, "fc": footComment}]' - <<'YAML'
name:
  # under-name-comment
  - first-array-child
YAML
```
```yaml
- p: ""
  isKey: false
  hc: ""
  lc: ""
  fc: ""
- p: name
  isKey: true
  hc: ""
  lc: ""
  fc: ""
- p: name
  isKey: false
  hc: ""
  lc: ""
  fc: ""
- p: name.0
  isKey: false
  hc: under-name-comment
  lc: ""
  fc: ""
```
**Чтение комментария элемента массива**
```bash
mihomo yq '.name[0] | headComment' - <<'YAML'
name:
  # under-name-comment
  - first-array-child
YAML
```
```yaml
under-name-comment
```
**Установка головного комментария**
```bash
printf '%s\n' 'a: cat' | mihomo yq '. head_comment="single"' -
```
```yaml
# single
a: cat
```
**Комментарий над записью отображения**
```bash
mihomo yq '(.a | key) head_comment="single"' - <<'YAML'
f: foo
a:
  b: cat
YAML
```
```yaml
f: foo
# single
a:
  b: cat
```
**Вычисление конечного комментария**
```bash
printf '%s\n' 'a: cat' | mihomo yq '. foot_comment=.a' -
```
```yaml
a: cat
# cat
```
**Удаление одного комментария**
```bash
mihomo yq '.a line_comment=""' - <<'YAML'
a: cat # comment
b: dog # leave this
YAML
```
```yaml
a: cat
b: dog # leave this
```
**Удаление всех комментариев**
```bash
mihomo yq '... comments=""' - <<'YAML'
# hi

a: cat # comment
# great
b: # key comment
YAML
```
```yaml
a: cat
b:
```
**Чтение строчного комментария**
```bash
mihomo yq '.a | line_comment' - <<'YAML'
# welcome!

a: cat # meow
# have a great day
YAML
```
```yaml
meow
```
**Чтение головного комментария**
```bash
mihomo yq '. | head_comment' - <<'YAML'
# welcome!

a: cat # meow

# have a great day
YAML
```
```yaml
welcome!
```
**Чтение головного комментария у границы документа**
```bash
mihomo yq 'head_comment' - <<'YAML'
# welcome!
---
# bob
a: cat # meow

# have a great day
YAML
```
```yaml
welcome!
bob
```
**Чтение конечного комментария**
```bash
mihomo yq '. | foot_comment' - <<'YAML'
# welcome!

a: cat # meow

# have a great day
# no really
YAML
```
```yaml
have a great day
no really
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Стиль {: #style }
Читайте или устанавливайте представление YAML. Стили строк включают `double`, `single`, `literal` и `folded`. Используйте `flow` для компактных коллекций и `tagged` для явных тегов. Пустой стиль восстанавливает автоматическое форматирование. Используйте `...`, чтобы включить ключи отображений.

**Установка значения и его стиля**
```bash
mihomo yq '.a.b = "new" | .a.b style="double"' - <<'YAML'
a:
  b: thing
  c: something
YAML
```
```yaml
a:
  b: "new"
  c: something
```
**Использование `with` для обновления значения и стиля**
```bash
mihomo yq 'with(.a.b ; . = "new" | . style="double")' - <<'YAML'
a:
  b: thing
  c: something
YAML
```
```yaml
a:
  b: "new"
  c: something
```
**Показ явных тегов**
```bash
mihomo yq '.. style="tagged"' - <<'YAML'
a: cat
b: 5
c: 3.2
e: true
f:
  - 1
  - 2
  - 3
g:
  something: cool
YAML
```
```yaml
!!map
a: !!str cat
b: !!int 5
c: !!float 3.2
e: !!bool true
f: !!seq
  - !!int 1
  - !!int 2
  - !!int 3
g: !!map
  something: !!str cool
```
**Заключение значений в двойные кавычки**
```bash
mihomo yq '.. style="double"' - <<'YAML'
a: cat
b: 5
c: 3.2
e: true
f:
  - 1
  - 2
  - 3
g:
  something: cool
YAML
```
```yaml
a: "cat"
b: "5"
c: "3.2"
e: "true"
f:
  - "1"
  - "2"
  - "3"
g:
  something: "cool"
```
**Заключение ключей и значений в двойные кавычки**
```bash
mihomo yq '... style="double"' - <<'YAML'
a: cat
b: 5
c: 3.2
e: true
f:
  - 1
  - 2
  - 3
g:
  something: cool
YAML
```
```yaml
"a": "cat"
"b": "5"
"c": "3.2"
"e": "true"
"f":
  - "1"
  - "2"
  - "3"
"g":
  "something": "cool"
```
**Заключение значений в одинарные кавычки**
```bash
mihomo yq '.. style="single"' - <<'YAML'
a: cat
b: 5
c: 3.2
e: true
f:
  - 1
  - 2
  - 3
g:
  something: cool
YAML
```
```yaml
a: 'cat'
b: '5'
c: '3.2'
e: 'true'
f:
  - '1'
  - '2'
  - '3'
g:
  something: 'cool'
```
**Использование литеральных блоков**
```bash
mihomo yq '.. style="literal"' - <<'YAML'
a: cat
b: 5
c: 3.2
e: true
f:
  - 1
  - 2
  - 3
g:
  something: cool
YAML
```
```yaml
a: |-
  cat
b: |-
  5
c: |-
  3.2
e: |-
  true
f:
  - |-
    1
  - |-
    2
  - |-
    3
g:
  something: |-
    cool
```
**Использование свёрнутых блоков**
```bash
mihomo yq '.. style="folded"' - <<'YAML'
a: cat
b: 5
c: 3.2
e: true
f:
  - 1
  - 2
  - 3
g:
  something: cool
YAML
```
```yaml
a: >-
  cat
b: >-
  5
c: >-
  3.2
e: >-
  true
f:
  - >-
    1
  - >-
    2
  - >-
    3
g:
  something: >-
    cool
```
**Использование потоковых коллекций**
```bash
mihomo yq '.. style="flow"' - <<'YAML'
a: cat
b: 5
c: 3.2
e: true
f:
  - 1
  - 2
  - 3
g:
  something: cool
YAML
```
```yaml
{a: cat, b: 5, c: 3.2, e: true, f: [1, 2, 3], g: {something: cool}}
```
**Сброс стилей**
```bash
mihomo yq '... style=""' - <<'YAML'
{a: cat, "b": 5, 'c': 3.2, "e": true,  f: [1,2,3], "g": { something: "cool"} }
YAML
```
```yaml
a: cat
b: 5
c: 3.2
e: true
f:
  - 1
  - 2
  - 3
g:
  something: cool
```
**Вычисление стилей по целевым значениям**
```bash
mihomo yq '.[] style |= .' - <<'YAML'
a: single
b: double
YAML
```
```yaml
a: 'single'
b: "double"
```
**Чтение стилей**
```bash
mihomo yq '.. | style' - <<'YAML'
{a: "cat", b: 'thing'}
YAML
```
```yaml
flow
double
single
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Тег {: #tag }
Читайте или устанавливайте теги YAML, такие как `!!str`, `!!int` и `!!bool`. `type` — псевдоним `tag`. Используйте [kind](operators-traverse.md#kind), чтобы запросить базовую структуру независимо от пользовательских тегов.

**Чтение тегов**
```bash
mihomo yq '.. | tag' - <<'YAML'
a: cat
b: 5
c: 3.2
e: true
f: []
YAML
```
```yaml
!!map
!!str
!!int
!!float
!!bool
!!seq
```
**Использование псевдонима `type`**
```bash
mihomo yq '.. | type' - <<'YAML'
a: cat
b: 5
c: 3.2
e: true
f: []
YAML
```
```yaml
!!map
!!str
!!int
!!float
!!bool
!!seq
```
**Установка пользовательского тега**
```bash
printf '%s\n' 'a: str' | mihomo yq '.a tag = "!!mikefarah"' -
```
```yaml
a: !!mikefarah str
```
**Перемаркировка чисел как строк**
```bash
mihomo yq '(.. | select(tag == "!!int")) tag= "!!str"' - <<'YAML'
a: cat
b: 5
c: 3.2
e: true
YAML
```
```yaml
a: cat
b: "5"
c: 3.2
e: true
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)