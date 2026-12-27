# 格式 {: #formats }

| 格式与别名 | 读取 | 写入 | 典型用途 |
| --- | --- | --- | --- |
| `auto`, `a` | 是 | 是 | 从第一个输入文件名选择格式。 |
| `yaml`, `y`, `yml` | 是 | 是 | YAML 文档，包括以 `---` 分隔的流。 |
| `json`, `j` | 是 | 是 | JSON 值及连续 JSON 值组成的流。 |
| `base64` | 是 | 是 | 使用标准 Base64 字母表的文本。 |
| `base64url` | 是 | 是 | 使用 URL 安全 Base64 字母表的文本。 |
| `uri` | 是 | 是 | URL 查询组件。 |
| `shell`, `s`, `sh` | 否 | 是 | Shell 变量赋值。 |

两种格式均为 `auto` 时，mihomo yq 依据第一个输入可识别的扩展名，同时确定读写格式。标准输入和未知扩展名默认为 YAML。一条命令中的所有文件共用一个解码器。若显式指定 `-p` 而输出仍为自动，mihomo 集成的 mihomo yq 出于兼容性写出 YAML，并可能在标准错误输出警告。建议同时设置这两个参数，使转换结果可预期，处理 `.ndjson` 和 `.jsonl` 文件时尤其如此。
```bash
mihomo yq -p=yaml -o=json '.' fruit.yml
mihomo yq -p=json -o=yaml -P '.' data.json
mihomo yq -p=json -o=json -I=0 '.' events.ndjson
```
当编码后的数据位于某个字段内时，请使用[编码与解码](operators-string.md#encode-and-decode)操作符。
### 输出格式 {: #output-formatting }
输出到终端时会自动着色。对支持颜色的分页器用 `-C`，对纯文本用 `-M`。YAML 往返会保留许多注释、引号、锚点和样式。文档被重写时，排版与注释位置可能变动。mihomo 集成的 mihomo yq 使用 Go YAML v3 库。请使用形如 `&remember_name` 的锚点名，因为锚点名中的点可能导致解析错误。
```bash
printf '%s\n' '{fruit: [apple, pear]}' | mihomo yq -P -I=4 '.' -
```
```yaml
fruit:
    - apple
    - pear
```
同一缩进参数也适用于 JSON。
```bash
printf '%s\n' '{fruit: [apple, pear]}' | mihomo yq -o=json -I=4 '.' -
```
```json
{
    "fruit": [
        "apple",
        "pear"
    ]
}
```
用 `-c` 输出紧凑序列，用 `-r=false` 保留标量的样式和注释。
```bash
printf '%s\n' '{fruit: [apple, pear]}' | mihomo yq -P -c '.' -
```
```yaml
fruit:
- apple
- pear
```
```bash
printf '%s\n' 'fruit: "apple" # ripe' | mihomo yq -r=false '.fruit' -
```
```yaml
"apple" # ripe
```
对于多文档 YAML，`-N` 会抑制 `---` 分隔符。用 [split_doc](operators-advanced.md#split-into-documents) 把每个匹配放到输出流中独立的文档里。用 `-0` 把多行字符串保留为独立的 shell 记录。
### 前置元数据 {: #front-matter }
把这个 Markdown 文件保存为 `page.md`。
```markdown
---
title: Orchard
draft: true
---
# Apples

Pick the red ones.
```
`extract` 只打印处理后的 YAML 头部。`process` 还会写出结束分隔符和正文。
```bash
mihomo yq -f=extract '.draft = false' page.md
```
```yaml
---
title: Orchard
draft: false
```
```bash
mihomo yq -f=process '.draft = false' page.md
```
```markdown
---
title: Orchard
draft: false
---
# Apples

Pick the red ones.
```
只有第一个输入会作为前置元数据处理。要修改多个文件，请为每个文件单独运行一次命令。加 `-i` 前请先预览结果。
```bash
find . -name '*.md' -exec mihomo yq -f=process '.updated_at = now' {} \;
```
### JSON 与 JSON Lines {: #json-and-json-lines }
对标准 JSON 用 `-p=json`，包括连续的值和 JSON Lines（NDJSON）。解码器使用 Go 的 `encoding/json`。多余的逗号可能导致解析错误。每个顶层值都是一个文档，有自己的 `di`。
用 `-o=json -I=0` 每行输出一个紧凑值。若下游需要单个 JSON 数组，可用 `[expression]` 收集结果，或用 `mihomo yq ea -o=json '[.]'` 跨文档收集。写出 JSON 时注释会消失、别名会展开。若要从 JSON 得到块样式 YAML，请加上 `-P -o=yaml`。

**读取 JSON 对象**
```bash
printf '%s\n' '{"cat": "meow"}' | mihomo yq -p=json -o=yaml -
```
```yaml
cat: meow
```
**读取嵌套 JSON**
```bash
printf '%s\n' '{"a":"Easy! as one two three","b":{"c":2,"d":[3,4]}}' | mihomo yq -p=json -o=yaml -
```
```yaml
a: Easy! as one two three
b:
  c: 2
  d:
    - 3
    - 4
```
**写出 JSON**
```bash
printf '%s\n' 'cat: meow' | mihomo yq -o=json '.' -
```
```json
{
  "cat": "meow"
}
```
**写出紧凑 JSON**
```bash
printf '%s\n' 'cat: meow # this is a comment, and it will be dropped.' | mihomo yq -o=json -I=0 '.' -
```
```json
{"cat":"meow"}
```
**丢弃 YAML 注释**
```bash
printf '%s\n' 'cat: meow # this is a comment, and it will be dropped.' | mihomo yq -o=json '.' -
```
```json
{
  "cat": "meow"
}
```
**展开别名**
```bash
mihomo yq -o=json '.' - <<'YAML'
cat: &ref meow
anotherCat: *ref
YAML
```
```json
{
  "cat": "meow",
  "anotherCat": "meow"
}
```
**写出多个结果**
```bash
printf '%s\n' 'things: [{stuff: cool}, {whatever: cat}]' | mihomo yq -o=json -I=0 '.things[]' -
```
```text
{"stuff":"cool"}
{"whatever":"cat"}
```
**保留浮点数末尾的零**
```bash
printf '%s\n' 'percentiles: [50.0, 95.0, 99.0, 99.9]' | mihomo yq -o=json -I=0 '.' -
```
```json
{"percentiles":[50.0,95.0,99.0,99.9]}
```
**往返转换 JSON Lines**
```bash
mihomo yq -p=json -o=json -I=0 - <<'JSON'
{"this": "is a multidoc json file"}
{"each": ["line is a valid json document"]}
{"a number": 4}

JSON
```
```text
{"this":"is a multidoc json file"}
{"each":["line is a valid json document"]}
{"a number":4}
```
**读取连续的多行 JSON 值**
```bash
mihomo yq -p=json -o=json -I=2 - <<'JSON'
{
	"this": "is a multidoc json file"
}
{
	"it": [
		"has",
		"consecutive",
		"json documents"
	]
}
{
	"a number": 4
}

JSON
```
```text
{
  "this": "is a multidoc json file"
}
{
  "it": [
    "has",
    "consecutive",
    "json documents"
  ]
}
{
  "a number": 4
}
```
**按索引更新文档**
```bash
mihomo yq -p=json -o=json -I=0 '(select(di == 1) | .each ) += "cool"' - <<'JSON'
{"this": "is a multidoc json file"}
{"each": ["line is a valid json document"]}
{"a number": 4}

JSON
```
```text
{"this":"is a multidoc json file"}
{"each":["line is a valid json document","cool"]}
{"a number":4}
```
**更新含特定字段的文档**
```bash
mihomo yq -p=json -o=json -I=0 '(select(has("each")) | .each ) += "cool"' - <<'JSON'
{"this": "is a multidoc json file"}
{"each": ["line is a valid json document"]}
{"a number": 4}

JSON
```
```text
{"this":"is a multidoc json file"}
{"each":["line is a valid json document","cool"]}
{"a number":4}
```
**把 JSON Lines 转换为 YAML 文档**
```bash
mihomo yq -p=json -o=yaml - <<'JSON'
{"this": "is a multidoc json file"}
{"each": ["line is a valid json document"]}
{"a number": 4}

JSON
```
```yaml
this: is a multidoc json file
---
each:
  - line is a valid json document
---
a number: 4
```
### Base64 {: #base64 }
用 `-p=base64` 解码文本流，用 `-o=base64` 编码字符串。解码器会去除首尾空白。要编码整个映射，请先用 `@yaml` 或 `@json` 序列化。关于文档内的转换见[编码与解码](operators-string.md#encode-and-decode)。

**解码文本**
```bash
printf '%s\n' 'YSBzcGVjaWFsIHN0cmluZw==' | mihomo yq -p=base64 -oy '.' -
```
```yaml
a special string
```
**解码 UTF-8 文本**
```bash
printf '%s\n' 'V29ya3Mgd2l0aCBVVEYtMTYg8J+Yig==' | mihomo yq -p=base64 -oy '.' -
```
```yaml
Works with UTF-16 😊
```
**去除首尾空白**
```bash
mihomo yq -p=base64 -oy '.' - <<'TEXT'

 YSBzcGVjaWFsIHN0cmluZw==

TEXT
```
```yaml
a special string
```
**编码文本**
```bash
printf '%s\n' '"a special string"' | mihomo yq -o=base64 '.' -
```
```text
YSBzcGVjaWFsIHN0cmluZw==
```
**编码字段**
```bash
printf '%s\n' 'coolData: "a special string"' | mihomo yq -o=base64 '.coolData' -
```
```text
YSBzcGVjaWFsIHN0cmluZw==
```
### Base64url {: #base64url }
Base64url 用 `-` 和 `_` 代替 `+` 和 `/`。编码器包含填充。URL 安全的解码器接受带填充和不带填充的文本。

**解码文本**
```bash
printf '%s\n' 'YSBzcGVjaWFsIHN0cmluZw==' | mihomo yq -p=base64url -oy '.' -
```
```yaml
a special string
```
**解码 UTF-8 文本**
```bash
printf '%s\n' 'V29ya3Mgd2l0aCBVVEYtMTYg8J-Yig==' | mihomo yq -p=base64url -oy '.' -
```
```yaml
Works with UTF-16 😊
```
**解码 URL 安全字符**
```bash
printf '%s\n' 'Pj4tPz8_' | mihomo yq -p=base64url -oy '.' -
```
```yaml
>>-???
```
**去除首尾空白**
```bash
mihomo yq -p=base64url -oy '.' - <<'TEXT'

 YSBzcGVjaWFsIHN0cmluZw==

TEXT
```
```yaml
a special string
```
**编码文本**
```bash
printf '%s\n' '"a special string"' | mihomo yq -o=base64url '.' -
```
```text
YSBzcGVjaWFsIHN0cmluZw==
```
**编码字段**
```bash
printf '%s\n' 'coolData: "a special string"' | mihomo yq -o=base64url '.coolData' -
```
```text
YSBzcGVjaWFsIHN0cmluZw==
```
### URI 编码 {: #uri-encoding }
URI 格式会转义单个查询组件。空格变成 `+`，字面加号变成 `%2B`。请把它应用于 URL 的各个值。
```bash
mihomo yq -n -o=uri '"a b+c&d"'
```
```text
a+b%2Bc%26d
```
```bash
printf '%s' 'a+b%2Bc%26d' | mihomo yq -p=uri -o=yaml '.' -
```
```text
a b+c&d
```
### Shell 变量 {: #shell-variables }
`-o=shell` 会把路径扁平化为变量名。数组索引变成路径组成部分。空集合没有可输出的末端值；null 末端值会产生一个空赋值。键名会被规范化为 shell 标识符，因此不同的键可能得到相同的名字。请根据键名选择合适的分隔符。
需要引号的值即使使用 `-r` 也会被转义。避免把生成的赋值交给 `eval`。关于自定义字符串中的单个参数，见[编码与解码](operators-string.md#encode-and-decode)下的 `@sh`。

**把路径扁平化为变量名**
```bash
mihomo yq -o=shell - <<'YAML'
# comment
name: Mike Wazowski
eyes:
  color: turquoise
  number: 1
friends:
  - James P. Sullivan
  - Celia Mae
YAML
```
```text
name='Mike Wazowski'
eyes_color=turquoise
eyes_number=1
friends_0='James P. Sullivan'
friends_1='Celia Mae'
```
**规范化特殊键字符**
```bash
mihomo yq -o=shell - <<'YAML'
ascii_=_symbols: replaced with _
"ascii_	_controls": dropped (this example uses \t)
nonascii_א_characters: dropped
effort_expeñded_tò_preserve_accented_latin_letters: moderate (via unicode NFKD)

YAML
```
```text
ascii___symbols='replaced with _'
ascii__controls='dropped (this example uses \t)'
nonascii__characters=dropped
effort_expended_to_preserve_accented_latin_letters='moderate (via unicode NFKD)'
```
**处理空值和空集合**
```bash
mihomo yq -o=shell - <<'YAML'
empty:
  value:
  array: []
  map:   {}
YAML
```
```text
empty_value=
```
**转义撇号**
```bash
mihomo yq -o=shell - <<'YAML'
name: Miles O'Brien
YAML
```
```text
name='Miles O'"'"'Brien'
```
**用 `-r` 保持 shell 元字符带引号**
```bash
mihomo yq -o=shell -r - <<'YAML'
app: myservice
cmd: "one; two"
sub: "$(date)"
YAML
```
```text
app=myservice
cmd='one; two'
sub='$(date)'
```
**选择路径分隔符**
```bash
mihomo yq -o=shell --shell-key-separator="__" - <<'YAML'
my_app:
  db_config:
    host: localhost
    port: 5432
YAML
```
```text
my_app__db_config__host=localhost
my_app__db_config__port=5432
```