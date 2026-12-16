# Создание и обновление

### Сбор в массив {: #collect-into-an-array }
Соберите ноль или более результатов в одну последовательность. Выражение без совпадений даёт пустую последовательность. Квадратные скобки в `[.items[]]` собирают элементы, выведенные внутренним `[]`.

**Построение пустого массива**
```bash
mihomo yq --null-input '[]'
```
```yaml
[]
```
**Сбор одного значения**
```bash
mihomo yq --null-input '["cat"]'
```
```yaml
- cat
```
**Сбор нескольких результатов**
```bash
mihomo yq '[.a, .b]' - <<'YAML'
a: cat
b: dog
YAML
```
```yaml
- cat
- dog
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Создание отображения {: #create-a-map }
Постройте отображение из литеральных или вычисляемых ключей и значений. Вычисляемые ключи заключайте в круглые скобки, как в `{(.name): .value}`. Выражение, выводящее несколько значений, может создать несколько отображений.

**Создание пустого отображения**
```bash
mihomo yq --null-input '{}'
```
```yaml
{}
```
**Обёртывание существующего отображения**
```bash
printf '%s\n' 'name: Mike' | mihomo yq '{"wrap": .}' -
```
```yaml
wrap:
  name: Mike
```
**Использование вычисляемого ключа с несколькими значениями**
Несколько значений могут дать один и тот же ключ более одного раза. Когда результат должен содержать уникальные ключи, используйте одно значение-массив, например `{.name: [.pets[]]}`.
```bash
mihomo yq '{.name: .pets.[]}' - <<'YAML'
name: Mike
pets:
  - cat
  - dog
YAML
```
```yaml
Mike: cat
Mike: dog
```
**Построение отображений в нескольких документах**
```bash
mihomo yq '{.name: .pets.[]}' - <<'YAML'
name: Mike
pets:
  - cat
  - dog
---
name: Rosey
pets:
  - monkey
  - sheep
YAML
```
```yaml
Mike: cat
Mike: dog
---
Rosey: monkey
Rosey: sheep
```
**Создание отображения без входа**
```bash
mihomo yq --null-input '{"wrap": "frog"}'
```
```yaml
wrap: frog
```
**Создание нескольких вложенных отображений**
```bash
mihomo yq --null-input '(.a.b = "foo") | (.d.e = "bar")'
```
```yaml
a:
  b: foo
d:
  e: bar
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Присваивание и обновление {: #assign-and-update }
Обычное присваивание вычисляет замену в контексте входа. Относительное присваивание вычисляет её отдельно для каждой цели. На пути к цели могут создаваться отсутствующие контейнеры. Пользовательский тег цели обычно сохраняется. Используйте `=c`, чтобы взять тег замены.

**Создание вложенного документа**
```bash
mihomo yq --null-input '.a.b = "cat" | .x = "frog"'
```
```yaml
a:
  b: cat
x: frog
```
**Замена узла его потомком**
```bash
mihomo yq '.a |= .b' - <<'YAML'
a:
  b:
    g: foof
YAML
```
```yaml
a:
  g: foof
```
**Удвоение каждого элемента массива**
```bash
mihomo yq '.[] |= . * 2' - <<'YAML'
- 1
- 2
- 3
YAML
```
```yaml
- 2
- 4
- 6
```
**Копирование значения из другого файла**
Сохраните как `sample.yml`.
```yaml
a: apples
```
Сохраните как `another.yml`.
```yaml
b: bob
```
```bash
mihomo yq eval-all 'select(fileIndex==0).a = select(fileIndex==1) | select(fileIndex==0)' sample.yml another.yml
```
```yaml
a:
  b: bob
```
**Копирование значения соседнего узла**
```bash
mihomo yq '.a = .b' - <<'YAML'
a:
  b: child
b: sibling
YAML
```
```yaml
a: sibling
b: sibling
```
**Обновление нескольких путей**
```bash
mihomo yq '(.a, .c) = "potato"' - <<'YAML'
a: fieldA
b: fieldB
c: fieldC
YAML
```
```yaml
a: potato
b: fieldB
c: potato
```
**Присваивание строки**
```bash
mihomo yq '.a.b = "frog"' - <<'YAML'
a:
  b: apple
YAML
```
```yaml
a:
  b: frog
```
**Использование относительного присваивания**
```bash
mihomo yq '.a.b |= "frog"' - <<'YAML'
a:
  b: apple
YAML
```
```yaml
a:
  b: frog
```
**Обновление вложенной выборки**
```bash
mihomo yq '(.a[] | select(. == "apple")) = "frog"' - <<'YAML'
a:
  b: apple
  c: cactus
YAML
```
```yaml
a:
  b: frog
  c: cactus
```
**Замена выбранных элементов массива**
```bash
mihomo yq '(.[] | select(. == "*andy")) = "bogs"' - <<'YAML'
- candy
- apple
- sandy
YAML
```
```yaml
- bogs
- apple
- bogs
```
**Создание отсутствующего отображения**
```bash
printf '%s\n' '{}' | mihomo yq '.a.b |= "bogs"' -
```
```yaml
a:
  b: bogs
```
**Сохранение якоря при замене значения**
```bash
printf '%s\n' 'a: &cool cat' | mihomo yq '.a = "dog"' -
```
```yaml
a: &cool dog
```
**Создание отсутствующих отображений и массивов**
```bash
printf '%s\n' '{}' | mihomo yq '.a.b.[0] |= "bogs"' -
```
```yaml
a:
  b:
    - bogs
```
**Сохранение пользовательского тега цели**
```bash
mihomo yq '.a = .b' - <<'YAML'
a: !cat meow
b: !dog woof
YAML
```
```yaml
a: !cat woof
b: !dog woof
```
**Замена пользовательского тега цели**
```bash
mihomo yq '.a =c .b' - <<'YAML'
a: !cat meow
b: !dog woof
YAML
```
```yaml
a: !dog woof
b: !dog woof
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Обработка в контексте {: #with }
Выполните блок обновлений относительно каждого выбранного узла и верните внешний документ. Это позволяет держать длинный путь в одном месте и делает соседние поля доступными в каждом обновлении.

**Обновление значения и его стиля**
```bash
mihomo yq 'with(.a.deeply.nested; . = "newValue" | . style="single")' - <<'YAML'
a:
  deeply:
    nested: value
YAML
```
```yaml
a:
  deeply:
    nested: 'newValue'
```
**Изменение нескольких вложенных свойств**
```bash
mihomo yq 'with(.a.deeply; .nested = "newValue" | .other= "newThing")' - <<'YAML'
a:
  deeply:
    nested: value
    other: thing
YAML
```
```yaml
a:
  deeply:
    nested: newValue
    other: newThing
```
**Обновление элементов массива относительно каждого из них**
```bash
mihomo yq 'with(.myArray[]; .b = .a + " yum")' - <<'YAML'
myArray:
  - a: apple
  - a: banana
YAML
```
```yaml
myArray:
  - a: apple
    b: apple yum
  - a: banana
    b: banana yum
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Удаление {: #delete }
Удалите выбранные записи отображения или элементы массива и верните внешний документ. Несовпавшая выборка оставляет вход неизменным. Если пути уже хранятся в виде массивов, используйте [delpaths](operators-traverse.md#path).

**Удаление записи отображения**
```bash
mihomo yq 'del(.b)' - <<'YAML'
a: cat
b: dog
YAML
```
```yaml
a: cat
```
**Удаление вложенного поля**
```bash
mihomo yq 'del(.a.a1)' - <<'YAML'
a:
  a1: fred
  a2: frood
YAML
```
```yaml
a:
  a2: frood
```
**Удаление элемента массива**
```bash
mihomo yq 'del(.[1])' - <<'YAML'
- 1
- 2
- 3
YAML
```
```yaml
- 1
- 3
```
**Удаление вложенного элемента массива**
```bash
mihomo yq 'del(.[0].a)' - <<'YAML'
- a: cat
  b: dog
YAML
```
```yaml
- b: dog
```
**Сохранение несовпавших записей**
```bash
mihomo yq 'del(.c)' - <<'YAML'
a: cat
b: dog
YAML
```
```yaml
a: cat
b: dog
```
**Удаление совпадающих записей**
```bash
mihomo yq 'del( .[] | select(. == "*at") )' - <<'YAML'
a: cat
b: dog
c: bat
YAML
```
```yaml
b: dog
```
**Рекурсивное удаление совпадающих ключей**
```bash
mihomo yq 'del(.. | select(has("name")).name)' - <<'YAML'
a:
  name: frog
  b:
    name: blog
    age: 12
YAML
```
```yaml
a:
  b:
    age: 12
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Выбор {: #pick }
Оставьте только запрошенные ключи отображения или индексы массива. Передайте ключи или индексы в массиве в желаемом порядке результата.

**Выбор ключей отображения**
```bash
mihomo yq '.myMap |= pick(["hamster", "cat", "goat"])' - <<'YAML'
myMap:
  cat: meow
  dog: bark
  thing: hamster
  hamster: squeak
YAML
```
```yaml
myMap:
  hamster: squeak
  cat: meow
```
**Размещение одного ключа первым и сохранение остальных**
```bash
mihomo yq '.myMap |= pick( (["thing"] + keys) | unique)' - <<'YAML'
myMap:
  cat: meow
  dog: bark
  thing: hamster
  hamster: squeak
YAML
```
```yaml
myMap:
  thing: hamster
  cat: meow
  dog: bark
  hamster: squeak
```
**Выбор индексов массива**
```bash
mihomo yq 'pick([2, 0, 734, -5])' - <<'YAML'
- cat
- leopard
- lion
YAML
```
```yaml
- lion
- cat
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Пропуск {: #omit }
Удалите список ключей отображения или индексов массива. Это полезно для проецирования значения, когда нужно исключить лишь несколько полей.

**Пропуск ключей отображения**
```bash
mihomo yq '.myMap |= omit(["hamster", "cat", "goat"])' - <<'YAML'
myMap:
  cat: meow
  dog: bark
  thing: hamster
  hamster: squeak
YAML
```
```yaml
myMap:
  dog: bark
  thing: hamster
```
**Пропуск индексов массива**
```bash
mihomo yq 'omit([2, 0, 734, -5])' - <<'YAML'
- cat
- leopard
- lion
YAML
```
```yaml
- leopard
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Записи {: #entries }
`to_entries` создаёт массив пар `key` и `value`. `from_entries` строит отображение, даже из числовых ключей. `with_entries(expression)` преобразует пары и перестраивает отображение. Используйте его для переименования, сортировки или фильтрации ключей.

**Список записей отображения**
```bash
mihomo yq 'to_entries' - <<'YAML'
a: 1
b: 2
YAML
```
```yaml
- key: a
  value: 1
- key: b
  value: 2
```
**Список записей массива с индексами**
```bash
mihomo yq 'to_entries' - <<'YAML'
- a
- b
YAML
```
```yaml
- key: 0
  value: a
- key: 1
  value: b
```
**Список записей null**
```bash
printf '%s\n' 'null' | mihomo yq 'to_entries' -
```
Нет вывода.

**Восстановление отображения из записей**
```bash
mihomo yq 'to_entries | from_entries' - <<'YAML'
a: 1
b: 2
YAML
```
```yaml
a: 1
b: 2
```
**Построение отображения с числовыми ключами**
```bash
mihomo yq 'to_entries | from_entries' - <<'YAML'
- a
- b
YAML
```
```yaml
0: a
1: b
```
**Переименование ключей**
```bash
mihomo yq 'with_entries(.key |= "KEY_" + .)' - <<'YAML'
a: 1
b: 2
YAML
```
```yaml
KEY_a: 1
KEY_b: 2
```
**Рекурсивное переименование ключей**
```bash
mihomo yq '(.. | select(tag=="!!map")) |= with_entries(.key |= "KEY_" + .)' - <<'YAML'
a: 1
b:
  b_a: nested
  b_b: thing
YAML
```
```yaml
KEY_a: 1
KEY_b:
  KEY_b_a: nested
  KEY_b_b: thing
```
**Сортировка ключей отображения по убыванию**
```bash
mihomo yq 'to_entries | sort_by(.key) | reverse | from_entries' - <<'YAML'
a: 1
c: 3
b: 2
YAML
```
```yaml
c: 3
b: 2
a: 1
```
**Фильтрация записей по значению**
```bash
mihomo yq 'with_entries(select(.value | has("b")))' - <<'YAML'
a:
  b: bird
c:
  d: dog
YAML
```
```yaml
a:
  b: bird
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Массив в отображение {: #array-to-map }
Используйте каждый индекс массива как числовой ключ отображения. Элементы null пропускаются, поэтому ключи результата могут иметь пропуски.

**Сохранение исходных индексов ненулевых элементов**
```bash
mihomo yq '.cool |= array_to_map' - <<'YAML'
cool:
  - null
  - null
  - hello
YAML
```
```yaml
cool:
  2: hello
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Преобразование {: #map }
`map(expression)` вычисляет выражение для каждого потомка и собирает результаты в массив. Используйте `map_values(expression)`, чтобы сохранить ключи отображения. Значение, не давшее результатов, может удалить свою запись.

**Преобразование каждого элемента массива**
```bash
mihomo yq 'map(. + 1)' - <<'YAML'
- 1
- 2
- 3
YAML
```
```yaml
- 2
- 3
- 4
```
**Преобразование каждого значения отображения**
```bash
mihomo yq 'map_values(. + 1)' - <<'YAML'
a: 1
b: 2
c: 3
YAML
```
```yaml
a: 2
b: 3
c: 4
```
**Удаление записей при преобразовании**
```bash
mihomo yq 'map_values(select(. != null))' - <<'YAML'
a: 1
b: null
c: 3
YAML
```
```yaml
a: 1
c: 3
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Свёртка {: #reduce }
Сверните последовательность результатов в одно значение. Оператор `ireduce` размещается между привязкой переменной и блоком в круглых скобках. При каждой итерации `.` — это аккумулятор, а `$item` — следующий вход. Для суммы начинайте с `0`, для отображения — с `{}`, для массива — с `[]`. Если входы поступают из разных документов, используйте `eval-all`.

**Суммирование чисел**
```bash
mihomo yq '.[] as $item ireduce (0; . + $item)' - <<'YAML'
- 10
- 2
- 5
- 3
YAML
```
```yaml
20
```
#### Объединение каждого документа {: #merge-every-document }
`eval-all` делает все документы доступными для одной свёртки. Поздние отображения предоставляют значения для пересекающихся полей.
Сохраните как `sample.yml`.
```yaml
a: cat
```
Сохраните как `another.yml`.
```yaml
b: dog
```
```bash
mihomo yq eval-all '. as $item ireduce ({}; . * $item )' sample.yml another.yml
```
```yaml
a: cat
b: dog
```
**Индексирование массива по полю**
```bash
mihomo yq '.[] as $item ireduce ({}; .[$item | .name] = ($item | .has) )' - <<'YAML'
- name: Cathy
  has: apples
- name: Bob
  has: bananas
YAML
```
```yaml
Cathy: apples
Bob: bananas
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Выравнивание {: #flatten }
Уберите вложенность из массива. Необязательная глубина ограничивает число удаляемых уровней массива. Отображения внутри массива сохраняются.

**Удаление всех вложенных уровней массива**
```bash
mihomo yq 'flatten' - <<'YAML'
- 1
- - 2
- - - 3
YAML
```
```yaml
- 1
- 2
- 3
```
**Удаление одного уровня**
```bash
mihomo yq 'flatten(1)' - <<'YAML'
- 1
- - 2
- - - 3
YAML
```
```yaml
- 1
- 2
- - 3
```
**Выравнивание пустого массива**
```bash
printf '%s\n' '- []' | mihomo yq 'flatten' -
```
```yaml
[]
```
**Сохранение отображений без изменений**
```bash
mihomo yq 'flatten' - <<'YAML'
- foo: bar
- - foo: baz
YAML
```
```yaml
- foo: bar
- foo: baz
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Группировка {: #group-by }
Разделите массив на массивы элементов, разделяющих вычисленный ключ. Элементы с отсутствующим полем группировки могут оказаться вместе в группе null.

**Группировка элементов по полю**
```bash
mihomo yq 'group_by(.foo)' - <<'YAML'
- foo: 1
  bar: 10
- foo: 3
  bar: 100
- foo: 1
  bar: 1
YAML
```
```yaml
- - foo: 1
    bar: 10
  - foo: 1
    bar: 1
- - foo: 3
    bar: 100
```
**Группировка элементов с отсутствующими или null-ключами**
```bash
mihomo yq 'group_by(.foo)' - <<'YAML'
- cat: dog
- foo: 1
  bar: 10
- foo: 3
  bar: 100
- no: foo for you
- foo: 1
  bar: 1
YAML
```
```yaml
- - cat: dog
  - no: foo for you
- - foo: 1
    bar: 10
  - foo: 1
    bar: 1
- - foo: 3
    bar: 100
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Транспонирование {: #pivot }
Транспонируйте строки массивов в столбцы или превратите строки отображений в отображение массивов столбцов. Отсутствующие ячейки представляются значениями null.

**Транспонирование массивов**
```bash
mihomo yq 'pivot' - <<'YAML'
- - foo
  - bar
  - baz
- - sis
  - boom
  - bah
YAML
```
```yaml
- - foo
  - sis
- - bar
  - boom
- - baz
  - bah
```
**Транспонирование строк разной длины**
```bash
mihomo yq 'pivot' - <<'YAML'
- - foo
  - bar
  - baz
- - sis
  - boom
  - bah
  - blah
YAML
```
```yaml
- - foo
  - sis
- - bar
  - boom
- - baz
  - bah
- -
  - blah
```
**Преобразование отображений в столбцы**
```bash
mihomo yq 'pivot' - <<'YAML'
- foo: a
  bar: b
  baz: c
- foo: x
  bar: y
  baz: z
YAML
```
```yaml
foo:
  - a
  - x
bar:
  - b
  - y
baz:
  - c
  - z
```
**Обработка отсутствующих полей**
```bash
mihomo yq 'pivot' - <<'YAML'
- foo: a
  bar: b
  baz: c
- foo: x
  bar: y
  baz: z
  what: ever
YAML
```
```yaml
foo:
  - a
  - x
bar:
  - b
  - y
baz:
  - c
  - z
what:
  -
  - ever
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Сортировка {: #sort }
Сортируйте по скалярным значениям или одному и более полям. Элементы с равными ключами сохраняют относительный порядок. Для отображений сортируйте по значению или используйте `key` в выражении. Передайте отсортированный результат в `reverse` для порядка по убыванию.

**Сортировка по строковому полю**
```bash
mihomo yq 'sort_by(.a)' - <<'YAML'
- a: banana
- a: cat
- a: apple
YAML
```
```yaml
- a: apple
- a: banana
- a: cat
```
**Сортировка по нескольким полям**
```bash
mihomo yq 'sort_by(.a, .b)' - <<'YAML'
- a: dog
- a: cat
  b: banana
- a: cat
  b: apple
YAML
```
```yaml
- a: cat
  b: apple
- a: cat
  b: banana
- a: dog
```
**Сортировка по убыванию**
```bash
mihomo yq 'sort_by(.a) | reverse' - <<'YAML'
- a: banana
- a: cat
- a: apple
YAML
```
```yaml
- a: cat
- a: banana
- a: apple
```
**Сортировка вложенного массива**
```bash
mihomo yq '.cool |= sort_by(.a)' - <<'YAML'
cool:
  - a: banana
  - a: cat
  - a: apple
YAML
```
```yaml
cool:
  - a: apple
  - a: banana
  - a: cat
```
**Сортировка отображений по первому ключу**
```bash
mihomo yq '.cool |= sort_by(keys | .[0])' - <<'YAML'
cool:
  - b: banana
  - a: banana
  - c: banana
YAML
```
```yaml
cool:
  - a: banana
  - b: banana
  - c: banana
```
**Сортировка отображения по значению**
```bash
mihomo yq 'sort' - <<'YAML'
y: b
z: a
x: c
YAML
```
```yaml
z: a
y: b
x: c
```
**Сортировка отображения по ключу**
```bash
mihomo yq 'sort_by(key | downcase)' - <<'YAML'
Y: b
z: a
x: c
YAML
```
```yaml
x: c
Y: b
z: a
```
**Сохранение порядка равных ключей**
```bash
mihomo yq 'sort_by(.a)' - <<'YAML'
- a: banana
  b: 1
- a: banana
  b: 2
- a: banana
  b: 3
- a: banana
  b: 4
YAML
```
```yaml
- a: banana
  b: 1
- a: banana
  b: 2
- a: banana
  b: 3
- a: banana
  b: 4
```
**Сортировка по числу**
```bash
mihomo yq 'sort_by(.a)' - <<'YAML'
- a: 10
- a: 100
- a: 1
YAML
```
```yaml
- a: 1
- a: 10
- a: 100
```
**Сортировка по настраиваемому полю даты**
```bash
mihomo yq 'with_dtf("02-Jan-2006"; sort_by(.a))' - <<'YAML'
- a: 12-Jun-2011
- a: 23-Dec-2010
- a: 10-Aug-2011
YAML
```
```yaml
- a: 23-Dec-2010
- a: 12-Jun-2011
- a: 10-Aug-2011
```
**Сортировка смешанных значений с null первыми**
```bash
mihomo yq 'sort' - <<'YAML'
- 8
- 3
- null
- 6
- true
- false
- cat
YAML
```
```yaml
- null
- false
- true
- 3
- 6
- 8
- cat
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Сортировка ключей {: #sort-keys }
Сортируйте ключи отображения по их строковым значениям. `sort_keys(..)` позволяет посещать вложенные отображения, не переупорядочивая массивы. Сортировка может переместить псевдоним перед его якорем. Если результат должен быть самостоятельным, раскройте псевдонимы перед сортировкой.

**Сортировка ключей одного отображения**
```bash
mihomo yq 'sort_keys(.)' - <<'YAML'
c: frog
a: blah
b: bing
YAML
```
```yaml
a: blah
b: bing
c: frog
```
**Рекурсивная сортировка ключей**
```bash
mihomo yq 'sort_keys(..)' - <<'YAML'
bParent:
  c: dog
  array:
    - 3
    - 1
    - 2
aParent:
  z: donkey
  x:
    - c: yum
      b: delish
    - b: ew
      a: apple
YAML
```
```yaml
aParent:
  x:
    - b: delish
      c: yum
    - a: apple
      b: ew
  z: donkey
bParent:
  array:
    - 3
    - 1
    - 2
  c: dog
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Обращение {: #reverse }
Верните массив в обратном порядке. В сочетании с `sort_by` это позволяет показывать наибольшие или самые последние значения первыми.

**Обращение массива**
```bash
mihomo yq 'reverse' - <<'YAML'
- 1
- 2
- 3
YAML
```
```yaml
- 3
- 2
- 1
```
**Сортировка строкового поля по убыванию**
```bash
mihomo yq 'sort_by(.a) | reverse' - <<'YAML'
- a: banana
- a: cat
- a: apple
YAML
```
```yaml
- a: cat
- a: banana
- a: apple
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)