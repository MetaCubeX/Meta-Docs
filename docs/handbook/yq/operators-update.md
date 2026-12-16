# 构造与更新

### 收集为数组 {: #collect-into-an-array }
把零个或多个结果收集到一个序列中。没有匹配的表达式会得到空序列。`[.items[]]` 中的方括号收集内部 `[]` 输出的各项。

**构造空数组**
```bash
mihomo yq --null-input '[]'
```
```yaml
[]
```
**收集一个值**
```bash
mihomo yq --null-input '["cat"]'
```
```yaml
- cat
```
**收集多个结果**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 创建映射 {: #create-a-map }
用字面量或计算出的键和值构造一个映射。计算出的键要加括号，如 `{(.name): .value}`。输出多个值的表达式可能产生多个映射。

**创建空映射**
```bash
mihomo yq --null-input '{}'
```
```yaml
{}
```
**包装已有映射**
```bash
printf '%s\n' 'name: Mike' | mihomo yq '{"wrap": .}' -
```
```yaml
wrap:
  name: Mike
```
**使用带多个值的计算键**
多个值可能让同一个键出现不止一次。当结果必须键唯一时，请用单个数组值，如 `{.name: [.pets[]]}`。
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
**跨文档构造映射**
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
**无输入创建映射**
```bash
mihomo yq --null-input '{"wrap": "frog"}'
```
```yaml
wrap: frog
```
**创建多个嵌套映射**
```bash
mihomo yq --null-input '(.a.b = "foo") | (.d.e = "bar")'
```
```yaml
a:
  b: foo
d:
  e: bar
```
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 赋值与更新 {: #assign-and-update }
普通赋值在输入上下文中求值替换值。相对赋值在每个选中的目标上求值。可以沿目标路径创建缺失的容器。目标上的自定义标签通常会被保留。用 `=c` 可采用替换值的标签。

**创建嵌套文档**
```bash
mihomo yq --null-input '.a.b = "cat" | .x = "frog"'
```
```yaml
a:
  b: cat
x: frog
```
**用子节点替换节点**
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
**将每个数组元素翻倍**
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
**从另一个文件复制值**
保存为 `sample.yml`。
```yaml
a: apples
```
保存为 `another.yml`。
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
**复制兄弟节点的值**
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
**更新多个路径**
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
**赋值字符串**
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
**使用相对赋值**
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
**更新嵌套选择**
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
**替换选中的数组元素**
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
**创建缺失的映射**
```bash
printf '%s\n' '{}' | mihomo yq '.a.b |= "bogs"' -
```
```yaml
a:
  b: bogs
```
**替换值时保留锚点**
```bash
printf '%s\n' 'a: &cool cat' | mihomo yq '.a = "dog"' -
```
```yaml
a: &cool dog
```
**创建缺失的映射和数组**
```bash
printf '%s\n' '{}' | mihomo yq '.a.b.[0] |= "bogs"' -
```
```yaml
a:
  b:
    - bogs
```
**保留目标的自定义标签**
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
**替换目标的自定义标签**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 在…中处理 {: #with }
对每个选中的节点执行一组更新，并返回包含它的整个文档。这样可把长路径集中到一处，并让兄弟字段在每次更新中都可用。

**更新值及其样式**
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
**编辑多个嵌套属性**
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
**相对每一项更新数组元素**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 删除 {: #delete }
删除选中的映射条目或数组元素，并返回包含它的整个文档。未匹配的选择保持输入不变。当路径已存为数组时，请使用 [delpaths](operators-traverse.md#path)。

**删除映射条目**
```bash
mihomo yq 'del(.b)' - <<'YAML'
a: cat
b: dog
YAML
```
```yaml
a: cat
```
**删除嵌套字段**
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
**删除数组元素**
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
**删除嵌套数组元素**
```bash
mihomo yq 'del(.[0].a)' - <<'YAML'
- a: cat
  b: dog
YAML
```
```yaml
- b: dog
```
**保持未匹配的条目不变**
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
**删除匹配的条目**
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
**递归删除匹配的键**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 选取 {: #pick }
只保留请求的映射键或数组索引。请在一个数组中按所需的结果顺序提供键或索引。

**选择映射键**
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
**把一个键放在首位并保留其余**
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
**选择数组索引**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 省略 {: #omit }
移除一组映射键或数组索引。当要投影一个值、只排除少数几个字段时，这很有用。

**省略映射键**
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
**省略数组索引**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 条目 {: #entries }
`to_entries` 生成一个由 `key` 和 `value` 对组成的数组。`from_entries` 构建映射，即使键是数字也可以。`with_entries(expression)` 转换这些对并重建映射。可用它重命名、排序或过滤键。

**列出映射的条目**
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
**列出带索引的数组条目**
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
**列出 null 的条目**
```bash
printf '%s\n' 'null' | mihomo yq 'to_entries' -
```
无输出。

**由条目重建映射**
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
**构建带数字键的映射**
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
**重命名键**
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
**递归重命名键**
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
**按降序排序映射键**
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
**按值过滤条目**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 数组转映射 {: #array-to-map }
把每个数组索引用作数字映射键。null 元素会被跳过，因此结果键可能有空洞。

**保留非空项的原始索引**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 映射 {: #map }
`map(expression)` 对每个子节点求值表达式，并把结果收集到数组中。用 `map_values(expression)` 可保留映射键。不产生结果的值可能移除其条目。

**转换每个数组元素**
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
**转换每个映射值**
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
**映射时移除条目**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 归约 {: #reduce }
把一串结果折叠成单个值。`ireduce` 操作符位于变量绑定和括号块之间。每次迭代中 `.` 是累加器，`$item` 是下一个输入。求和从 `0` 开始，构建映射从 `{}` 开始，构建数组从 `[]` 开始。当输入来自不同文档时请用 `eval-all`。

**数字求和**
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
#### 合并每个文档 {: #merge-every-document }
`eval-all` 使所有文档都可用于同一次归约。后面的映射为重叠字段提供值。
保存为 `sample.yml`。
```yaml
a: cat
```
保存为 `another.yml`。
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
**按字段索引数组**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 展平 {: #flatten }
移除数组的嵌套层级。可选的 depth 限制移除多少层数组。数组中的映射会被保留。

**移除所有嵌套数组层**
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
**移除一层**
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
**展平空数组**
```bash
printf '%s\n' '- []' | mihomo yq 'flatten' -
```
```yaml
[]
```
**保持映射完整**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 分组 {: #group-by }
把数组划分为若干数组，每组包含共享某个计算键的项。缺少分组字段的项可能一起出现在 null 组中。

**按字段分组**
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
**按缺失或 null 键分组**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 转置 {: #pivot }
把数组的行转置为列，或把映射的行变成列数组的映射。缺失的单元格用 null 表示。

**转置数组**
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
**转置不同长度的行**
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
**把映射变成列**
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
**处理缺失字段**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 排序 {: #sort }
按标量值或一个或多个字段排序。排序键相等的项保持其相对顺序。对映射，可按值排序或在表达式中使用 `key`。把排序结果通过管道传给 `reverse` 可得降序。

**按字符串字段排序**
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
**按多个字段排序**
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
**按降序排序**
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
**排序嵌套数组**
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
**按第一个键排序映射**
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
**按值排序映射**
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
**按键排序映射**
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
**保持相等键的顺序**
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
**按数字排序**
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
**按自定义日期字段排序**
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
**排序混合值并将 null 置前**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 排序键 {: #sort-keys }
按映射键的字符串值排序。用 `sort_keys(..)` 可访问嵌套映射而不重排数组。排序可能把别名移到其锚点之前。若输出需要独立使用，请在排序前展开别名。

**排序单个映射的键**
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
**递归排序键**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 反转 {: #reverse }
返回顺序颠倒的数组。与 `sort_by` 结合可把最大或最新的值显示在前面。

**反转数组**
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
**按字符串字段降序排序**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)