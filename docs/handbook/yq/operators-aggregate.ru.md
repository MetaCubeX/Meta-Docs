# Вычисления и слияние

### Перемешивание {: #shuffle }
Случайным образом измените порядок массива. Результаты различаются между запусками. Этот генератор случайных чисел непригоден для криптографических целей.

**Перемешивание массива**
```bash
mihomo yq 'shuffle' - <<'YAML'
- 1
- 2
- 3
- 4
- 5
YAML
```
Один возможный результат
```yaml
- 5
- 2
- 4
- 1
- 3
```
**Перемешивание вложенного массива**
```bash
mihomo yq '.cool |= shuffle' - <<'YAML'
cool:
  - 1
  - 2
  - 3
  - 4
  - 5
YAML
```
Один возможный результат
```yaml
cool:
  - 5
  - 2
  - 4
  - 1
  - 3
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Уникальность {: #unique }
Сохраните первое вхождение каждого distint значения в порядке входа. `unique_by(.name)` сравнивает только одно поле. Разные написания null могут сохраниться после `unique`. Чтобы считать их одинаковыми в массиве null, сравните их теги.

**Удаление повторяющихся скаляров**
```bash
mihomo yq 'unique' - <<'YAML'
- 2
- 1
- 3
- 2
YAML
```
```yaml
- 2
- 1
- 3
```
**Сравнение разных написаний null**
```bash
mihomo yq 'unique' - <<'YAML'
- ~
- null
- ~
- null
YAML
```
```yaml
- ~
- null
```
**Группировка null по тегам**
```bash
mihomo yq 'unique_by(tag)' - <<'YAML'
- ~
- null
- ~
- null
YAML
```
```yaml
- ~
```
**Удаление повторяющихся отображений**
```bash
mihomo yq 'unique' - <<'YAML'
- name: harry
  pet: cat
- name: billy
  pet: dog
- name: harry
  pet: cat
YAML
```
```yaml
- name: harry
  pet: cat
- name: billy
  pet: dog
```
**Сохранение первого отображения для каждого значения поля**
```bash
mihomo yq 'unique_by(.name)' - <<'YAML'
- name: harry
  pet: cat
- name: billy
  pet: dog
- name: harry
  pet: dog
YAML
```
```yaml
- name: harry
  pet: cat
- name: billy
  pet: dog
```
**Удаление повторяющихся массивов**
```bash
mihomo yq 'unique' - <<'YAML'
- - cat
  - dog
- - cat
  - sheep
- - cat
  - dog
YAML
```
```yaml
- - cat
  - dog
- - cat
  - sheep
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Минимум {: #minimum }
Верните наименьшее значение массива. Пустой массив не даёт результата.

**Поиск наименьшего целого**
```bash
mihomo yq 'min' - <<'YAML'
- 99
- 16
- 12
- 6
- 66
YAML
```
```yaml
6
```
**Поиск наименьшей строки**
```bash
mihomo yq 'min' - <<'YAML'
- foo
- bar
- baz
YAML
```
```yaml
bar
```
**Минимум пустого массива**
```bash
printf '%s\n' '[]' | mihomo yq 'min' -
```
Нет вывода.
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Максимум {: #maximum }
Верните наибольшее значение массива. Пустой массив не даёт результата.

**Поиск наибольшего целого**
```bash
mihomo yq 'max' - <<'YAML'
- 99
- 16
- 12
- 6
- 66
YAML
```
```yaml
99
```
**Поиск наибольшей строки**
```bash
mihomo yq 'max' - <<'YAML'
- foo
- bar
- baz
YAML
```
```yaml
foo
```
**Максимум пустого массива**
```bash
printf '%s\n' '[]' | mihomo yq 'max' -
```
Нет вывода.
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Сложение {: #add }
Складывайте числа, объединяйте строки или массивы, добавляйте элемент в массив, прибавляйте длительность к метке времени или объединяйте отображения на один уровень. Для вложенных отображений см. [умножение и слияние](#multiply-and-merge). Используйте `+=`, чтобы присвоить результат обратно пути.

**Объединение двух массивов**
```bash
mihomo yq '.a + .b' - <<'YAML'
a:
  - 1
  - 2
b:
  - 3
  - 4
YAML
```
```yaml
- 1
- 2
- 3
- 4
```
**Расширение существующего массива**
```bash
mihomo yq '.a += .b' - <<'YAML'
a: [1,2]
b:
  - 3
  - 4
YAML
```
```yaml
a: [1, 2, 3, 4]
b:
  - 3
  - 4
```
**Добавление null в массив**
```bash
mihomo yq '.a + null' - <<'YAML'
a:
  - 1
  - 2
YAML
```
```yaml
- 1
- 2
```
**Добавление одного элемента**
```bash
mihomo yq '.a += "cat"' - <<'YAML'
a: ['dog']
YAML
```
```yaml
a: ['dog', 'cat']
```
**Добавление элемента в начало**
```bash
mihomo yq '.a = ["cat"] + .a' - <<'YAML'
a:
  - dog
YAML
```
```yaml
a:
  - cat
  - dog
```
**Добавление отображения**
```bash
mihomo yq '.a + {"cat": "meow"}' - <<'YAML'
a:
  - dog: woof
YAML
```
```yaml
- dog: woof
- cat: meow
```
**Добавление в несколько вложенных массивов**
```bash
mihomo yq '.a[].b += ["mouse"]' - <<'YAML'
a:
  a1:
    b:
      - cat
  a2:
    b:
      - dog
  a3: {}
YAML
```
```yaml
a:
  a1:
    b:
      - cat
      - mouse
  a2:
    b:
      - dog
      - mouse
  a3:
    b:
      - mouse
```
**Объединение строк**
```bash
mihomo yq '.a += .b' - <<'YAML'
a: cat
b: meow
YAML
```
```yaml
a: catmeow
b: meow
```
**Сложение с числом с плавающей точкой**
```bash
mihomo yq '.a = .a + .b' - <<'YAML'
a: 3
b: 4.9
YAML
```
```yaml
a: 7.9
b: 4.9
```
**Сложение целых чисел**
```bash
mihomo yq '.a = .a + .b' - <<'YAML'
a: 3
b: 4
YAML
```
```yaml
a: 7
b: 4
```
**Увеличение каждого значения**
```bash
mihomo yq '.[] += 1' - <<'YAML'
a: 3
b: 5
YAML
```
```yaml
a: 4
b: 6
```
**Прибавление длительности**
```bash
printf '%s\n' 'a: 2021-01-01T00:00:00Z' | mihomo yq '.a += "3h10m"' -
```
```yaml
a: 2021-01-01T03:10:00Z
```
**Прибавление длительности с собственным форматом времени**
```bash
mihomo yq 'with_dtf("Monday, 02-Jan-06 at 3:04PM MST", .a += "3h1m")' - <<'YAML'
a: Saturday, 15-Dec-01 at 2:59AM GMT
YAML
```
```yaml
a: Saturday, 15-Dec-01 at 6:00AM GMT
```
**Прибавление значения к null**
```bash
mihomo yq --null-input 'null + "cat"'
```
```yaml
cat
```
**Объединение отображений на один уровень**
```bash
mihomo yq '.a += .b' - <<'YAML'
a:
  thing:
    name: Astuff
    value: x
  a1: cool
b:
  thing:
    name: Bstuff
    legs: 3
  b1: neat
YAML
```
```yaml
a:
  thing:
    name: Bstuff
    legs: 3
  a1: cool
  b1: neat
b:
  thing:
    name: Bstuff
    legs: 3
  b1: neat
```
**Объединение строк с тегами**
```bash
mihomo yq '.a += .b' - <<'YAML'
a: !horse cat
b: !goat _meow
YAML
```
```yaml
a: !horse cat_meow
b: !goat _meow
```
**Сложение чисел с тегами**
```bash
mihomo yq '.a += .b' - <<'YAML'
a: !horse 1.2
b: !goat 2.3
YAML
```
```yaml
a: !horse 3.5
b: !goat 2.3
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Вычитание {: #subtract }
Вычитайте числа или длительности. Для двух массивов удалите элементы слева, которые встречаются справа. Сравнение также обрабатывает вложенные массивы и отображения.

**Вычитание массивов**
```bash
mihomo yq --null-input '[1,2] - [2,3]'
```
```yaml
- 1
```
**Удаление вложенного массива**
```bash
mihomo yq --null-input '[[1], 1, 2] - [[1], 3]'
```
```yaml
- 1
- 2
```
**Удаление вложенного отображения**
```bash
mihomo yq '. - [{"c": "d", "a": "b"}]' - <<'YAML'
- a: b
  c: d
- a: b
YAML
```
```yaml
- a: b
```
**Вычитание чисел с плавающей точкой**
```bash
mihomo yq '.a = .a - .b' - <<'YAML'
a: 3
b: 4.5
YAML
```
```yaml
a: -1.5
b: 4.5
```
**Вычитание целых чисел**
```bash
mihomo yq '.a = .a - .b' - <<'YAML'
a: 3
b: 4
YAML
```
```yaml
a: -1
b: 4
```
**Уменьшение чисел**
```bash
mihomo yq '.[] -= 1' - <<'YAML'
a: 3
b: 5
YAML
```
```yaml
a: 2
b: 4
```
**Вычитание длительности**
```bash
printf '%s\n' 'a: 2021-01-01T03:10:00Z' | mihomo yq '.a -= "3h10m"' -
```
```yaml
a: 2021-01-01T00:00:00Z
```
**Вычитание длительности с собственным форматом**
```bash
mihomo yq 'with_dtf("Monday, 02-Jan-06 at 3:04PM MST", .a -= "3h1m")' - <<'YAML'
a: Saturday, 15-Dec-01 at 6:00AM GMT
YAML
```
```yaml
a: Saturday, 15-Dec-01 at 2:59AM GMT
```
**Вычитание чисел с тегами**
```bash
mihomo yq '.a -= .b' - <<'YAML'
a: !horse 2
b: !goat 1
YAML
```
```yaml
a: !horse 1
b: !goat 1
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Умножение и слияние {: #multiply-and-merge }
Умножайте числа или повторяйте строку целое число раз. Для отображений рекурсивно объединяйте совпадающие ключи. По умолчанию правый массив заменяет левый. `.a * .b` возвращает объединённое значение. Используйте `.a *= .b`, чтобы вернуть весь документ с обновлённым `.a`.
Ставьте суффиксы сразу после `*`. Например, `*?+` добавляет значения массивов только в существующих полях.

| Суффикс | Действие |
| --- | --- |
| `+` | Добавлять массивы. |
| `d` | Объединять элементы массивов по позиции. |
| `?` | Обновлять только поля, уже присутствующие слева. |
| `n` | Добавлять только поля, отсутствующие слева. |
| `c` | Заменять пользовательские теги на входящие. |

Для двух файлов можно также использовать `mihomo yq '. *= load("local.yml")' base.yml`. Для массивов, где один и тот же элемент может встречаться в разных позициях, см. [объединение массивов по общему ключу](#merge-arrays-by-a-shared-key).

**Умножение целых чисел**
```bash
mihomo yq '.a *= .b' - <<'YAML'
a: 3
b: 4
YAML
```
```yaml
a: 12
b: 4
```
**Повторение строкового поля**
```bash
printf '%s\n' 'b: banana' | mihomo yq '.b * 4' -
```
```yaml
bananabananabananabanana
```
**Повторение строки с множителем первым**
```bash
printf '%s\n' 'b: banana' | mihomo yq '4 * .b' -
```
```yaml
bananabananabananabanana
```
**Повторение литеральной строки по значению поля**
```bash
printf '%s\n' 'n: 4' | mihomo yq '"banana" * .n' -
```
```yaml
bananabananabananabanana
```
**Использование поля как множителя**
```bash
printf '%s\n' 'n: 4' | mihomo yq '.n * "banana"' -
```
```yaml
bananabananabananabanana
```
**Возврат только объединённого отображения**
```bash
mihomo yq '.a * .b' - <<'YAML'
a:
  field: me
  fieldA: cat
b:
  field:
    g: wizz
  fieldB: dog
YAML
```
```yaml
field:
  g: wizz
fieldA: cat
fieldB: dog
```
**Сохранение родительского отображения**
```bash
mihomo yq '. * {"a":.b}' - <<'YAML'
a:
  field: me
  fieldA: cat
b:
  field:
    g: wizz
  fieldB: dog
YAML
```
```yaml
a:
  field:
    g: wizz
  fieldA: cat
  fieldB: dog
b:
  field:
    g: wizz
  fieldB: dog
```
**Сохранение стиля левого отображения**
```bash
mihomo yq '. * {"a":.b}' - <<'YAML'
a: {things: great}
b:
  also: "me"
YAML
```
```yaml
a: {things: great, also: "me"}
b:
  also: "me"
```
**Замена массива**
```bash
mihomo yq '. * {"a":.b}' - <<'YAML'
a:
  - 1
  - 2
  - 3
b:
  - 3
  - 4
  - 5
YAML
```
```yaml
a:
  - 3
  - 4
  - 5
b:
  - 3
  - 4
  - 5
```
**Обновление только существующих полей**
```bash
mihomo yq '.a *? .b' - <<'YAML'
a:
  thing: one
  cat: frog
b:
  missing: two
  thing: two
YAML
```
```yaml
thing: two
cat: frog
```
**Добавление только новых полей**
```bash
mihomo yq '.a *n .b' - <<'YAML'
a:
  thing: one
  cat: frog
b:
  missing: two
  thing: two
YAML
```
```yaml
thing: one
cat: frog
missing: two
```
**Добавление массивов**
```bash
mihomo yq '.a *+ .b' - <<'YAML'
a:
  array:
    - 1
    - 2
    - animal: dog
  value: coconut
b:
  array:
    - 3
    - 4
    - animal: cat
  value: banana
YAML
```
```yaml
array:
  - 1
  - 2
  - animal: dog
  - 3
  - 4
  - animal: cat
value: banana
```
**Добавление массивов только в существующие поля**
```bash
mihomo yq '.a *?+ .b' - <<'YAML'
a:
  thing:
    - 1
    - 2
b:
  thing:
    - 3
    - 4
  another:
    - 1
YAML
```
```yaml
thing:
  - 1
  - 2
  - 3
  - 4
```
**Объединение массивов по позиции**
```bash
mihomo yq '.a *d .b' - <<'YAML'
a:
  - name: fred
    age: 12
  - name: bob
    age: 32
b:
  - name: fred
    age: 34
YAML
```
```yaml
- name: fred
  age: 34
- name: bob
  age: 32
```
#### Объединение массивов по общему ключу {: #merge-arrays-by-a-shared-key }
Оба массива используют `.a` в качестве идентификатора. Сначала объедините их и превратите каждый элемент в отображение с одной записью, ключом которой является его идентификатор. Сверните эти отображения через `*`, чтобы приходящий элемент изменял только предоставляемые им поля. Соберите значения обратно в массив и запишите его в исходный путь первого документа.
Все три переменные окружения — это выражения. Используйте доверенные пути для `idPath`, `originalPath` и `otherPath`. Этот приём адаптирован из [примера слияния Kev](https://stackoverflow.com/a/70109529/1168223).
Сохраните как `sample.yml`.
```yaml
myArray:
  - a: apple
    b: appleB
  - a: kiwi
    b: kiwiB
  - a: banana
    b: bananaB
something: else
```
Сохраните как `another.yml`.
```yaml
newArray:
  - a: banana
    c: bananaC
  - a: apple
    b: appleB2
  - a: dingo
    c: dingoC
```
```bash
idPath=".a" originalPath=".myArray" otherPath=".newArray" mihomo yq ea '
  (
    (
      (eval(strenv(originalPath)) + eval(strenv(otherPath))) |
      .[] | {(eval(strenv(idPath))): .}
    ) as $item ireduce ({}; . * $item)
    | [.[]]
  ) as $mergedArray
  | select(fi == 0) | (eval(strenv(originalPath))) = $mergedArray
' sample.yml another.yml
```
```yaml
myArray:
  - a: apple
    b: appleB2
  - a: kiwi
    b: kiwiB
  - a: banana
    b: bananaB
    c: bananaC
  - a: dingo
    c: dingoC
something: else
```
**Обёртывание значения под новым ключом**
```bash
mihomo yq '. * {"a": {"c": .a}}' - <<'YAML'
a: cat
b: dog
YAML
```
```yaml
a:
  c: cat
b: dog
```
**Объединение значений, содержащих псевдонимы**
Извлечённый фрагмент может содержать псевдоним, якорь которого находится в другом месте входа. Если результат будет использоваться отдельно, примените `explode(.)` к источнику перед извлечением.
```bash
mihomo yq '.c * .b' - <<'YAML'
a: &cat
  c: frog
b:
  f: *cat
c:
  g: thongs
YAML
```
```yaml
g: thongs
f: *cat
```
**Копирование имени якоря**
```bash
mihomo yq '.c * .a' - <<'YAML'
a:
  c: &cat frog
b:
  f: *cat
c:
  g: thongs
YAML
```
```yaml
g: thongs
c: &cat frog
```
**Объединение отображений с ключами слияния**
```bash
mihomo yq '.foobar * .foobarList' - <<'YAML'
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
c: foobarList_c
<<:
  - *foo
  - *bar
thing: foobar_thing
b: foobarList_b
```
**Умножение чисел с тегами**
```bash
mihomo yq '.a = .a * .b' - <<'YAML'
a: !horse 2
b: !goat 3
YAML
```
```yaml
a: !horse 6
b: !goat 3
```
**Объединение отображений с тегами**
```bash
mihomo yq '.a = .a * .b' - <<'YAML'
a: !horse
  cat: meow
b: !goat
  dog: woof
YAML
```
```yaml
a: !horse
  cat: meow
  dog: woof
b: !goat
  dog: woof
```
**Замена пользовательских тегов**
```bash
mihomo yq '.a *=c .b' - <<'YAML'
a: !horse
  cat: meow
b: !goat
  dog: woof
YAML
```
```yaml
a: !goat
  cat: meow
  dog: woof
b: !goat
  dog: woof
```
**Объединение null с отображением**
```bash
mihomo yq --null-input 'null * {"some": "thing"}'
```
```yaml
some: thing
```
**Объединение отображения с null**
```bash
mihomo yq --null-input '{"some": "thing"} * null'
```
```yaml
some: thing
```
**Объединение null с массивом**
```bash
mihomo yq --null-input 'null * ["some"]'
```
```yaml
- some
```
**Объединение массива с null**
```bash
mihomo yq --null-input '["some"] * null'
```
```yaml
- some
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Деление {: #divide }
Делите числа или разбивайте строку по строковому разделителю. Деление на ноль может дать бесконечность. Перед выводом результата для JSON проверьте делитель.

**Разбиение строки**
```bash
mihomo yq '.c = .a / .b' - <<'YAML'
a: cat_meow
b: _
YAML
```
```yaml
a: cat_meow
b: _
c:
  - cat
  - meow
```
**Деление чисел**
```bash
mihomo yq '.a = .a / .b' - <<'YAML'
a: 12
b: 2.5
YAML
```
```yaml
a: 4.8
b: 2.5
```
**Деление на ноль**
```bash
mihomo yq '.a = .a / 0 | .b = .b / 0' - <<'YAML'
a: 1
b: -1
YAML
```
```yaml
a: +Inf
b: -Inf
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Остаток {: #modulo }
Вычислите числовой остаток. Нулевой делитель с целочисленными операндами вызывает ошибку. Остаток от деления на ноль с плавающей точкой может дать `NaN`.

**Вычисление целого остатка**
```bash
mihomo yq '.a = .a % .b' - <<'YAML'
a: 13
b: 2
YAML
```
```yaml
a: 1
b: 2
```
**Вычисление остатка с плавающей точкой**
```bash
mihomo yq '.a = .a % .b' - <<'YAML'
a: 12
b: 2.5
YAML
```
```yaml
a: 2
b: 2.5
```
**Нулевой делитель с целыми числами**
```bash
mihomo yq '.a = .a % .b' - <<'YAML'
a: 1
b: 0
YAML
```
Ожидается стандартный поток ошибок (статус выхода 1)
```text
Error: cannot modulo by 0
```
**Нулевой делитель в вычислениях с плавающей точкой**
```bash
mihomo yq '.a = .a % .b' - <<'YAML'
a: 1.1
b: 0
YAML
```
```yaml
a: NaN
b: 0
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### В число {: #to-number }
Преобразуйте числовые строки в числа. Существующие числа проходят без изменений. Значение, которое нельзя преобразовать, например null, вызывает ошибку с указанием пути.

**Разбор числовых строк**
```bash
mihomo yq '.[] | to_number' - <<'YAML'
- "3"
- "3.1"
- "-1e3"
YAML
```
```yaml
3
3.1
-1e3
```
**Сохранение существующих чисел**
```bash
mihomo yq '.[] | to_number' - <<'YAML'
- 3
- 3.1
- -1e3
YAML
```
```yaml
3
3.1
-1e3
```
**Попытка преобразовать null**
```bash
mihomo yq --null-input '.a.b | to_number'
```
Ожидается стандартный поток ошибок (статус выхода 1)
```text
Error: cannot convert node value [null] at path a.b of tag !!null to number
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)