# 文档与元数据

### 拆分为文档 {: #split-into-documents }
让每个结果在输出流中拥有自己的文档边界。要为每个数组项输出一个 YAML 文档，请先用 `.[]` 迭代。关于分隔符控制，见[输出格式](formats.md#output-formatting)。

**拆分空输入**
```bash
mihomo yq --null-input 'split_doc'
```
无输出。

**为每个数组项输出一个文档**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 锚点与别名 {: #anchors-and-aliases }
读取或设置 YAML 锚点名称或别名，不带开头的 `&` 或 `*`。`explode(path)` 用别名的值替换别名，并移除选中路径下的锚点。在提取片段前使用 `explode(.)`，否则该片段会引用其外部的锚点。
YAML 1.1 的合并键 `<<` 仍被广泛使用。mihomo 集成的 mihomo yq 保留普通的 `<<:` 以及显式标注的 `!!merge` 标签。有两种模式会影响遍历和展开。
- `--yaml-fix-merge-anchor-to-spec=false` 选择默认的旧行为。后面的合并键可以覆盖局部字段。
- `--yaml-fix-merge-anchor-to-spec=true` 让局部字段优先。对于合并映射的列表，前面的映射优先于后面的。此模式还处理内联合并映射。
在[遍历与读取](operators-traverse.md#traverse-and-read)中比较同一输入在两种设置下的结果。

**合并一个映射**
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
**读取锚点名称**
```bash
printf '%s\n' 'a: &billyBob cat' | mihomo yq '.a | anchor' -
```
```yaml
billyBob
```
**设置锚点名称**
```bash
printf '%s\n' 'a: cat' | mihomo yq '.a anchor = "foobar"' -
```
```yaml
a: &foobar cat
```
**根据目标计算锚点名称**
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
**读取别名名称**
```bash
mihomo yq '.a | alias' - <<'YAML'
b: &billyBob meow
a: *billyBob
YAML
```
```yaml
billyBob
```
**设置别名**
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
**尝试使用空别名**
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
**根据目标计算别名**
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
**展开别名并移除锚点**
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
**展开无锚点的文档**
```bash
printf '%s\n' 'a: mike' | mihomo yq 'explode(.a)' -
```
```yaml
a: mike
```
**展开用作键的别名**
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
**展开并更新一个字段**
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
**以旧模式展开合并键**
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
**以旧模式合并多个映射**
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
**以旧模式覆盖继承字段**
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
**以修正后的优先级展开合并键**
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
**以修正后的优先级合并多个映射**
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
**以修正后的优先级覆盖继承字段**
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
**展开内联合并映射**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 注释 {: #comments }
读取或设置节点之前、旁边或之后的注释。解析器可能把注释附加到映射键或第一个数组元素上。用 `...` 和 `is_key` 定位它。设置 `... comments = ""` 会清除键和值上的所有三种注释。

**设置行注释**
```bash
printf '%s\n' 'a: cat' | mihomo yq '.a line_comment="single"' -
```
```yaml
a: cat # single
```
**为映射或数组条目添加注释**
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
**根据每个目标计算注释**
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
**定位映射键上的注释**
仅凭路径无法区分键和值。请结合三个注释字段检查 `isKey`。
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
**读取映射键的注释**
```bash
mihomo yq '.hello | key | line_comment' - <<'YAML'
hello: # hello-world-comment
  message: world
YAML
```
```yaml
hello-world-comment
```
**定位数组元素上的注释**
这里，头部注释属于序列的第一个项。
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
**读取数组元素的注释**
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
**设置头部注释**
```bash
printf '%s\n' 'a: cat' | mihomo yq '. head_comment="single"' -
```
```yaml
# single
a: cat
```
**在映射条目上方添加注释**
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
**计算尾部注释**
```bash
printf '%s\n' 'a: cat' | mihomo yq '. foot_comment=.a' -
```
```yaml
a: cat
# cat
```
**移除一个注释**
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
**移除所有注释**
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
**读取行注释**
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
**读取头部注释**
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
**读取文档边界附近的头部注释**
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
**读取尾部注释**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 样式 {: #style }
读取或设置 YAML 的表现形式。字符串样式包括 `double`、`single`、`literal` 和 `folded`。用 `flow` 表示紧凑集合，用 `tagged` 表示显式标签。设置空样式可恢复自动格式化。用 `...` 可包含映射键。

**设置值及其样式**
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
**用 `with` 更新值和样式**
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
**显示显式标签**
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
**用双引号包裹值**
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
**用双引号包裹键和值**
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
**用单引号包裹值**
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
**使用字面块**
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
**使用折叠块**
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
**使用流式集合**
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
**重置样式**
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
**根据目标值计算样式**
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
**读取样式**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 标签 {: #tag }
读取或设置 YAML 标签，如 `!!str`、`!!int` 和 `!!bool`。`type` 是 `tag` 的别名。用[kind](operators-traverse.md#kind) 可独立于自定义标签查询底层结构。

**读取标签**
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
**使用 `type` 别名**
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
**设置自定义标签**
```bash
printf '%s\n' 'a: str' | mihomo yq '.a tag = "!!mikefarah"' -
```
```yaml
a: !!mikefarah str
```
**把数字重新标记为字符串**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)