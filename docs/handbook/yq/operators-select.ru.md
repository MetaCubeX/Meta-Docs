# Выбор и проверка

### Выбор {: #select }
Оставляйте текущий узел, если проверка истинна. Сначала примените `.[]`, чтобы выбрать отдельных потомков. Квадратные скобки собирают оставшиеся узлы в новый массив. Чтобы сохранить окружающий документ при обновлении, заключите всю выборку в круглые скобки.

**Совпадение с концом строки**
```bash
mihomo yq '.[] | select(. == "*at")' - <<'YAML'
- cat
- goat
- dog
YAML
```
```yaml
cat
goat
```
**Совпадение с началом строки**
```bash
mihomo yq '.[] | select(. == "go*")' - <<'YAML'
- go-kart
- goat
- dog
YAML
```
```yaml
go-kart
goat
```
**Сопоставление подстроки с подстановочными знаками**
```bash
mihomo yq '.[] | select(. == "*go*")' - <<'YAML'
- ago
- go
- meow
- going
YAML
```
```yaml
ago
go
going
```
**Сопоставление регулярного выражения**
```bash
mihomo yq '.[] | select(test("[a-zA-Z]+_[0-9]$"))' - <<'YAML'
- this_0
- not_this
- nor_0_this
- thisTo_4
YAML
```
```yaml
this_0
thisTo_4
```
**Выбор значений отображения**
```bash
mihomo yq '.[] | select(. == "cat" or test("og$"))' - <<'YAML'
things: cat
bob: goat
horse: dog
YAML
```
```yaml
cat
dog
```
**Фильтрация ключей отображения**
```bash
mihomo yq 'with_entries(select(.key | test("ame$")))' - <<'YAML'
name: bob
legs: 2
game: poker
YAML
```
```yaml
name: bob
game: poker
```
**Обновление нескольких совпадающих значений**
```bash
mihomo yq '(.a.[] | select(. == "cat" or . == "goat")) |= "rabbit"' - <<'YAML'
a:
  things: cat
  bob: goat
  horse: dog
YAML
```
```yaml
a:
  things: rabbit
  bob: rabbit
  horse: dog
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Фильтрация {: #filter }
Возвращает массив совпадающих потомков, эквивалентно `map(select(test))`. Фильтрация отображения таким способом возвращает его совпадающие значения. Используйте `with_entries(select(.value …))`, чтобы сохранить ключи.

**Фильтрация элементов массива**
```bash
mihomo yq 'filter(. < 3)' - <<'YAML'
- 1
- 2
- 3
YAML
```
```yaml
- 1
- 2
```
**Фильтрация значений отображения**
```bash
mihomo yq 'filter(.things == "cool")' - <<'YAML'
c:
  things: cool
  frog: yes
d:
  things: hot
  frog: false
YAML
```
```yaml
- things: cool
  frog: yes
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Первый {: #first }
Возвращает первого потомка в порядке перебора, при необходимости ограничивая его прошедшими проверку. Для отображения результатом является значение. Отсутствие совпадения, пустая коллекция или скалярный вход не дают вывода.

**Поиск первого совпадающего элемента**
```bash
mihomo yq 'first(.a == "cat")' - <<'YAML'
- a: banana
- a: cat
- a: apple
YAML
```
```yaml
a: cat
```
**Сохранение только первого из нескольких совпадений**
```bash
mihomo yq 'first(.a == "cat")' - <<'YAML'
- a: banana
- a: cat
  b: firstCat
- a: apple
- a: cat
  b: secondCat
YAML
```
```yaml
a: cat
b: firstCat
```
**Проверка числового поля**
```bash
mihomo yq 'first(.a > 50)' - <<'YAML'
- a: 10
- a: 100
- a: 1
- a: 101
YAML
```
```yaml
a: 100
```
**Проверка логического поля**
```bash
mihomo yq 'first(.a == true)' - <<'YAML'
- a: false
- a: true
  b: firstTrue
- a: false
- a: true
  b: secondTrue
YAML
```
```yaml
a: true
b: firstTrue
```
**Пропуск значений null**
```bash
mihomo yq 'first(.a != null)' - <<'YAML'
- a: null
- a: cat
- a: apple
YAML
```
```yaml
a: cat
```
**Объединение условий**
```bash
mihomo yq 'first(.b > 4 and .b < 6)' - <<'YAML'
- a: dog
  b: 7
- a: cat
  b: 3
- a: apple
  b: 5
YAML
```
```yaml
a: apple
b: 5
```
**Поиск значений отображения**
```bash
mihomo yq 'first(.a == "cat")' - <<'YAML'
x:
  a: banana
y:
  a: cat
z:
  a: apple
YAML
```
```yaml
a: cat
```
**Проверка числа в значении отображения**
```bash
mihomo yq 'first(.a > 50)' - <<'YAML'
x:
  a: 10
y:
  a: 100
z:
  a: 101
YAML
```
```yaml
a: 100
```
**Поиск во вложенном массиве**
```bash
mihomo yq '.items | first(.a == "cat")' - <<'YAML'
items:
  - a: banana
  - a: cat
  - a: apple
YAML
```
```yaml
a: cat
```
**Поиск без совпадений**
```bash
mihomo yq 'first(.a == "dog")' - <<'YAML'
- a: banana
- a: cat
- a: apple
YAML
```
Нет вывода.

**Поиск в пустом массиве**
```bash
printf '%s\n' '[]' | mihomo yq 'first(.a == "cat")' -
```
Нет вывода.

**Поиск в скаляре**
```bash
printf '%s\n' 'hello' | mihomo yq 'first(. == "hello")' -
```
Нет вывода.

**Поиск в null**
```bash
printf '%s\n' 'null' | mihomo yq 'first(. == "hello")' -
```
Нет вывода.

**Сопоставление шаблона строки**
```bash
mihomo yq 'first(.a | test("^c"))' - <<'YAML'
- a: banana
- a: cat
- a: apple
YAML
```
```yaml
a: cat
```
**Проверка длины строки**
```bash
mihomo yq 'first(.a | length > 4)' - <<'YAML'
- a: hi
- a: hello
- a: world
YAML
```
```yaml
a: hello
```
**Поиск в массиве строк**
```bash
mihomo yq 'first(. == "cat")' - <<'YAML'
- banana
- cat
- apple
YAML
```
```yaml
cat
```
**Поиск в массиве чисел**
```bash
mihomo yq 'first(. > 50)' - <<'YAML'
- 10
- 100
- 1
YAML
```
```yaml
100
```
**Взятие первого значения без проверки**
```bash
mihomo yq 'first' - <<'YAML'
- 10
- 100
- 1
YAML
```
```yaml
10
```
**Взятие первого отображения без проверки**
```bash
mihomo yq 'first' - <<'YAML'
- a: 10
- a: 100
YAML
```
```yaml
a: 10
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Наличие {: #has }
Проверяет, содержит ли отображение ключ, а массив — индекс. Существующий ключ со значением null всё равно существует. Применяйте `has` к родителю интересующего поля.

**Проверка ключа отображения**
```bash
mihomo yq '.[] | has("a")' - <<'YAML'
- a: yes
- a: ~
- a:
- b: nope
YAML
```
```yaml
true
true
true
false
```
**Проверка вложенного ключа**
```bash
mihomo yq '.[] | select(.a.b | has("c"))' - <<'YAML'
- a:
    b:
      c: cat
- a:
    b:
      d: dog
YAML
```
```yaml
a:
  b:
    c: cat
```
**Проверка индекса массива**
```bash
mihomo yq '.[] | has(1)' - <<'YAML'
- []
- [1]
- [1, 2]
- [1, null]
- [1, 2, 3]

YAML
```
```yaml
false
false
true
true
true
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Содержание {: #contains }
Для строк используется поиск подстроки. Для отображений должны содержаться все запрошенные ключи и значения. Для массивов каждый запрошенный элемент должен содержаться в каком-то элементе. Вложение проверяется рекурсивно, поэтому `["cats"] | contains(["cat"])` истинно.

**Сопоставление каждой запрошенной подстроки в массиве**
```bash
mihomo yq 'contains(["baz", "bar"])' - <<'YAML'
- foobar
- foobaz
- blarp
YAML
```
```yaml
true
```
**Проверка точных элементов массива вычитанием**
Вычтите вход из запрошенного списка. Если остались целые строки, значит во входе отсутствует хотя бы один запрошенный элемент.
```bash
mihomo yq '["baz", "bar"] - . | length == 0' - <<'YAML'
- foobar
- foobaz
- blarp
YAML
```
```yaml
false
```
**Сопоставление отображения во вложенном массиве**
```bash
mihomo yq 'contains({"bar": [{"barp": 12}]})' - <<'YAML'
"foo": 12
"bar":
  - 1
  - 2
  - "barp": 12
    "blip": 13
YAML
```
```yaml
true
```
**Проверка отсутствующего вложенного значения**
```bash
mihomo yq 'contains({"foo": 12, "bar": [{"barp": 15}]})' - <<'YAML'
"foo": 12
"bar":
  - 1
  - 2
  - "barp": 12
    "blip": 13
YAML
```
```yaml
false
```
**Поиск подстроки**
```bash
printf '%s\n' 'foobar' | mihomo yq 'contains("bar")' -
```
```yaml
true
```
**Сопоставление всей строки**
```bash
printf '%s\n' 'meow' | mihomo yq 'contains("meow")' -
```
```yaml
true
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Равенство {: #equals }
Проверяет равенство или неравенство. При сравнении строк `*` справа соответствует последовательности символов. Два несуществующих поля сравниваются как равные, поскольку оба дают null. О регулярных выражениях см. [строки](operators-string.md#strings).

**Сопоставление шаблона строки**
```bash
mihomo yq '.[] | (. == "*at")' - <<'YAML'
- cat
- goat
- dog
YAML
```
```yaml
true
true
false
```
**Отклонение шаблона строки**
```bash
mihomo yq '.[] | (. != "*at")' - <<'YAML'
- cat
- goat
- dog
YAML
```
```yaml
false
false
true
```
**Проверка числового равенства**
```bash
mihomo yq '.[] | (. == 4)' - <<'YAML'
- 3
- 4
- 5
YAML
```
```yaml
false
true
false
```
**Проверка числового неравенства**
```bash
mihomo yq '.[] | (. != 4)' - <<'YAML'
- 3
- 4
- 5
YAML
```
```yaml
true
false
true
```
**Сравнение двух написаний null**
```bash
mihomo yq --null-input 'null == ~'
```
```yaml
true
```
**Сравнение отсутствующего поля со строкой**
```bash
printf '%s\n' 'a: frog' | mihomo yq 'select(.b != "thing")' -
```
```yaml
a: frog
```
**Сравнение двух отсутствующих полей**
```bash
printf '%s\n' 'a: frog' | mihomo yq 'select(.b == .c)' -
```
```yaml
a: frog
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Сравнение {: #compare }
Сравнивает числа, строки или значения даты и времени. Держите операнды сопоставимыми. Для числовых строк используйте `to_number`, для собственного формата даты — `with_dtf`.

**Сравнение чисел через `>`**
```bash
mihomo yq '.a > .b' - <<'YAML'
a: 5
b: 4
YAML
```
```yaml
true
```
**Сравнение равных чисел через `>=`**
```bash
mihomo yq '.a >= .b' - <<'YAML'
a: 5
b: 5
YAML
```
```yaml
true
```
**Сравнение строк**
```bash
mihomo yq '.a > .b' - <<'YAML'
a: zoo
b: apple
YAML
```
```yaml
true
```
**Сравнение меток времени**
```bash
mihomo yq '.a > .b' - <<'YAML'
a: 2021-01-01T03:10:00Z
b: 2020-01-01T03:10:00Z
YAML
```
```yaml
true
```
**Проверка двух null через `>`**
```bash
mihomo yq --null-input '.a > .b'
```
```yaml
false
```
**Проверка двух null через `>=`**
```bash
mihomo yq --null-input '.a >= .b'
```
```yaml
true
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Логические операции {: #boolean-operators }
Ложны только false и null. Ноль, пустая строка и строки `yes` и `no` истинны. Для массива логических значений используйте `any` или `all`, а `any_c(test)` или `all_c(test)` — для проверки каждого элемента. На пустом массиве `any` даёт ложь, а `all` — истину.

**Объединение альтернатив через `or`**
```bash
mihomo yq --null-input 'true or false'
```
```yaml
true
```
**Проверка тегов `yes` и `no`**
```bash
mihomo yq '.[] | tag' - <<'YAML'
- yes
- no
YAML
```
```yaml
!!str
!!str
```
**Требование обоих условий через `and`**
```bash
mihomo yq --null-input 'true and false'
```
```yaml
false
```
**Выбор любого совпадения**
```bash
mihomo yq '[.[] | select(.a == "cat" or .b == "dog")]' - <<'YAML'
- a: bird
  b: dog
- a: frog
  b: bird
- a: cat
  b: fly
YAML
```
```yaml
- a: bird
  b: dog
- a: cat
  b: fly
```
**Проверка, есть ли истинное значение**
```bash
mihomo yq 'any' - <<'YAML'
- false
- true
YAML
```
```yaml
true
```
**Применение `any` к пустому массиву**
```bash
printf '%s\n' '[]' | mihomo yq 'any' -
```
```yaml
false
```
**Проверка каждого элемента через `any_c`**
```bash
mihomo yq '.[] |= any_c(. == "awesome")' - <<'YAML'
a:
  - rad
  - awesome
b:
  - meh
  - whatever
YAML
```
```yaml
a: true
b: false
```
**Проверка, все ли значения истинны**
```bash
mihomo yq 'all' - <<'YAML'
- true
- true
YAML
```
```yaml
true
```
**Применение `all` к пустому массиву**
```bash
printf '%s\n' '[]' | mihomo yq 'all' -
```
```yaml
true
```
**Проверка каждого элемента через `all_c`**
```bash
mihomo yq '.[] |= all_c(tag == "!!str")' - <<'YAML'
a:
  - rad
  - awesome
b:
  - meh
  - 12
YAML
```
```yaml
a: true
b: false
```
**Отрицание true**
```bash
mihomo yq --null-input 'true | not'
```
```yaml
false
```
**Отрицание false**
```bash
mihomo yq --null-input 'false | not'
```
```yaml
true
```
**Отрицание строки**
```bash
mihomo yq --null-input '"cat" | not'
```
```yaml
false
```
**Отрицание пустой строки**
```bash
mihomo yq --null-input '"" | not'
```
```yaml
false
```
**Отрицание числа**
```bash
mihomo yq --null-input '1 | not'
```
```yaml
false
```
**Отрицание нуля**
```bash
mihomo yq --null-input '0 | not'
```
```yaml
false
```
**Отрицание null**
```bash
mihomo yq --null-input '~ | not'
```
```yaml
true
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Альтернатива {: #alternative }
Используйте правую часть как резерв для отсутствующего, null или ложного значения. Это может быть другое выражение, включая присваивание. Чтобы сохранить намеренное false, проверьте наличие через `has` или явно проверьте на null.

**Сохранение определённого значения**
```bash
printf '%s\n' 'a: bridge' | mihomo yq '.a // "hello"' -
```
```yaml
bridge
```
**Подстановка отсутствующего значения**
```bash
printf '%s\n' '{}' | mihomo yq '.a // "hello"' -
```
```yaml
hello
```
**Замена null**
```bash
printf '%s\n' 'a: ~' | mihomo yq '.a // "hello"' -
```
```yaml
hello
```
**Замена false**
```bash
printf '%s\n' 'a: false' | mihomo yq '.a // "hello"' -
```
```yaml
hello
```
**Вычисление резервного значения**
```bash
mihomo yq '.a // .b' - <<'YAML'
a: false
b: cat
YAML
```
```yaml
cat
```
**Увеличение существующего поля**
```bash
printf '%s\n' 'a: 1' | mihomo yq '(.a // (.a = 0)) += 1' -
```
```yaml
a: 2
```
**Инициализация и увеличение отсутствующего поля**
```bash
printf '%s\n' 'b: camel' | mihomo yq '(.a // (.a = 0)) += 1' -
```
```yaml
b: camel
a: 1
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Условия {: #conditionals }
Выбирайте ветвь для каждого результата условия. `elif` и `else` необязательны. Если нет подходящей ветви и нет `else`, исходный вход проходит дальше. Ветвь также может выбирать цель присваивания.

**Выбор между двумя значениями**
```bash
mihomo yq '.[] |= if . > 1 then "big" else "small" end' - <<'YAML'
- 1
- 2
- 3
YAML
```
```yaml
- small
- big
- big
```
**Добавление ветви `elif`**
```bash
mihomo yq '.[] | if . == 1 then "one" elif . == 2 then "two" else "many" end' - <<'YAML'
- 1
- 2
- 3
YAML
```
```yaml
one
two
many
```
**Пропуск резервной ветви**
```bash
mihomo yq '.[] |= if . == 2 then "two" end' - <<'YAML'
- 1
- 2
- 3
YAML
```
```yaml
- 1
- two
- 3
```
**Присваивание выбранной ветви**
```bash
mihomo yq '(if .enabled then .a else .b end) = 10' - <<'YAML'
enabled: true
a: 1
b: 2
YAML
```
```yaml
enabled: true
a: 10
b: 2
```
**Вычисление условия с несколькими результатами**
```bash
mihomo yq --null-input 'if true, false then "yes" else "no" end'
```
```yaml
yes
no
```
**Использование ключевых слов как имён полей**
```bash
mihomo yq 'if .if.then.else.end == 1 then "OK" else "OOPS" end' - <<'YAML'
if:
  then:
    else:
      end: 1
YAML
```
```yaml
OK
```
**Проверка отсутствующего поля**
```bash
printf '%s\n' 'a: 1' | mihomo yq 'if .b then "has b" else "no b" end' -
```
```yaml
no b
```
**Проверка значений null**
```bash
mihomo yq '.[] |= if . then "truthy" else "falsy" end' - <<'YAML'
a:
b: ~
c: null
d: Null
YAML
```
```yaml
a: falsy
b: falsy
c: falsy
d: falsy
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Ошибка {: #error }
Остановите вычисление с сообщением и кодом ошибки. Используйте `select(condition) or error("message")`, чтобы отвергнуть неожиданное значение. При необходимости включите в сообщение проблемный путь или значение.

**Проверка определённого значения**
```bash
printf '%s\n' 'a: hello' | mihomo yq 'select(.a == "howdy") or error(".a [" + .a + "] is not howdy!")' -
```
Ожидается стандартный поток ошибок (статус выхода 1)
```text
Error: .a [hello] is not howdy!
```
**Отклонение нечислового значения окружения**
```bash
numberOfCats="please" mihomo yq --null-input 'env(numberOfCats) | select(tag == "!!int") or error("numberOfCats is not a number :(")'
```
Ожидается стандартный поток ошибок (статус выхода 1)
```text
Error: numberOfCats is not a number :(
```
**Использование проверенного целого**
```bash
numberOfCats="3" mihomo yq '
  with(env(numberOfCats); select(tag == "!!int") or error("numberOfCats is not a number :(")) |
  .numPets = env(numberOfCats)
' - <<'YAML'
name: Bob
favouriteAnimal: cat
YAML
```
```yaml
name: Bob
favouriteAnimal: cat
numPets: 3
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Конвейер {: #pipe }
Передавайте результаты слева выражению справа. Конвейер может сузить выборку или связать изменения одного документа.

**Чтение значения через конвейер**
```bash
mihomo yq '.a | .b' - <<'YAML'
a:
  b: cat
YAML
```
```yaml
cat
```
**Цепочка обновлений**
```bash
mihomo yq '.a = "cat" | .b = "dog"' - <<'YAML'
a: cow
b: sheep
c: same
YAML
```
```yaml
a: cat
b: dog
c: same
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Объединение {: #union }
Вычислите несколько выражений над одним входом и верните их результаты вместе. Используйте `(.a, .b)` для нескольких целей обновления или `[.a, .b]` для создания массива.

**Объединение скаляров**
```bash
mihomo yq --null-input '1, true, "cat"'
```
```yaml
1
true
cat
```
**Объединение путей**
```bash
mihomo yq '.a, .c' - <<'YAML'
a: fieldA
b: fieldB
c: fieldC
YAML
```
```yaml
fieldA
fieldC
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)