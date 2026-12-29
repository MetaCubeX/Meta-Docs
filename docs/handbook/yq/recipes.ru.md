# Рецепты {: #recipes }
- [Найти соответствующие элементы](#find-matching-items) · [Обновить соответствующие элементы](#update-matching-items)
- [Обрезать дерево](#prune-a-tree) · [Работать внутри каждого элемента](#work-inside-each-item)
- [Сортировать по полю](#sort-by-a-field) · [Построить список без дубликатов](#build-a-distinct-list)
- [Форматировать массивы shell](#format-shell-arrays) · [Форматировать вложенные данные](#format-nested-data)
- [Объединить массивы по общему ключу](operators-aggregate.md#merge-arrays-by-a-shared-key) · [Объединить каждый документ](operators-update.md#merge-every-document)
### Найти соответствующие элементы {: #find-matching-items }
Выполните итерацию с помощью `.[]`. Условие внутри `select` видит по одному отображению за раз. Каждое совпадение проходит дальше со всеми своими полями.
```bash
mihomo yq '.[] | select(.name == "Foo")' - <<'YAML'
- name: Foo
  numBuckets: 0
- name: Bar
  numBuckets: 0
YAML
```
```yaml
name: Foo
numBuckets: 0
```
### Обновить соответствующие элементы {: #update-matching-items }
Круглые скобки удерживают всю выборку слева от `|=`. Внутри обновления `.` — это старое значение счётчика. Результат по-прежнему содержит несовпавший элемент.
```bash
mihomo yq '(.[] | select(.name == "Foo") | .numBuckets) |= . + 1' - <<'YAML'
- name: Foo
  numBuckets: 0
- name: Bar
  numBuckets: 0
YAML
```
```yaml
- name: Foo
  numBuckets: 1
- name: Bar
  numBuckets: 0
```
### Обрезать дерево {: #prune-a-tree }
Обойдите дерево, выберите родителей, содержащих любой из нужных ключей, затем соберите непустые дочерние элементы. Каждый дочерний элемент сохраняет исходный путь. Начиная с пустого отображения, `ireduce` и `setpath` восстанавливают только эти пути. Проверка на null сохраняет значения false.
```bash
mihomo yq '(
  .. | select(has("child1") or has("child2")) |
  (.child1, .child2) | select(. != null)
) as $child ireduce ({}; setpath($child | path; $child))' - <<'YAML'
parentA:
  - bob
parentB:
  child1: i am child1
  child3: hiya
parentC:
  childX: cool
  child2: me child2
YAML
```
```yaml
parentB:
  child1: i am child1
parentC:
  child2: me child2
```
### Работать внутри каждого элемента {: #work-inside-each-item }
Используйте `with`, чтобы сделать контекстом каждый элемент массива. Теперь `.name` и `.type` указывают на поля этого элемента. Добавьте другие обновления в блоке с помощью конвейера.
```bash
mihomo yq 'with(.myArray[]; .name = .name + " - " + .type)' - <<'YAML'
myArray:
  - name: Foo
    type: cat
  - name: Bar
    type: dog
YAML
```
```yaml
myArray:
  - name: Foo - cat
    type: cat
  - name: Bar - dog
    type: dog
```
### Сортировать по полю {: #sort-by-a-field }
Сортируйте относительно текущего значения массива, чтобы внешнее отображение сохранилось. Передайте `sort_by(.numBuckets)` через конвейер в `reverse` для порядка по убыванию.
```bash
mihomo yq '.myArray |= sort_by(.numBuckets)' - <<'YAML'
myArray:
  - name: Foo
    numBuckets: 1
  - name: Bar
    numBuckets: 0
YAML
```
```yaml
myArray:
  - name: Bar
    numBuckets: 0
  - name: Foo
    numBuckets: 1
```
### Построить список без дубликатов {: #build-a-distinct-list }
Соберите имена из совпадающих записей, разверните смесь списков и скалярных имён, отсортируйте, затем отбросьте дубликаты.
```bash
mihomo yq '[.[] | select(.type == "foo") | .names] | flatten | sort | unique' - <<'YAML'
- type: foo
  names:
    - Fred
    - Catherine
- type: bar
  names:
    - Zelda
- type: foo
  names: Fred
- type: foo
  names: Ava
YAML
```
```yaml
- Ava
- Catherine
- Fred
```
### Форматировать массивы shell {: #format-shell-arrays }
Для известных идентификаторов shell и непустых строковых значений примените `@sh` к каждой строке перед объединением элементов массива пробелами. Результат показывает синтаксис присваивания Bash. Ключи копируются дословно, поэтому проверьте их перед использованием вывода в сценарии.
```bash
mihomo yq '.[] | (
  (select(kind == "scalar") | key + "=" + (. | @sh)),
  (select(kind == "seq") | key + "=(" + (map(@sh) | join(" ")) + ")")
)' - <<'YAML'
var0: string0
var1: string1
fruit:
  - apple
  - banana
  - peach
YAML
```
```yaml
var0=string0
var1=string1
fruit=(apple banana peach)
```
### Форматировать вложенные данные {: #format-nested-data }
Объедините каждый путь символом подчёркивания. Пропускайте скалярные дочерние элементы массивов, поскольку их родитель уже выводит полное присваивание массива. Этот рецепт предполагает безопасные для shell имена ключей и массивы непустых строк. Для универсального представления в виде плоского списка используйте [переменные shell](formats.md#shell-variables).
```bash
mihomo yq '.. | (
  (select(kind == "scalar" and (parent | kind) != "seq") |
    (path | join("_")) + "=" + (. | @sh)),
  (select(kind == "seq") |
    (path | join("_")) + "=(" + (map(@sh) | join(" ")) + ")")
)' - <<'YAML'
simple: string0
simpleArray:
  - apple
  - banana
  - peach
deep:
  property: value
  array:
    - cat
YAML
```
```yaml
simple=string0
deep_property=value
simpleArray=(apple banana peach)
deep_array=(cat)
```