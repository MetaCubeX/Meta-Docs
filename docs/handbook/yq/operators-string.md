# 字符串与编码

### 日期与时间 {: #dates-and-times }
`now` 取当前时间；`from_unix` 与 `to_unix` 处理自 Unix 纪元起的秒数；`tz("UTC")` 指定时区。涉及 `now` 的结果取决于时钟。命名时区需要主机上有时区数据。
时间布局使用 Go 的[参考时间](https://pkg.go.dev/time#Layout)。例如 `2006-01-02` 表示年、月、日。默认时间戳布局是 RFC 3339：`2006-01-02T15:04:05Z07:00`。要解析其他布局，用 `with_dtf(inputLayout; expression)`。要改变显示形式，用 `format_datetime(outputLayout)`。时长使用 `h`、`m`、`s` 等单位。24 小时的时长写作 `"24h"`。

**重新格式化 RFC 3339 时间戳**
```bash
printf '%s\n' 'a: 2001-12-15T02:59:43.1Z' | mihomo yq '.a |= format_datetime("Monday, 02-Jan-06 at 3:04PM")' -
```
```yaml
a: Saturday, 15-Dec-01 at 2:59AM
```
**解析自定义布局**
```bash
mihomo yq '.a |= with_dtf("Monday, 02-Jan-06 at 3:04PM"; format_datetime("2006-01-02"))' - <<'YAML'
a: Saturday, 15-Dec-01 at 2:59AM
YAML
```
```yaml
a: 2001-12-15
```
**查找星期几**
```bash
printf '%s\n' 'a: 2001-12-15' | mihomo yq '.a | format_datetime("Monday")' -
```
```yaml
Saturday
```
**记录当前时间**
```bash
printf '%s\n' 'a: cool' | mihomo yq '.updated = now' -
```
一种可能的结果
```yaml
a: cool
updated: 2021-05-19T01:02:03Z
```
**把 Unix 秒转换为 UTC**
```bash
mihomo yq --null-input '1675301929 | from_unix | tz("UTC")'
```
```yaml
2023-02-02T01:38:49Z
```
**把当前时间转换为 Unix 秒**
```bash
mihomo yq --null-input 'now | to_unix'
```
一种可能的结果
```yaml
1621386123
```
**在另一时区显示当前时间**
```bash
printf '%s\n' 'a: cool' | mihomo yq '.updated = (now | tz("Australia/Sydney"))' -
```
一种可能的结果
```yaml
a: cool
updated: 2021-05-19T11:02:03+10:00
```
**用自定义布局更改时区**
```bash
mihomo yq '.a |= with_dtf("Monday, 02-Jan-06 at 3:04PM MST"; tz("Australia/Sydney"))' - <<'YAML'
a: Saturday, 15-Dec-01 at 2:59AM GMT
YAML
```
```yaml
a: Saturday, 15-Dec-01 at 1:59PM AEDT
```
**加两小时并更改时区**
```bash
mihomo yq '.a |= with_dtf("Monday, 02-Jan-06 at 3:04PM MST"; . + "2h" | tz("Australia/Sydney"))' - <<'YAML'
a: Saturday, 15-Dec-01 at 2:59AM GMT
YAML
```
```yaml
a: Saturday, 15-Dec-01 at 3:59PM AEDT
```
**加上时长**
```bash
printf '%s\n' 'a: 2021-01-01T00:00:00Z' | mihomo yq '.a += "3h10m"' -
```
```yaml
a: 2021-01-01T03:10:00Z
```
**减去时长**
```bash
printf '%s\n' 'a: 2021-01-01T03:10:00Z' | mihomo yq '.a -= "3h10m"' -
```
```yaml
a: 2021-01-01T00:00:00Z
```
**用自定义布局加上时长**
```bash
mihomo yq 'with_dtf("Monday, 02-Jan-06 at 3:04PM MST"; .a += "3h1m")' - <<'YAML'
a: Saturday, 15-Dec-01 at 2:59AM GMT
YAML
```
```yaml
a: Saturday, 15-Dec-01 at 6:00AM GMT
```
**结合算术与时区转换**
```bash
mihomo yq 'with_dtf("Monday, 02-Jan-06 at 3:04PM MST"; .a = (.a + "3h1m" | tz("Australia/Perth")))' - <<'YAML'
a: Saturday, 15-Dec-01 at 2:59AM GMT
YAML
```
```yaml
a: Saturday, 15-Dec-01 at 2:00PM AWST
```
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 字符串 {: #strings }
在双引号表达式中，`\(expression)` 插入表达式的值。用 `--string-interpolation=false` 可关闭此功能。`upcase` 和 `downcase` 改变大小写，`trim` 去除首尾空白，`startswith` 和 `endswith` 测试字面文本。
用 `split(separator)` 和 `join(separator)` 在字符串与数组之间转换。匹配和替换时，模式使用 [Go 正则表达式](https://pkg.go.dev/regexp/syntax)。在模式前加 `(?i)` 可进行不区分大小写的搜索。

| 表达式 | 结果 |
| --- | --- |
| `test("cat")` | 一个布尔值，指示是否存在匹配。 |
| `match("cat")` | 第一个匹配的详细信息，包括偏移量和捕获组。 |
| `match("cat"; "g")` | 每个匹配的详细信息。需要时用方括号收集。 |
| `capture("(?P<name>[a-z]+)")` | 一个由命名捕获组成的映射。 |
| `sub("(cat)"; "${1}s")` | 用捕获组 1 替换匹配子串后的文本。 |

关于多行 shell 字符串，见[保留引号和末尾换行](tips.md#preserve-quotes-and-trailing-newlines)。

**把值插入文本**
```bash
mihomo yq '.message = "I like \(.value) and \(.another)"' - <<'YAML'
value: things
another: stuff
YAML
```
```yaml
value: things
another: stuff
message: I like things and stuff
```
**插入映射**
```bash
mihomo yq '.message = "I like \(.value)"' - <<'YAML'
value:
  an: apple
YAML
```
```yaml
value:
  an: apple
message: 'I like an: apple'
```
**转换为大写**
```bash
printf '%s\n' 'água' | mihomo yq 'upcase' -
```
```yaml
ÁGUA
```
**转换为小写**
```bash
printf '%s\n' 'ÁgUA' | mihomo yq 'downcase' -
```
```yaml
água
```
**连接字符串**
```bash
mihomo yq 'join("; ")' - <<'YAML'
- cat
- meow
- 1
- null
- true
YAML
```
```yaml
cat; meow; 1; ; true
```
**去除空白**
```bash
mihomo yq '.[] | trim' - <<'YAML'
- ' cat'
- 'dog '
- ' cow cow '
- horse
YAML
```
```yaml
cat
dog
cow cow
horse
```
**检查第一个匹配**
```bash
printf '%s\n' 'foo bar foo' | mihomo yq 'match("foo")' -
```
```yaml
string: foo
offset: 0
length: 3
captures: []
```
**忽略大小写**
```bash
printf '%s\n' 'foo bar FOO' | mihomo yq '[match("(?i)foo"; "g")]' -
```
```yaml
- string: foo
  offset: 0
  length: 3
  captures: []
- string: FOO
  offset: 8
  length: 3
  captures: []
```
**收集捕获组**
```bash
printf '%s\n' 'abc abc' | mihomo yq '[match("(ab)(c)"; "g")]' -
```
```yaml
- string: abc
  offset: 0
  length: 3
  captures:
    - string: ab
      offset: 0
      length: 2
    - string: c
      offset: 2
      length: 1
- string: abc
  offset: 4
  length: 3
  captures:
    - string: ab
      offset: 4
      length: 2
    - string: c
      offset: 6
      length: 1
```
**匹配命名组**
```bash
printf '%s\n' 'foo bar foo foo  foo' | mihomo yq '[match("foo (?P<bar123>bar)? foo"; "g")]' -
```
```yaml
- string: foo bar foo
  offset: 0
  length: 11
  captures:
    - string: bar
      offset: 4
      length: 3
      name: bar123
- string: foo  foo
  offset: 12
  length: 8
  captures:
    - string: null
      offset: -1
      length: 0
      name: bar123
```
**把命名捕获收集到映射**
```bash
printf '%s\n' 'xyzzy-14' | mihomo yq 'capture("(?P<a>[a-z]+)-(?P<n>[0-9]+)")' -
```
```yaml
a: xyzzy
n: "14"
```
**匹配一次**
```bash
printf '%s\n' 'cat cat' | mihomo yq 'match("cat")' -
```
```yaml
string: cat
offset: 0
length: 3
captures: []
```
**匹配所有出现**
```bash
printf '%s\n' 'cat cat' | mihomo yq '[match("cat"; "g")]' -
```
```yaml
- string: cat
  offset: 0
  length: 3
  captures: []
- string: cat
  offset: 4
  length: 3
  captures: []
```
**检查前缀**
```bash
mihomo yq '.[] | startswith("cat")' - <<'YAML'
- cat
- dog
- caterpillar
YAML
```
```yaml
true
false
true
```
**检查后缀**
```bash
mihomo yq '.[] | select(.name | endswith("b"))' - <<'YAML'
- name: bob
- name: deb
- name: alice
YAML
```
```yaml
name: bob
name: deb
```
**测试正则表达式**
```bash
mihomo yq '.[] | test("at")' - <<'YAML'
- cat
- dog
YAML
```
```yaml
true
false
```
**替换文本**
```bash
printf '%s\n' 'a: dogs are great' | mihomo yq '.a |= sub("dogs", "cats")' -
```
```yaml
a: cats are great
```
**用捕获组替换**
```bash
mihomo yq '.[] |= sub("(a)", "${1}r")' - <<'YAML'
a: cat
b: heat
YAML
```
```yaml
a: cart
b: heart
```
**转换带标签的字符串**
```bash
mihomo yq '.[] |= sub("(a)", "${1}r")' - <<'YAML'
a: !horse cat
b: !goat heat
YAML
```
```yaml
a: !horse cart
b: !goat heart
```
**切分字符串**
```bash
printf '%s\n' 'cat; meow; 1; ; true' | mihomo yq 'split("; ")' -
```
```yaml
- cat
- meow
- "1"
- ""
- "true"
```
**无匹配分隔符时切分**
```bash
printf '%s\n' 'word' | mihomo yq 'split("; ")' -
```
```yaml
- word
```
**把值转换为字符串**
```bash
mihomo yq '.[] |= to_string' - <<'YAML'
- 1
- true
- null
- ~
- cat
- an: object
- - array
  - 2
YAML
```
```yaml
- "1"
- "true"
- "null"
- "~"
- cat
- "an: object"
- "- array\n- 2"
```
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 编码与解码 {: #encode-and-decode }
在表达式内把节点转换为字符串，或把字符串解析为节点。这样可编辑嵌在标量中的文档。对于整个文件，请使用[格式参数](formats.md#formats)。

| Format | Decode a string | Encode a value |
| --- | --- | --- |
| YAML | `from_yaml`, `@yamld` | `to_yaml`, `to_yaml(4)`, `@yaml` |
| JSON | `from_json`, `@jsond` | `to_json`, `to_json(0)`, `@json` |
| Base64 | `@base64d` | `@base64` |
| Base64url | `@base64urld` | `@base64url` |
| URI 查询组件 | `@urid` | `@uri` |
| Shell 字符串 | — | `@sh` |

`to_yaml` 和 `to_json` 默认缩进为 2，`@json` 使用 0。表达式内的解码器 `from_json` 和 `from_yaml` 共用 YAML 解析器。用 `-p=json` 可按 JSON 解码器解析 JSON 输入流。把 Base64 操作符视为 UTF-8 文本的转换。shell 字符串操作符会为 shell 单词转义文本。关于完整的赋值文档，见[Shell 变量](formats.md#shell-variables)。

**把值编码为 JSON 字符串**
```bash
mihomo yq '.b = (.a | to_json)' - <<'YAML'
a:
  cool: thing
YAML
```
```yaml
a:
  cool: thing
b: |
  {
    "cool": "thing"
  }
```
**编码紧凑 JSON**
```bash
mihomo yq '.b = (.a | to_json(0))' - <<'YAML'
a:
  cool: thing
YAML
```
```yaml
a:
  cool: thing
b: '{"cool":"thing"}'
```
**使用紧凑 JSON 简写**
```bash
mihomo yq '.b = (.a | @json)' - <<'YAML'
a:
  cool: thing
YAML
```
```yaml
a:
  cool: thing
b: '{"cool":"thing"}'
```
**解码 JSON 字符串**
```bash
mihomo yq '.a | from_json | ... style=""' - <<'YAML'
a: '{"cool":"thing"}'
YAML
```
```yaml
cool: thing
```
**把值编码为 YAML 字符串**
```bash
mihomo yq '.b = (.a | to_yaml)' - <<'YAML'
a:
  cool:
    bob: dylan
YAML
```
```yaml
a:
  cool:
    bob: dylan
b: |
  cool:
    bob: dylan
```
**选择 YAML 缩进**
```bash
mihomo yq '.b = (.a | to_yaml(8))' - <<'YAML'
a:
  cool:
    bob: dylan
YAML
```
```yaml
a:
  cool:
    bob: dylan
b: |
  cool:
          bob: dylan
```
**解码 YAML 字符串**
```bash
mihomo yq '.b = (.a | from_yaml)' - <<'YAML'
a: 'foo: bar'
YAML
```
```yaml
a: 'foo: bar'
b:
  foo: bar
```
**编辑多行 YAML 字符串**
```bash
mihomo yq '.a |= (from_yaml | .foo = "cat" | to_yaml)' - <<'YAML'
a: |
  foo: bar
  baz: dog

YAML
```
```yaml
a: |
  foo: cat
  baz: dog
```
**编辑单行 YAML 字符串**
```bash
mihomo yq '.a |= (from_yaml | .foo = "cat" | to_yaml)' - <<'YAML'
a: 'foo: bar'
YAML
```
```yaml
a: 'foo: cat'
```
**把文本编码为 Base64**
```bash
printf '%s\n' 'coolData: a special string' | mihomo yq '.coolData | @base64' -
```
```yaml
YSBzcGVjaWFsIHN0cmluZw==
```
**把文档编码为 Base64**
```bash
printf '%s\n' 'a: apple' | mihomo yq '@yaml | @base64' -
```
```yaml
YTogYXBwbGUK
```
**转义 URI 组件**
```bash
printf '%s\n' 'coolData: this has & special () characters *' | mihomo yq '.coolData | @uri' -
```
```yaml
this+has+%26+special+%28%29+characters+%2A
```
**解码 URI 组件**
```bash
printf '%s\n' 'this+has+%26+special+%28%29+characters+%2A' | mihomo yq '@urid' -
```
```yaml
this has & special () characters *
```
**转义 shell 字符串**
```bash
mihomo yq '.coolData | @sh' - <<'YAML'
coolData: strings with spaces and a 'quote'
YAML
```
```yaml
strings' with spaces and a '\'quote\'
```
**解码 Base64 文本**
```bash
printf '%s\n' 'coolData: V29ya3Mgd2l0aCBVVEYtMTYg8J+Yig==' | mihomo yq '.coolData | @base64d' -
```
```yaml
Works with UTF-16 😊
```
**解码 Base64 编码的 YAML 文档**
```bash
printf '%s\n' 'coolData: YTogYXBwbGUK' | mihomo yq '.coolData |= (@base64d | from_yaml)' -
```
```yaml
coolData:
  a: apple
```
**把字符串编码为 Base64url**
```bash
printf '%s\n' 'coolData: "Works with UTF-16 \U0001F60A"' | mihomo yq '.coolData | @base64url' -
```
```yaml
V29ya3Mgd2l0aCBVVEYtMTYg8J-Yig==
```
**解码 Base64url 字符串**
```bash
printf '%s\n' 'coolData: V29ya3Mgd2l0aCBVVEYtMTYg8J-Yig==' | mihomo yq '.coolData | @base64urld' -
```
```yaml
Works with UTF-16 😊
```
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)