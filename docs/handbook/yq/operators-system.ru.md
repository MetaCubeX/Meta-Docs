# Система и переменные

### Переменные окружения {: #environment-variables }
`env(NAME)` разбирает значение окружения как YAML. `strenv(NAME)` сохраняет его как строку, включая ведущие нули и текст, похожий на логическое значение. `envsubst` раскрывает ссылки в стиле shell внутри строки. Заключайте выражение в кавычки, чтобы shell не раскрыл ссылки первым.
Необязательные параметры `envsubst` можно комбинировать.

| Параметр | Поведение |
| --- | --- |
| `nu` | Сообщать о неустановленных переменных, если не задано значение по умолчанию. |
| `ne` | Сообщать о переменных, установленных в пустую строку. |
| `ff` | Останавливаться на первой ошибке. По умолчанию собираются все ошибки. |

Используйте `${NAME-default}`, чтобы подставить значение, если `NAME` не задана. В примерах предполагается, что `myenvnonexisting`, `notThere` и `alsoNotThere` не заданы. Чтобы заменить переменные во всех строковых значениях документа, примените относительное обновление к подходящим узлам.
```bash
mihomo yq '(.. | select(tag == "!!str")) |= envsubst(nu,ne)' config.yml
```
**Чтение строки**
```bash
myenv="cat meow" mihomo yq --null-input '.a = env(myenv)'
```
```yaml
a: cat meow
```
**Чтение логического значения**
```bash
myenv="true" mihomo yq --null-input '.a = env(myenv)'
```
```yaml
a: true
```
**Чтение числа**
```bash
myenv="12" mihomo yq --null-input '.a = env(myenv)'
```
```yaml
a: 12
```
**Чтение отображения YAML**
```bash
myenv="{b: fish}" mihomo yq --null-input '.a = env(myenv)'
```
```yaml
a: {b: fish}
```
**Сохранение логического текста как строки**
```bash
myenv="true" mihomo yq --null-input '.a = strenv(myenv)'
```
```yaml
a: "true"
```
**Сохранение числового текста как строки**
```bash
myenv="12" mihomo yq --null-input '.a = strenv(myenv)'
```
```yaml
a: "12"
```
**Обновление доверенного пути из окружения**
```bash
pathEnv=".a.b[0].name" valueEnv="moo" mihomo yq 'eval(strenv(pathEnv)) = strenv(valueEnv)' - <<'YAML'
a:
  b:
    - name: dog
    - name: cat
YAML
```
```yaml
a:
  b:
    - name: moo
    - name: cat
```
**Чтение поля по имени**
```bash
myenv="cat" mihomo yq '.[env(myenv)]' - <<'YAML'
cat: meow
dog: woof
YAML
```
```yaml
meow
```
**Раскрытие переменной в тексте**
```bash
myenv="cat" mihomo yq --null-input '"the ${myenv} meows" | envsubst'
```
```yaml
the cat meows
```
**Раскрытие неустановленной переменной**
```bash
mihomo yq --null-input '"the ${myenvnonexisting} meows" | envsubst'
```
```yaml
the  meows
```
**Отклонение неустановленной переменной через `nu`**
```bash
mihomo yq --null-input '"the ${myenvnonexisting} meows" | envsubst(nu)'
```
Ожидается стандартный поток ошибок (статус выхода 1)
```text
Error: variable ${myenvnonexisting} not set
```
**Разрешение неустановленной переменной через `ne`**
```bash
mihomo yq --null-input '"the ${myenvnonexisting} meows" | envsubst(ne)'
```
```yaml
the  meows
```
**Отклонение пустой строки через `ne`**
```bash
myenv="" mihomo yq --null-input '"the ${myenv} meows" | envsubst(ne)'
```
Ожидается стандартный поток ошибок (статус выхода 1)
```text
Error: variable ${myenv} set but empty
```
**Подстановка значения по умолчанию для неустановленной переменной**
```bash
mihomo yq --null-input '"the ${myenvnonexisting-dog} meows" | envsubst'
```
```yaml
the dog meows
```
**Использование значения по умолчанию с `nu`**
```bash
mihomo yq --null-input '"the ${myenvnonexisting-dog} meows" | envsubst(nu)'
```
```yaml
the dog meows
```
**Применение `ne` к установленной, но пустой переменной**
```bash
myEmptyEnv="" mihomo yq --null-input '"the ${myEmptyEnv-dog} meows" | envsubst(ne)'
```
Ожидается стандартный поток ошибок (статус выхода 1)
```text
Error: variable ${myEmptyEnv} set but empty
```
**Замена внутри документа**
```bash
printf '%s\n' 'v: ${myenv}' | myenv="cat meow" mihomo yq '.v |= envsubst' -
```
```yaml
v: cat meow
```
**Сбор всех ошибок замены**
```bash
mihomo yq --null-input '"the ${notThere} ${alsoNotThere}" | envsubst(nu)'
```
Ожидается стандартный поток ошибок (статус выхода 1)
```text
Error: variable ${notThere} not set
variable ${alsoNotThere} not set
```
**Остановка на первой ошибке замены**
```bash
mihomo yq --null-input '"the ${notThere} ${alsoNotThere}" | envsubst(nu,ff)'
```
Ожидается стандартный поток ошибок (статус выхода 1)
```text
Error: variable ${notThere} not set
```
**Отключение `env`**
```bash
mihomo yq --security-disable-env-ops --null-input 'env(MYENV)'
```
Ожидается стандартный поток ошибок (статус выхода 1)
```text
Error: env operations have been disabled
```
**Отключение `strenv`**
```bash
mihomo yq --security-disable-env-ops --null-input 'strenv(MYENV)'
```
Ожидается стандартный поток ошибок (статус выхода 1)
```text
Error: env operations have been disabled
```
**Отключение `envsubst`**
```bash
mihomo yq --security-disable-env-ops --null-input '"value: ${MYENV}" | envsubst'
```
Ожидается стандартный поток ошибок (статус выхода 1)
```text
Error: env operations have been disabled
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Переменные {: #variables }
Свяжите значение с помощью `as`, оставив вход доступным для следующего выражения. Для ссылки на узел, который нужно обновлять несколько раз, используйте `ref`. Одинарные кавычки shell сохраняют `$name` в неизменном виде.

**Связывание одного значения**
```bash
printf '%s\n' 'a: cat' | mihomo yq '.a as $foo | $foo' -
```
```yaml
cat
```
**Связывание нескольких значений**
```bash
mihomo yq '.[] as $foo | $foo' - <<'YAML'
- cat
- dog
YAML
```
```yaml
cat
dog
```
**Использование переменной для поиска**
```bash
mihomo yq '.realnames as $names | .posts[] | {"title":.title, "author": $names[.author]}' - <<'YAML'
"posts":
  - "title": First post
    "author": anon
  - "title": A well-written article
    "author": person1
"realnames":
  "anon": Anonymous Coward
  "person1": Person McPherson
YAML
```
```yaml
title: First post
author: Anonymous Coward
title: A well-written article
author: Person McPherson
```
**Обмен двух значений**
```bash
mihomo yq '.a as $x  | .b as $y | .b = $x | .a = $y' - <<'YAML'
a: a_value
b: b_value
YAML
```
```yaml
a: b_value
b: a_value
```
**Многократное обращение к одному пути**
```bash
mihomo yq '.a.b ref $x | $x = "new" | $x style="double"' - <<'YAML'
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
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Вычисление выражения {: #evaluate-an-expression }
Разберите строку как выражение mihomo yq и вычислите её в текущем контексте. Этот оператор отличается от [команды eval](commands.md#evaluate). Вычисляйте только доверенные выражения. Для динамического имени поля используйте `.[strenv(KEY)]`.

**Вычисление пути, хранящегося в поле**
```bash
mihomo yq 'eval(.pathExp)' - <<'YAML'
pathExp: .a.b[] | select(.name == "cat")
a:
  b:
    - name: dog
    - name: cat
YAML
```
```yaml
name: cat
```
**Обновление пути из окружения**
```bash
pathEnv=".a.b[0].name" valueEnv="moo" mihomo yq 'eval(strenv(pathEnv)) = strenv(valueEnv)' - <<'YAML'
a:
  b:
    - name: dog
    - name: cat
YAML
```
```yaml
a:
  b:
    - name: moo
    - name: cat
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Загрузка {: #load }
`load(path)` читает YAML. Для нескольких документов он возвращает последовательность. `load_str` (также `strload`) читает файл как текст, включая конечные переводы строк. `load_base64` декодирует текст Base64. Относительные пути начинаются в рабочем каталоге. Проверяйте пути из входных данных перед разрешением доступа к файлам.
Подготовьте два входных файла в пустом рабочем каталоге. В первом файле нет конечного перевода строки, что влияет на стиль блока в примере `load_str`.
```bash
printf '%s' 'a: apple is included
b: cool.' > thing.yml
printf '%s' 'bXkgc2VjcmV0IGNoaWxsaSByZWNpcGUgaXMuLi4u' > base64.txt
```
**Загрузка документа из поля, задающего файл**
```bash
printf '%s\n' 'myFile: thing.yml' | mihomo yq 'load(.myFile)' -
```
```yaml
a: apple is included
b: cool.
```
**Замена одной ссылки**
```bash
mihomo yq '.something |= load("./" + .file)' - <<'YAML'
something:
  file: thing.yml
YAML
```
```yaml
something:
  a: apple is included
  b: cool.
```
**Рекурсивная замена ссылок**
```bash
mihomo yq '(.. | select(has("file"))) |= load("./" + .file)' - <<'YAML'
something:
  file: thing.yml
over:
  here:
    - file: thing.yml
YAML
```
```yaml
something:
  a: apple is included
  b: cool.
over:
  here:
    - a: apple is included
      b: cool.
```
**Загрузка содержимого как строки**
```bash
mihomo yq '.something |= load_str("./" + .file)' - <<'YAML'
something:
  file: thing.yml
YAML
```
```yaml
something: |-
  a: apple is included
  b: cool.
```
**Декодирование файла Base64**
```bash
printf '%s\n' 'cool: things' | mihomo yq '.more_stuff = load_base64("base64.txt")' -
```
```yaml
cool: things
more_stuff: my secret chilli recipe is....
```
**Отключение `load`**
```bash
mihomo yq --security-disable-file-ops --null-input 'load("thing.yml")'
```
Ожидается стандартный поток ошибок (статус выхода 1)
```text
Error: file operations have been disabled
```
**Отключение `load_str`**
```bash
mihomo yq --security-disable-file-ops --null-input 'load_str("thing.yml")'
```
Ожидается стандартный поток ошибок (статус выхода 1)
```text
Error: file operations have been disabled
```
**Отключение `load_base64`**
```bash
mihomo yq --security-disable-file-ops --null-input 'load_base64("base64.txt")'
```
Ожидается стандартный поток ошибок (статус выхода 1)
```text
Error: file operations have been disabled
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Система {: #system }
Внешние команды отключены по умолчанию. С `--security-enable-system-operator` исполняемый файл запускается напрямую, по одному разу на узел. Узел передаётся в стандартный ввод как сериализованный YAML. Стандартный вывод становится строкой, у которой удалён один конечный перевод строки. Неудачная команда вызывает ошибку.
Второй аргумент необязателен. Передайте скаляр как один аргумент или массив ненулевых скаляров как несколько аргументов. shell не запускается автоматически. Включённая программа может обращаться к файлам и переменным окружения независимо от ограничений на операторы mihomo yq.

**Запуск доверенного исполняемого файла на хосте Unix**
Эти примеры требуют наличия указанных исполняемых файлов в `PATH` хоста. Они выводят соответственно `hello` и `hello world`.
```bash
mihomo yq -n --security-enable-system-operator 'system("echo"; "hello")'
mihomo yq -n --security-enable-system-operator 'system("echo"; ["hello", "world"])'
```
**Попытка запустить команду с правами по умолчанию**
```bash
printf '%s\n' 'country: Australia' | mihomo yq '.country = system("echo"; "test")' -
```
Ожидается стандартный поток ошибок (статус выхода 1)
```text
Error: system operations are disabled, use --security-enable-system-operator to enable
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Индекс документа {: #document-index }
Выберите документ с индексом с нуля внутри файла. Новый файл начинается с нуля. Чтобы обновить один документ, сохранив остальные, используйте `(select(di == 1) | .field) = "new"`.

**Чтение индекса документа**
```bash
mihomo yq '.a | document_index' - <<'YAML'
a: cat
---
a: frog
YAML
```
```yaml
0
---
1
```
**Чтение индекса через `di`**
```bash
mihomo yq '.a | di' - <<'YAML'
a: cat
---
a: frog
YAML
```
```yaml
0
---
1
```
**Фильтрация по индексу документа**
```bash
mihomo yq 'select(document_index == 1)' - <<'YAML'
a: cat
---
a: frog
YAML
```
```yaml
a: frog
```
**Фильтрация через `di`**
```bash
mihomo yq 'select(di == 1)' - <<'YAML'
a: cat
---
a: frog
YAML
```
```yaml
a: frog
```
**Включение индекса документа в каждое совпадение**
```bash
mihomo yq '.a | ({"match": ., "doc": document_index})' - <<'YAML'
a: cat
---
a: frog
YAML
```
```yaml
match: cat
doc: 0
---
match: frog
doc: 1
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)
### Операторы файлов {: #file-operators }
Прочитайте имя исходного файла или его индекс с нуля в списке аргументов. `fileIndex` и `fi` — псевдонимы `file_index`. Для операций, охватывающих несколько файлов, используйте [вычисление всех](commands.md#evaluate-all).

**Чтение имени файла**
Сохраните как `sample.yml`.
```yaml
a: cat
```
```bash
mihomo yq 'filename' sample.yml
```
```yaml
sample.yml
```
**Чтение индекса файла**
Сохраните как `sample.yml`.
```yaml
a: cat
```
```bash
mihomo yq 'file_index' sample.yml
```
```yaml
0
```
**Различение двух файлов**
Сохраните как `sample.yml`.
```yaml
a: cat
```
Сохраните как `another.yml`.
```yaml
a: cat
```
```bash
mihomo yq eval-all 'file_index' sample.yml another.yml
```
```yaml
0
1
```
**Использование краткой формы `fi`**
Сохраните как `sample.yml`.
```yaml
a: cat
```
```bash
mihomo yq 'fi' sample.yml
```
```yaml
0
```
[Указатель операторов](operator-index.md#operator-index) · [Содержание](index.md#contents)