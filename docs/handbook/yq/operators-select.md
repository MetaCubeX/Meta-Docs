# 选择与测试

### 选择 {: #select }
当测试为真时保留当前节点。先应用 `.[]` 以选中各个子节点。方括号把保留下来的节点收集成一个新数组。若要在更新中保留其周围的文档，请给整个选择加上括号。

**匹配字符串结尾**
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
**匹配字符串开头**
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
**用通配符匹配子串**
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
**匹配正则表达式**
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
**选中映射值**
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
**过滤映射键**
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
**更新多个匹配值**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 过滤 {: #filter }
返回一个由匹配子节点组成的数组，等价于 `map(select(test))`。以这种方式过滤映射会返回其匹配的值。用 `with_entries(select(.value …))` 可保留键。

**过滤数组元素**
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
**过滤映射的值**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 首个 {: #first }
按迭代顺序返回第一个子节点，可选择只返回通过测试的那些。对映射而言，结果是一个值。没有匹配、空集合或标量输入都不会产生输出。

**查找第一个匹配元素**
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
**只保留多个匹配中的第一个**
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
**测试数字字段**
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
**测试布尔字段**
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
**跳过 null 值**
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
**组合条件**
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
**搜索映射值**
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
**测试映射值中的数字**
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
**搜索嵌套数组**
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
**无匹配的搜索**
```bash
mihomo yq 'first(.a == "dog")' - <<'YAML'
- a: banana
- a: cat
- a: apple
YAML
```
无输出。

**搜索空数组**
```bash
printf '%s\n' '[]' | mihomo yq 'first(.a == "cat")' -
```
无输出。

**搜索标量**
```bash
printf '%s\n' 'hello' | mihomo yq 'first(. == "hello")' -
```
无输出。

**搜索 null**
```bash
printf '%s\n' 'null' | mihomo yq 'first(. == "hello")' -
```
无输出。

**匹配字符串模式**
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
**测试字符串长度**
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
**搜索字符串数组**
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
**搜索数字数组**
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
**不带测试取第一个值**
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
**不带测试取第一个映射**
```bash
mihomo yq 'first' - <<'YAML'
- a: 10
- a: 100
YAML
```
```yaml
a: 10
```
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 存在 {: #has }
检查映射是否含有某个键，或数组是否含有某个索引。存在但值为 null 的键仍然存在。请对相关字段的父节点应用 `has`。

**检查映射键**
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
**检查嵌套键**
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
**检查数组索引**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 包含 {: #contains }
字符串使用子串匹配。对映射，请求的每个键和值都必须被包含。对数组，请求的每一项都必须包含在某个元素中。包含关系是递归的，因此 `["cats"] | contains(["cat"])` 为真。

**匹配数组中每个请求的子串**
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
**用减法检查确切的数组元素**
从请求的列表中减去输入。如果仍有完整的字符串留下，说明输入至少缺少一个请求的元素。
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
**匹配嵌套数组内的映射**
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
**检查缺失的嵌套值**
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
**查找子串**
```bash
printf '%s\n' 'foobar' | mihomo yq 'contains("bar")' -
```
```yaml
true
```
**匹配整个字符串**
```bash
printf '%s\n' 'meow' | mihomo yq 'contains("meow")' -
```
```yaml
true
```
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 相等 {: #equals }
测试相等或不相等。在字符串比较中，右侧的 `*` 匹配一串字符。两个不存在的字段比较相等，因为二者都解析为 null。关于正则表达式，见[字符串](operators-string.md#strings)。

**匹配字符串模式**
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
**拒绝字符串模式**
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
**测试数值相等**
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
**测试数值不等**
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
**比较 null 的两种写法**
```bash
mihomo yq --null-input 'null == ~'
```
```yaml
true
```
**比较缺失字段与字符串**
```bash
printf '%s\n' 'a: frog' | mihomo yq 'select(.b != "thing")' -
```
```yaml
a: frog
```
**比较两个缺失字段**
```bash
printf '%s\n' 'a: frog' | mihomo yq 'select(.b == .c)' -
```
```yaml
a: frog
```
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 比较 {: #compare }
比较数字、字符串或日期时间值。请保持操作数类型可比。对数字字符串用 `to_number`，对自定义日期格式用 `with_dtf`。

**用 `>` 比较数字**
```bash
mihomo yq '.a > .b' - <<'YAML'
a: 5
b: 4
YAML
```
```yaml
true
```
**用 `>=` 比较相等数字**
```bash
mihomo yq '.a >= .b' - <<'YAML'
a: 5
b: 5
YAML
```
```yaml
true
```
**比较字符串**
```bash
mihomo yq '.a > .b' - <<'YAML'
a: zoo
b: apple
YAML
```
```yaml
true
```
**比较时间戳**
```bash
mihomo yq '.a > .b' - <<'YAML'
a: 2021-01-01T03:10:00Z
b: 2020-01-01T03:10:00Z
YAML
```
```yaml
true
```
**用 `>` 比较两个 null**
```bash
mihomo yq --null-input '.a > .b'
```
```yaml
false
```
**用 `>=` 比较两个 null**
```bash
mihomo yq --null-input '.a >= .b'
```
```yaml
true
```
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 布尔操作符 {: #boolean-operators }
只有 false 和 null 为假。零、空字符串以及字符串 `yes` 和 `no` 都为真。对布尔数组用 `any` 或 `all`，用 `any_c(test)` 或 `all_c(test)` 逐元素求值。对空数组 `any` 为假，`all` 为真。

**用 `or` 组合替代项**
```bash
mihomo yq --null-input 'true or false'
```
```yaml
true
```
**检查 `yes` 与 `no` 的标签**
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
**用 `and` 要求两个条件**
```bash
mihomo yq --null-input 'true and false'
```
```yaml
false
```
**选择任一匹配**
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
**测试是否有任一值为真**
```bash
mihomo yq 'any' - <<'YAML'
- false
- true
YAML
```
```yaml
true
```
**对空数组应用 `any`**
```bash
printf '%s\n' '[]' | mihomo yq 'any' -
```
```yaml
false
```
**用 `any_c` 测试每一项**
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
**测试是否所有值都为真**
```bash
mihomo yq 'all' - <<'YAML'
- true
- true
YAML
```
```yaml
true
```
**对空数组应用 `all`**
```bash
printf '%s\n' '[]' | mihomo yq 'all' -
```
```yaml
true
```
**用 `all_c` 测试每一项**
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
**取反 true**
```bash
mihomo yq --null-input 'true | not'
```
```yaml
false
```
**取反 false**
```bash
mihomo yq --null-input 'false | not'
```
```yaml
true
```
**取反字符串**
```bash
mihomo yq --null-input '"cat" | not'
```
```yaml
false
```
**取反空字符串**
```bash
mihomo yq --null-input '"" | not'
```
```yaml
false
```
**取反数字**
```bash
mihomo yq --null-input '1 | not'
```
```yaml
false
```
**取反零**
```bash
mihomo yq --null-input '0 | not'
```
```yaml
false
```
**取反 null**
```bash
mihomo yq --null-input '~ | not'
```
```yaml
true
```
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 替代 {: #alternative }
当值为缺失、null 或 false 时，用右侧作为回退。它可以是另一个表达式，包括赋值。若要保留有意的 false，请用 `has` 检查存在性或显式测试 null。

**保留已定义的值**
```bash
printf '%s\n' 'a: bridge' | mihomo yq '.a // "hello"' -
```
```yaml
bridge
```
**提供缺失的值**
```bash
printf '%s\n' '{}' | mihomo yq '.a // "hello"' -
```
```yaml
hello
```
**替换 null**
```bash
printf '%s\n' 'a: ~' | mihomo yq '.a // "hello"' -
```
```yaml
hello
```
**替换 false**
```bash
printf '%s\n' 'a: false' | mihomo yq '.a // "hello"' -
```
```yaml
hello
```
**计算回退值**
```bash
mihomo yq '.a // .b' - <<'YAML'
a: false
b: cat
YAML
```
```yaml
cat
```
**递增已有字段**
```bash
printf '%s\n' 'a: 1' | mihomo yq '(.a // (.a = 0)) += 1' -
```
```yaml
a: 2
```
**初始化并递增缺失字段**
```bash
printf '%s\n' 'b: camel' | mihomo yq '(.a // (.a = 0)) += 1' -
```
```yaml
b: camel
a: 1
```
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 条件 {: #conditionals }
为条件的每个结果选择一个分支。`elif` 和 `else` 都是可选的。若没有匹配分支也没有 `else`，原始输入会原样通过。分支也可用于选择赋值的目标。

**在两个值之间选择**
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
**添加 `elif` 分支**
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
**省略回退分支**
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
**赋值给选中的分支**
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
**求值产生多个结果的条件**
```bash
mihomo yq --null-input 'if true, false then "yes" else "no" end'
```
```yaml
yes
no
```
**用关键字作为字段名**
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
**测试缺失字段**
```bash
printf '%s\n' 'a: 1' | mihomo yq 'if .b then "has b" else "no b" end' -
```
```yaml
no b
```
**测试 null 值**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 错误 {: #error }
带消息和失败退出状态停止求值。用 `select(condition) or error("message")` 拒绝意外的值。适当时在消息中包含出错的路径或值。

**校验特定值**
```bash
printf '%s\n' 'a: hello' | mihomo yq 'select(.a == "howdy") or error(".a [" + .a + "] is not howdy!")' -
```
预期标准错误（退出状态 1）
```text
Error: .a [hello] is not howdy!
```
**拒绝非数字的环境值**
```bash
numberOfCats="please" mihomo yq --null-input 'env(numberOfCats) | select(tag == "!!int") or error("numberOfCats is not a number :(")'
```
预期标准错误（退出状态 1）
```text
Error: numberOfCats is not a number :(
```
**使用已校验的整数**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 管道 {: #pipe }
把左侧的结果送给右侧的表达式。管道可以缩小选择范围，或对同一文档串联修改。

**通过管道读取值**
```bash
mihomo yq '.a | .b' - <<'YAML'
a:
  b: cat
YAML
```
```yaml
cat
```
**串联更新**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 并集 {: #union }
对同一输入求值多个表达式，并把它们的结果一起返回。用 `(.a, .b)` 可指定多个更新目标，用 `[.a, .b]` 可构建一个数组。

**合并标量**
```bash
mihomo yq --null-input '1, true, "cat"'
```
```yaml
1
true
cat
```
**合并路径**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)