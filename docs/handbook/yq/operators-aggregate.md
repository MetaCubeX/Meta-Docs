# 聚合计算

### 打乱 {: #shuffle }
随机化数组的顺序。每次运行的结果都不同。该随机生成器不适用于密码学用途。

**打乱数组**
```bash
mihomo yq 'shuffle' - <<'YAML'
- 1
- 2
- 3
- 4
- 5
YAML
```
一种可能的结果
```yaml
- 5
- 2
- 4
- 1
- 3
```
**打乱嵌套数组**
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
一种可能的结果
```yaml
cool:
  - 5
  - 2
  - 4
  - 1
  - 3
```
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 唯一 {: #unique }
按输入顺序保留每个不同值的首次出现。用 `unique_by(.name)` 可只比较一个字段。null 的不同写法可能在 `unique` 后仍然存在。要在 null 数组中把它们视为相同，请比较它们的标签。

**移除重复标量**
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
**比较 null 的不同写法**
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
**按标签分组 null**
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
**移除重复映射**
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
**为每个字段值保留第一个映射**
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
**移除重复数组**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 最小值 {: #minimum }
返回数组中最小的元素。空数组不产生结果。

**查找最小整数**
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
**查找最小字符串**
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
**求空数组的最小值**
```bash
printf '%s\n' '[]' | mihomo yq 'min' -
```
无输出。
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 最大值 {: #maximum }
返回数组中最大的元素。空数组不产生结果。

**查找最大整数**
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
**查找最大字符串**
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
**求空数组的最大值**
```bash
printf '%s\n' '[]' | mihomo yq 'max' -
```
无输出。
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 加 {: #add }
把数字相加、连接字符串或数组、向数组追加一项、为时间戳加上时长，或按一层深度合并映射。对于嵌套映射见[乘与合并](#multiply-and-merge)。用 `+=` 把结果赋回路径。

**连接两个数组**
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
**扩展已有数组**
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
**向数组添加 null**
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
**追加一个元素**
```bash
mihomo yq '.a += "cat"' - <<'YAML'
a: ['dog']
YAML
```
```yaml
a: ['dog', 'cat']
```
**前置一个元素**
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
**追加映射**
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
**追加到多个嵌套数组**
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
**连接字符串**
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
**加浮点数**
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
**整数相加**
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
**递增每个值**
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
**加上时长**
```bash
printf '%s\n' 'a: 2021-01-01T00:00:00Z' | mihomo yq '.a += "3h10m"' -
```
```yaml
a: 2021-01-01T03:10:00Z
```
**按自定义时间格式加上时长**
```bash
mihomo yq 'with_dtf("Monday, 02-Jan-06 at 3:04PM MST", .a += "3h1m")' - <<'YAML'
a: Saturday, 15-Dec-01 at 2:59AM GMT
YAML
```
```yaml
a: Saturday, 15-Dec-01 at 6:00AM GMT
```
**向 null 加值**
```bash
mihomo yq --null-input 'null + "cat"'
```
```yaml
cat
```
**按一层深度合并映射**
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
**连接带标签的字符串**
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
**带标签的数字相加**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 减 {: #subtract }
数字相减或时长相减。对两个数组，移除左侧中出现在右侧的项。比较也能处理嵌套数组和映射。

**数组相减**
```bash
mihomo yq --null-input '[1,2] - [2,3]'
```
```yaml
- 1
```
**移除嵌套数组**
```bash
mihomo yq --null-input '[[1], 1, 2] - [[1], 3]'
```
```yaml
- 1
- 2
```
**移除嵌套映射**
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
**浮点数相减**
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
**整数相减**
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
**数字递减**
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
**减去时长**
```bash
printf '%s\n' 'a: 2021-01-01T03:10:00Z' | mihomo yq '.a -= "3h10m"' -
```
```yaml
a: 2021-01-01T00:00:00Z
```
**按自定义格式减去时长**
```bash
mihomo yq 'with_dtf("Monday, 02-Jan-06 at 3:04PM MST", .a -= "3h1m")' - <<'YAML'
a: Saturday, 15-Dec-01 at 6:00AM GMT
YAML
```
```yaml
a: Saturday, 15-Dec-01 at 2:59AM GMT
```
**带标签的数字相减**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 乘与合并 {: #multiply-and-merge }
数字相乘，或把字符串重复整数次。对映射，递归合并匹配的键。默认情况下右侧数组替换左侧。`.a * .b` 返回合并后的值。用 `.a *= .b` 返回更新了 `.a` 的完整文档。
把后缀直接写在 `*` 之后。例如 `*?+` 只在已有字段处追加数组值。

| 后缀 | 作用 |
| --- | --- |
| `+` | 追加数组。 |
| `d` | 按位置合并数组元素。 |
| `?` | 只更新左侧已有的字段。 |
| `n` | 只添加左侧没有的字段。 |
| `c` | 用传入的标签替换自定义标签。 |

对于两个文件，也可以使用 `mihomo yq '. *= load("local.yml")' base.yml`。对于同一项可能出现在不同位置的数组，见[按共享键合并数组](#merge-arrays-by-a-shared-key)。

**整数相乘**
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
**重复字符串字段**
```bash
printf '%s\n' 'b: banana' | mihomo yq '.b * 4' -
```
```yaml
bananabananabananabanana
```
**乘数在前重复字符串**
```bash
printf '%s\n' 'b: banana' | mihomo yq '4 * .b' -
```
```yaml
bananabananabananabanana
```
**按字段值重复字面字符串**
```bash
printf '%s\n' 'n: 4' | mihomo yq '"banana" * .n' -
```
```yaml
bananabananabananabanana
```
**用字段作为乘数**
```bash
printf '%s\n' 'n: 4' | mihomo yq '.n * "banana"' -
```
```yaml
bananabananabananabanana
```
**只返回合并后的映射**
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
**保留父映射**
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
**保留左侧映射的样式**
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
**替换数组**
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
**只更新已有字段**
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
**只添加新字段**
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
**追加数组**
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
**只在已有字段追加数组**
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
**按位置合并数组**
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
#### 按共享键合并数组 {: #merge-arrays-by-a-shared-key }
两个数组都用 `.a` 作为标识符。先把它们合并，把每一项变成以其标识符为键的单条目映射。用 `*` 折叠这些映射，使传入的项只更改它提供的字段。把值收集回数组，并写回第一个文档中的原路径。
三个环境变量都是表达式。请为 `idPath`、`originalPath` 和 `otherPath` 使用可信路径。此技巧改编自 [Kev 的合并示例](https://stackoverflow.com/a/70109529/1168223)。
保存为 `sample.yml`。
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
保存为 `another.yml`。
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
**把值包装到新键下**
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
**合并含别名的值**
提取的片段可能包含锚点位于输入别处的别名。如果结果要单独使用，请在提取前对源应用 `explode(.)`。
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
**复制锚点名称**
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
**合并含合并键的映射**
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
**带标签的数字相乘**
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
**合并带标签的映射**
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
**替换自定义标签**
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
**null 与映射合并**
```bash
mihomo yq --null-input 'null * {"some": "thing"}'
```
```yaml
some: thing
```
**映射与 null 合并**
```bash
mihomo yq --null-input '{"some": "thing"} * null'
```
```yaml
some: thing
```
**null 与数组合并**
```bash
mihomo yq --null-input 'null * ["some"]'
```
```yaml
- some
```
**数组与 null 合并**
```bash
mihomo yq --null-input '["some"] * null'
```
```yaml
- some
```
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 除 {: #divide }
数字相除，或按字符串分隔符切分字符串。除以零可能产生无穷大。在输出 JSON 结果前请检查除数。

**切分字符串**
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
**数字相除**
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
**除以零**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 取模 {: #modulo }
计算数值余数。整数操作数除以零的整数除数会报错。浮点余数除以零可能得到 `NaN`。

**计算整数余数**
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
**计算浮点余数**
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
**整数使用零除数**
```bash
mihomo yq '.a = .a % .b' - <<'YAML'
a: 1
b: 0
YAML
```
预期标准错误（退出状态 1）
```text
Error: cannot modulo by 0
```
**浮点运算使用零除数**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 转数字 {: #to-number }
把数字字符串转换为数字。已有的数字原样通过。无法转换的值（如 null）会报错并指出其路径。

**解析数字字符串**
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
**保留已有数字**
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
**尝试转换 null**
```bash
mihomo yq --null-input '.a.b | to_number'
```
预期标准错误（退出状态 1）
```text
Error: cannot convert node value [null] at path a.b of tag !!null to number
```
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)