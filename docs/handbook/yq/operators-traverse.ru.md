# Справочник операторов {: #operator-reference }
### Обход и чтение {: #traverse-and-read }
Перемещайтесь по пути с помощью точек и индексов с нуля. Отрицательные индексы отсчитываются с конца. Для специальных символов, числовых ключей или вычисляемых имён используйте квадратные скобки. `.[]` выводит каждого потомка массива или отображения. Необязательные формы `.[]?` и `.key?` подавляют ошибки при несовместимых значениях. Чтение несуществующего поля обычно даёт null. Шаблон ключа в кавычках может содержать `*`. О приоритете ключа слияния см. [якоря и псевдонимы](operators-advanced.md#anchors-and-aliases).

**Чтение вложенного отображения**
```bash
mihomo yq '.a' - <<'YAML'
a:
  b: apple
YAML
```
```yaml
b: apple
```
**Перебор дочерних элементов**
```bash
mihomo yq '.[]' - <<'YAML'
- b: apple
- c: banana
YAML
```
```yaml
b: apple
c: banana
```
**Использование необязательной итерации**
```bash
printf '%s\n' 'cat' | mihomo yq '.[]?' -
```
Нет вывода.

**Чтение ключа с пунктуацией**
```bash
printf '%s\n' '"{}": frog' | mihomo yq '.["{}"]' -
```
```yaml
frog
```
**Чтение вложенных ключей с пунктуацией**
```bash
mihomo yq '.a["key.withdots"]["another.key"]' - <<'YAML'
a:
  "key.withdots":
    "another.key": apple
YAML
```
```yaml
apple
```
**Чтение ключа с пробелами**
```bash
printf '%s\n' '"red rabbit": frog' | mihomo yq '.["red rabbit"]' -
```
```yaml
frog
```
**Вычисление ключа**
```bash
mihomo yq '.[.b]' - <<'YAML'
b: apple
apple: crispy yum
banana: soft yum
YAML
```
```yaml
crispy yum
```
**Чтение несуществующего пути**
```bash
printf '%s\n' 'c: banana' | mihomo yq '.a.b' -
```
```yaml
null
```
**Использование необязательного идентификатора**
```bash
mihomo yq '.a?' - <<'YAML'
- 1
- 2
- 3
YAML
```
Нет вывода.

**Сопоставление ключей с подстановочными знаками**
```bash
mihomo yq '.a."*a*"' - <<'YAML'
a:
  cat: apple
  mad: things
YAML
```
```yaml
apple
things
```
**Чтение самого псевдонима**
```bash
mihomo yq '.b' - <<'YAML'
a: &cat
  c: frog
b: *cat
YAML
```
```yaml
*cat
```
**Перебор псевдонима**
```bash
mihomo yq '.b[]' - <<'YAML'
a: &cat
  c: frog
b: *cat
YAML
```
```yaml
frog
```
**Чтение поля через псевдоним**
```bash
mihomo yq '.b.c' - <<'YAML'
a: &cat
  c: frog
b: *cat
YAML
```
```yaml
frog
```
**Индексирование массива**
```bash
mihomo yq '.[0]' - <<'YAML'
- 1
- 2
- 3
YAML
```
```yaml
1
```
**Индексирование вложенных массивов**
```bash
printf '%s\n' '[[], [cat]]' | mihomo yq '.[1][0]' -
```
```yaml
cat
```
**Чтение числового ключа отображения**
```bash
printf '%s\n' '2: cat' | mihomo yq '.[2]' -
```
```yaml
cat
```
**Чтение несуществующего числового ключа**
```bash
printf '%s\n' 'a: b' | mihomo yq '.[0]' -
```
```yaml
null
```
**Чтение унаследованного поля**
```bash
mihomo yq '.foobar.a' - <<'YAML'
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
foo_a
```
**Чтение локального переопределения**
```bash
mihomo yq '.foobar.thing' - <<'YAML'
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
foobar_thing
```
**Чтение нескольких индексов**
```bash
mihomo yq '.a[0, 2]' - <<'YAML'
a:
  - a
  - b
  - c
YAML
```
```yaml
a
c
```
**Чтение переопределения в устаревшем режиме**
```bash
mihomo yq --yaml-fix-merge-anchor-to-spec=false '.foobar.c' - <<'YAML'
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
foo_c
```
**Чтение списка слияния в устаревшем режиме**
```bash
mihomo yq --yaml-fix-merge-anchor-to-spec=false '.foobarList.thing' - <<'YAML'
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
bar_thing
```
**Перебор объединённого отображения в устаревшем режиме**
```bash
mihomo yq --yaml-fix-merge-anchor-to-spec=false '.foobar[]' - <<'YAML'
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
foo_c
foo_a
foobar_thing
```
**Перебор списка слияния в устаревшем режиме**
```bash
mihomo yq --yaml-fix-merge-anchor-to-spec=false '.foobarList[]' - <<'YAML'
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
bar_b
foo_a
bar_thing
foobarList_c
```
**Чтение переопределения с исправленным приоритетом**
```bash
mihomo yq --yaml-fix-merge-anchor-to-spec=true '.foobar.c' - <<'YAML'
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
foobar_c
```
**Чтение списка слияния с исправленным приоритетом**
```bash
mihomo yq --yaml-fix-merge-anchor-to-spec=true '.foobarList.thing' - <<'YAML'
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
foo_thing
```
**Перебор объединённого отображения с исправленным приоритетом**
```bash
mihomo yq --yaml-fix-merge-anchor-to-spec=true '.foobar[]' - <<'YAML'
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
foo_a
foobar_thing
foobar_c
```
**Перебор списка слияния с исправленным приоритетом**
```bash
mihomo yq --yaml-fix-merge-anchor-to-spec=true '.foobarList[]' - <<'YAML'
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
foobarList_b
foo_thing
foobarList_c
foo_a
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Рекурсивный обход {: #recursive-descent }
Обе формы включают начальный узел. `..` проходит по значениям, а `...` посещает и ключи отображений. Сочетайте любую из них с `select` для поиска на любой глубине. Рекурсия не следует за псевдонимами и не раскрывает ключи слияния. Если нужно посещать унаследованные значения, сначала примените `explode(.)`.

**Посещение вложенных значений**
```bash
printf '%s\n' 'a: frog' | mihomo yq '..' -
```
```yaml
a: frog
frog
```
**Поиск узлов по ключу**
```bash
mihomo yq '[.. | select(has("name"))]' - <<'YAML'
a:
  name: frog
  b:
    name: blog
    age: 12
YAML
```
```yaml
- name: frog
  b:
    name: blog
    age: 12
- name: blog
  age: 12
```
**Поиск узлов по значению**
```bash
mihomo yq '.. | select(. == "frog")' - <<'YAML'
a:
  nameA: frog
  b:
    nameB: frog
    age: 12
YAML
```
```yaml
frog
frog
```
**Посещение ключей и значений**
```bash
printf '%s\n' 'a: frog' | mihomo yq '...' -
```
```yaml
a: frog
a
frog
```
**Посещение псевдонимов без раскрытия**
```bash
mihomo yq '[..]' - <<'YAML'
a: &cat
  c: frog
b: *cat
YAML
```
```yaml
- a: &cat
    c: frog
  b: *cat
- &cat
  c: frog
- frog
- *cat
```
**Обход отображения с ключами слияния**
```bash
mihomo yq '.foobar | [..]' - <<'YAML'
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
- c: foobar_c
  <<: *foo
  thing: foobar_thing
- foobar_c
- *foo
- foobar_thing
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Ключи {: #keys }
`keys` перечисляет ключи отображения или индексы массива. `key` обращается к ключу текущего узла, поэтому присваивание ему может переименовать запись. При обходе с `...` оператор `is_key` определяет узлы-ключи.

**Список ключей отображения**
```bash
mihomo yq 'keys' - <<'YAML'
dog: woof
cat: meow
YAML
```
```yaml
- dog
- cat
```
**Список индексов массива**
```bash
mihomo yq 'keys' - <<'YAML'
- apple
- banana
YAML
```
```yaml
- 0
- 1
```
**Чтение индекса массива**
```bash
mihomo yq '.[1] | key' - <<'YAML'
- 1
- 2
- 3
YAML
```
```yaml
1
```
**Чтение ключа отображения**
```bash
printf '%s\n' 'a: thing' | mihomo yq '.a | key' -
```
```yaml
a
```
**Поиск ключа в корне**
```bash
printf '%s\n' '{}' | mihomo yq 'key' -
```
Нет вывода.

**Переименование ключа отображения**
```bash
mihomo yq '(.a.x | key) = "meow"' - <<'YAML'
a:
  x: 3
  y: 4
YAML
```
```yaml
a:
  meow: 3
  y: 4
```
**Чтение комментария ключа**
```bash
mihomo yq '.a.x | key | headComment' - <<'YAML'
a:
  # comment on key
  x: 3
  y: 4
YAML
```
```yaml
comment on key
```
**Определение узлов-ключей**
```bash
mihomo yq '[... | { "p": path | join("."), "isKey": is_key, "tag": tag }]' - <<'YAML'
a:
  b:
    - cat
  c: frog
YAML
```
```yaml
- p: ""
  isKey: false
  tag: '!!map'
- p: a
  isKey: true
  tag: '!!str'
- p: a
  isKey: false
  tag: '!!map'
- p: a.b
  isKey: true
  tag: '!!str'
- p: a.b
  isKey: false
  tag: '!!seq'
- p: a.b.0
  isKey: false
  tag: '!!str'
- p: a.c
  isKey: true
  tag: '!!str'
- p: a.c
  isKey: false
  tag: '!!str'
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Путь {: #path }
Путь — это массив ключей отображений и индексов массивов. `setpath(pathArray; value)` создаёт отсутствующие контейнеры. `delpaths` принимает массив путей, даже если удаляется один путь. Если ключ может содержать точку, храните пути в виде массивов.

**Чтение пути отображения**
```bash
mihomo yq '.a.b | path' - <<'YAML'
a:
  b: cat
YAML
```
```yaml
- a
- b
```
**Чтение последнего ключа**
```bash
mihomo yq '.a.b | path | .[-1]' - <<'YAML'
a:
  b: cat
YAML
```
```yaml
b
```
**Чтение пути массива**
```bash
mihomo yq '.a.[] | select(. == "dog") | path' - <<'YAML'
a:
  - cat
  - dog
YAML
```
```yaml
- a
- 1
```
**Чтение последнего индекса**
```bash
mihomo yq '.a.[] | select(. == "dog") | path | .[-1]' - <<'YAML'
a:
  - cat
  - dog
YAML
```
```yaml
1
```
**Возврат путей со значениями**
```bash
mihomo yq '.a[] | select(. == "*og") | [{"path":path, "value":.}]' - <<'YAML'
a:
  - cat
  - dog
  - frog
YAML
```
```yaml
- path:
    - a
    - 1
  value: dog
- path:
    - a
    - 2
  value: frog
```
**Установка пути**
```bash
mihomo yq 'setpath(["a", "b"]; "things")' - <<'YAML'
a:
  b: cat
YAML
```
```yaml
a:
  b: things
```
**Создание отображения по пути**
```bash
mihomo yq --null-input 'setpath(["a", "b"]; "things")'
```
```yaml
a:
  b: things
```
**Сохранение только выбранных путей**
```bash
mihomo yq '(.parentB.child2, .parentC.child1) as $i
  ireduce({}; setpath($i | path; $i))' - <<'YAML'

parentA: bob
parentB:
  child1: i am child1
  child2: i am child2
parentC:
  child1: me child1
  child2: me child2
YAML
```
```yaml
parentB:
  child2: i am child2
parentC:
  child1: me child1
```
**Установка элемента массива**
```bash
mihomo yq 'setpath(["a", 0]; "things")' - <<'YAML'
a:
  - cat
  - frog
YAML
```
```yaml
a:
  - things
  - frog
```
**Создание массива по пути**
```bash
mihomo yq --null-input 'setpath(["a", 0]; "things")'
```
```yaml
a:
  - things
```
**Удаление путей отображения**
```bash
mihomo yq 'delpaths([["a", "c"], ["a", "d"]])' - <<'YAML'
a:
  b: cat
  c: dog
  d: frog
YAML
```
```yaml
a:
  b: cat
```
**Удаление пути массива**
```bash
mihomo yq 'delpaths([["a", 0]])' - <<'YAML'
a:
  - cat
  - frog
YAML
```
```yaml
a:
  - frog
```
**Передача неверного списка путей**
```bash
mihomo yq 'delpaths(["a", 0])' - <<'YAML'
a:
  - cat
  - frog
YAML
```
Ожидается вывод в стандартный поток ошибок (статус выхода 1).
```text
Error: DELPATHS: expected entry [0] to be a sequence, but its a !!str. Note that delpaths takes an array of path arrays, e.g. [["a", "b"]]
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Родитель и корень {: #parent-and-root }
`parent` поднимается на один уровень, `parent(2)` — на два. `parents` перечисляет предков от ближайшего к самому дальнему. Отрицательный индекс отсчитывается от корня, поэтому `parent(-1)` выбирает корень. Поиск родителя в корне не даёт результатов.

**Подъём на один уровень**
```bash
mihomo yq '.a.nested | parent' - <<'YAML'
a:
  nested: cat
YAML
```
```yaml
nested: cat
```
**Поиск родителей совпадающих узлов**
```bash
mihomo yq '.. | select(. == "banana") | parent' - <<'YAML'
a:
  fruit: apple
  name: bob
b:
  fruit: banana
  name: sam
YAML
```
```yaml
fruit: banana
name: sam
```
**Чтение соседнего узла через родителя**
```bash
mihomo yq '.. | select(. == "banana") | parent.name' - <<'YAML'
a:
  fruit: apple
  name: bob
b:
  fruit: banana
  name: sam
YAML
```
```yaml
sam
```
**Список предков**
```bash
mihomo yq '.a.b.c | parents' - <<'YAML'
a:
  b:
    c: cat
YAML
```
```yaml
- c: cat
- b:
    c: cat
- a:
    b:
      c: cat
```
**Выбор корня по отрицательному индексу**
```bash
mihomo yq '.a.b.c | parent(-1)' - <<'YAML'
a:
  b:
    c: cat
YAML
```
```yaml
a:
  b:
    c: cat
```
**Прямой выбор корня**
```bash
mihomo yq '.a.b.c | root' - <<'YAML'
a:
  b:
    c: cat
YAML
```
```yaml
a:
  b:
    c: cat
```
**Подъём на два уровня**
```bash
mihomo yq '.a.b.c | parent(2)' - <<'YAML'
a:
  b:
    c: cat
YAML
```
```yaml
b:
  c: cat
```
**Подъём на три уровня**
```bash
mihomo yq '.a.b.c | parent(3)' - <<'YAML'
a:
  b:
    c: cat
YAML
```
```yaml
a:
  b:
    c: cat
```
**Индексирование предков от корня**
```bash
mihomo yq '.a.b.c | parent(-2)' - <<'YAML'
a:
  b:
    c: cat
YAML
```
```yaml
b:
  c: cat
```
**Запрос родителя в корне**
```bash
printf '%s\n' '{}' | mihomo yq 'parent' -
```
Нет вывода.
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Срезание массивов и строк {: #slice-arrays-and-strings }
Начало включается, конец — нет. Пропустите любую границу, чтобы продолжить до этого края. Отрицательные границы отсчитываются с конца. Для строк срезание работает с кодовыми точками Unicode.

**Срезание массива**
```bash
mihomo yq '.[1:3]' - <<'YAML'
- cat
- dog
- frog
- cow
YAML
```
```yaml
- dog
- frog
```
**Пропуск начала**
```bash
mihomo yq '.[:2]' - <<'YAML'
- cat
- dog
- frog
- cow
YAML
```
```yaml
- cat
- dog
```
**Пропуск конца**
```bash
mihomo yq '.[2:]' - <<'YAML'
- cat
- dog
- frog
- cow
YAML
```
```yaml
- frog
- cow
```
**Отсчёт с конца**
```bash
mihomo yq '.[1:-1]' - <<'YAML'
- cat
- dog
- frog
- cow
YAML
```
```yaml
- dog
- frog
```
**Вставка в середину массива**
```bash
mihomo yq '(.[] | select(. == "dog") | key + 1) as $pos | .[0:($pos)] + ["rabbit"] + .[$pos:]' - <<'YAML'
- cat
- dog
- frog
- cow
YAML
```
```yaml
- cat
- dog
- rabbit
- frog
- cow
```
**Срезание строки**
```bash
printf '%s\n' 'country: Australia' | mihomo yq '.country[0:5]' -
```
```yaml
Austr
```
**Взятие конца строки**
```bash
printf '%s\n' 'country: Australia' | mihomo yq '.country[5:]' -
```
```yaml
alia
```
**Взятие начала строки**
```bash
printf '%s\n' 'country: Australia' | mihomo yq '.country[:5]' -
```
```yaml
Austr
```
**Отсчёт с конца строки**
```bash
printf '%s\n' 'country: Australia' | mihomo yq '.country[-5:]' -
```
```yaml
ralia
```
**Срезание текста Unicode**
```bash
printf '%s\n' 'greeting: héllo' | mihomo yq '.greeting[1:3]' -
```
```yaml
él
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Длина {: #length }
Подсчитывает записи отображения, элементы последовательности или байты UTF-8 в тексте скаляра. Длина null равна нулю. Для не-ASCII строк число байтов может отличаться от числа символов.

**Измерение длины строки**
```bash
printf '%s\n' 'a: cat' | mihomo yq '.a | length' -
```
```yaml
3
```
**Измерение длины null**
```bash
printf '%s\n' 'a: null' | mihomo yq '.a | length' -
```
```yaml
0
```
**Подсчёт записей отображения**
```bash
mihomo yq 'length' - <<'YAML'
a: cat
c: dog
YAML
```
```yaml
2
```
**Подсчёт элементов массива**
```bash
mihomo yq 'length' - <<'YAML'
- 2
- 4
- 6
- 8
YAML
```
```yaml
4
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Вид {: #kind }
Проверяет структуру узла. Типичные результаты: `map`, `seq` и `scalar`. Пользовательский тег YAML не меняет эту структуру. Для типа скаляра используйте [tag](operators-advanced.md#tag).

**Проверка структуры каждого узла**
```bash
mihomo yq '.. | kind' - <<'YAML'
a: cat
b: 5
c: 3.2
e: true
f: []
g: {}
h: null
YAML
```
```yaml
map
scalar
scalar
scalar
scalar
seq
map
scalar
```
**Проверка узлов с пользовательскими тегами**
```bash
mihomo yq '.. | kind' - <<'YAML'
a: !!thing cat
b: !!foo {}
c: !!bar []
YAML
```
```yaml
map
scalar
map
seq
```
**Комментирование только скаляров**
```bash
mihomo yq '(.. | select(kind == "scalar")) line_comment = "this is a scalar"' - <<'YAML'
a:
  b: 5
  c: 3.2
e: true
f: []
g: {}
h: null
YAML
```
```yaml
a:
  b: 5 # this is a scalar
  c: 3.2 # this is a scalar
e: true # this is a scalar
f: []
g: {}
h: null # this is a scalar
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Строка {: #line }
Читает исходный номер строки (с единицы). Используйте `key | line` для позиции ключа. Созданный узел без записанной строки возвращает ноль.

**Поиск номера строки значения**
```bash
mihomo yq '.b | line' - <<'YAML'
a: cat
b:
  c: cat
YAML
```
```yaml
3
```
**Поиск номера строки ключа**
```bash
mihomo yq '.b | key | line' - <<'YAML'
a: cat
b:
  c: cat
YAML
```
```yaml
2
```
**Чтение первой строки**
```bash
printf '%s\n' 'a: cat' | mihomo yq '.a | line' -
```
```yaml
1
```
**Проверка созданного узла**
```bash
mihomo yq --null-input '{"a": "new entry"} | line'
```
```yaml
0
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Столбец {: #column }
Читает исходный номер столбца (с единицы). Ключ и значение могут начинаться в разных столбцах. Отсутствующая позиция возвращается как ноль.

**Поиск номера столбца значения**
```bash
mihomo yq '.b | column' - <<'YAML'
a: cat
b: bob
YAML
```
```yaml
4
```
**Поиск номера столбца ключа**
```bash
mihomo yq '.b | key | column' - <<'YAML'
a: cat
b: bob
YAML
```
```yaml
1
```
**Чтение первого столбца**
```bash
printf '%s\n' 'a: cat' | mihomo yq '.a | key | column' -
```
```yaml
1
```
**Проверка созданного узла**
```bash
mihomo yq --null-input '{"a": "new entry"} | column'
```
```yaml
0
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)