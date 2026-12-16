# 操作符参考 {: #operator-reference }
### 遍历与读取 {: #traverse-and-read }
用点号和从零开始的索引沿着路径访问。负数索引从末尾计数。特殊字符、数字键或计算出的名称请用方括号包裹。`.[]` 会输出数组或映射的每个子节点。可选形式 `.[]?` 和 `.key?` 会在值不兼容时抑制错误。读取不存在的字段通常得到 null。带引号的键模式可包含 `*`。关于合并键优先级，见[锚点与别名](operators-advanced.md#anchors-and-aliases)。

**读取嵌套映射**
```bash
mihomo yq '.a' - <<'YAML'
a:
  b: apple
YAML
```
```yaml
b: apple
```
**遍历子节点**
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
**使用可选迭代**
```bash
printf '%s\n' 'cat' | mihomo yq '.[]?' -
```
无输出。

**读取带标点的键**
```bash
printf '%s\n' '"{}": frog' | mihomo yq '.["{}"]' -
```
```yaml
frog
```
**读取带标点的嵌套键**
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
**读取带空格的键**
```bash
printf '%s\n' '"red rabbit": frog' | mihomo yq '.["red rabbit"]' -
```
```yaml
frog
```
**计算键名**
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
**读取不存在的路径**
```bash
printf '%s\n' 'c: banana' | mihomo yq '.a.b' -
```
```yaml
null
```
**使用可选标识符**
```bash
mihomo yq '.a?' - <<'YAML'
- 1
- 2
- 3
YAML
```
无输出。

**用通配符匹配键**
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
**读取别名本身**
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
**遍历别名**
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
**通过别名读取字段**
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
**索引数组**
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
**索引嵌套数组**
```bash
printf '%s\n' '[[], [cat]]' | mihomo yq '.[1][0]' -
```
```yaml
cat
```
**读取数字映射键**
```bash
printf '%s\n' '2: cat' | mihomo yq '.[2]' -
```
```yaml
cat
```
**读取不存在的数字键**
```bash
printf '%s\n' 'a: b' | mihomo yq '.[0]' -
```
```yaml
null
```
**读取继承的字段**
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
**读取局部覆盖值**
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
**读取多个索引**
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
**以旧模式读取覆盖值**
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
**以旧模式读取合并列表**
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
**以旧模式遍历合并后的映射**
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
**以旧模式遍历合并列表**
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
**以修正后的优先级读取覆盖值**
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
**以修正后的优先级读取合并列表**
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
**以修正后的优先级遍历合并后的映射**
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
**以修正后的优先级遍历合并列表**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 递归下降 {: #recursive-descent }
两种形式都包含起始节点。`..` 遍历值，`...` 还会访问映射键。把任一形式与 `select` 配合可在任意深度搜索。递归不会跟随别名或展开合并键。如果需要访问继承来的值，请先使用 `explode(.)`。

**访问嵌套值**
```bash
printf '%s\n' 'a: frog' | mihomo yq '..' -
```
```yaml
a: frog
frog
```
**按键查找节点**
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
**按值查找节点**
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
**同时访问键和值**
```bash
printf '%s\n' 'a: frog' | mihomo yq '...' -
```
```yaml
a: frog
a
frog
```
**访问别名但不展开**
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
**遍历含合并键的映射**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 键 {: #keys }
`keys` 列出映射的键或数组的索引。`key` 访问当前节点的键，因此对它赋值可重命名条目。用 `...` 遍历时，`is_key` 可识别键节点。

**列出映射键**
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
**列出数组索引**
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
**读取数组索引**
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
**读取映射键**
```bash
printf '%s\n' 'a: thing' | mihomo yq '.a | key' -
```
```yaml
a
```
**在根处查找键**
```bash
printf '%s\n' '{}' | mihomo yq 'key' -
```
无输出。

**重命名映射键**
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
**读取键的注释**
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
**识别键节点**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 路径 {: #path }
路径是由映射键和数组索引组成的数组。`setpath(pathArray; value)` 会创建缺失的容器。`delpaths` 接受一个路径数组，即使只删除一条路径也是如此。如果键可能包含点号，请把路径保留为数组。

**读取映射路径**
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
**读取最后一个键**
```bash
mihomo yq '.a.b | path | .[-1]' - <<'YAML'
a:
  b: cat
YAML
```
```yaml
b
```
**读取数组路径**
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
**读取最后一个索引**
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
**返回带值的路径**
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
**设置路径**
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
**由路径构建映射**
```bash
mihomo yq --null-input 'setpath(["a", "b"]; "things")'
```
```yaml
a:
  b: things
```
**只保留选中的路径**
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
**设置数组元素**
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
**由路径创建数组**
```bash
mihomo yq --null-input 'setpath(["a", 0]; "things")'
```
```yaml
a:
  - things
```
**删除映射路径**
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
**删除数组路径**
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
**传入无效的路径列表**
```bash
mihomo yq 'delpaths(["a", 0])' - <<'YAML'
a:
  - cat
  - frog
YAML
```
预期会输出到标准错误（退出状态 1）。
```text
Error: DELPATHS: expected entry [0] to be a sequence, but its a !!str. Note that delpaths takes an array of path arrays, e.g. [["a", "b"]]
```
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 父节点与根节点 {: #parent-and-root }
`parent` 上移一层，`parent(2)` 上移两层。`parents` 按由近及远列出祖先。负数索引从根开始计数，因此 `parent(-1)` 选中根节点。在根处查找父节点没有结果。

**上移一层**
```bash
mihomo yq '.a.nested | parent' - <<'YAML'
a:
  nested: cat
YAML
```
```yaml
nested: cat
```
**查找匹配节点的父节点**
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
**通过父节点读取兄弟节点**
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
**列出祖先节点**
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
**用负索引选择根节点**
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
**直接选择根节点**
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
**上移两层**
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
**上移三层**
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
**从根开始索引祖先**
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
**在根处请求父节点**
```bash
printf '%s\n' '{}' | mihomo yq 'parent' -
```
无输出。
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 切片数组与字符串 {: #slice-arrays-and-strings }
起始端包含在内，结束端不包含。省略任一边界可延伸到该端。负数边界从末尾计数。对字符串切片按 Unicode 码点工作。

**切片数组**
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
**省略起始**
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
**省略结束**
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
**从末尾倒数**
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
**插入数组中间**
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
**切片字符串**
```bash
printf '%s\n' 'country: Australia' | mihomo yq '.country[0:5]' -
```
```yaml
Austr
```
**取字符串末尾**
```bash
printf '%s\n' 'country: Australia' | mihomo yq '.country[5:]' -
```
```yaml
alia
```
**取字符串开头**
```bash
printf '%s\n' 'country: Australia' | mihomo yq '.country[:5]' -
```
```yaml
Austr
```
**从字符串末尾倒数**
```bash
printf '%s\n' 'country: Australia' | mihomo yq '.country[-5:]' -
```
```yaml
ralia
```
**切片 Unicode 文本**
```bash
printf '%s\n' 'greeting: héllo' | mihomo yq '.greeting[1:3]' -
```
```yaml
él
```
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 长度 {: #length }
统计映射的条目数、序列的项数，或标量文本中的 UTF-8 字节数。null 的长度为零。对于非 ASCII 字符串，字节数可能不同于字符数。

**测量字符串长度**
```bash
printf '%s\n' 'a: cat' | mihomo yq '.a | length' -
```
```yaml
3
```
**测量 null 长度**
```bash
printf '%s\n' 'a: null' | mihomo yq '.a | length' -
```
```yaml
0
```
**统计映射条目数**
```bash
mihomo yq 'length' - <<'YAML'
a: cat
c: dog
YAML
```
```yaml
2
```
**统计数组元素数**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 种类 {: #kind }
检查节点的结构。常见结果是 `map`、`seq` 和 `scalar`。自定义 YAML 标签不会改变这一结构。标量类型请使用 [tag](operators-advanced.md#tag)。

**检查每个节点的结构**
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
**检查带自定义标签的节点**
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
**只为标量添加注释**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 行 {: #line }
读取原始的行号（从 1 开始）。用 `key | line` 获取键的位置。没有记录行号的构造节点返回零。

**查找值的行号**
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
**查找键的行号**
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
**读取第一行**
```bash
printf '%s\n' 'a: cat' | mihomo yq '.a | line' -
```
```yaml
1
```
**检查生成的节点**
```bash
mihomo yq --null-input '{"a": "new entry"} | line'
```
```yaml
0
```
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 列 {: #column }
读取原始的列号（从 1 开始）。键和值可能起始于不同的列。缺失的位置返回零。

**查找值的列号**
```bash
mihomo yq '.b | column' - <<'YAML'
a: cat
b: bob
YAML
```
```yaml
4
```
**查找键的列号**
```bash
mihomo yq '.b | key | column' - <<'YAML'
a: cat
b: bob
YAML
```
```yaml
1
```
**读取第一列**
```bash
printf '%s\n' 'a: cat' | mihomo yq '.a | key | column' -
```
```yaml
1
```
**检查生成的节点**
```bash
mihomo yq --null-input '{"a": "new entry"} | column'
```
```yaml
0
```
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)