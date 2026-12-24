# 系统与变量

### 环境变量 {: #environment-variables }
`env(NAME)` 把环境变量值解析为 YAML。`strenv(NAME)` 把它保留为字符串，包括前导零和看起来像布尔值的文本。`envsubst` 展开字符串内 shell 风格的引用。请给表达式加引号，防止 shell 先展开这些引用。
`envsubst` 的可选设置可以组合使用。

| 设置 | 行为 |
| --- | --- |
| `nu` | 报告未设置的变量，除非提供了默认值。 |
| `ne` | 报告被设置为空字符串的变量。 |
| `ff` | 在第一个错误处停止。默认收集所有错误。 |

用 `${NAME-default}` 在 `NAME` 未设置时提供值。以下例子假定 `myenvnonexisting`、`notThere` 和 `alsoNotThere` 都未设置。要对文档中所有字符串值替换变量，可对匹配的节点应用相对更新。
```bash
mihomo yq '(.. | select(tag == "!!str")) |= envsubst(nu,ne)' config.yml
```
**读取字符串**
```bash
myenv="cat meow" mihomo yq --null-input '.a = env(myenv)'
```
```yaml
a: cat meow
```
**读取布尔值**
```bash
myenv="true" mihomo yq --null-input '.a = env(myenv)'
```
```yaml
a: true
```
**读取数字**
```bash
myenv="12" mihomo yq --null-input '.a = env(myenv)'
```
```yaml
a: 12
```
**读取 YAML 映射**
```bash
myenv="{b: fish}" mihomo yq --null-input '.a = env(myenv)'
```
```yaml
a: {b: fish}
```
**把布尔文本保留为字符串**
```bash
myenv="true" mihomo yq --null-input '.a = strenv(myenv)'
```
```yaml
a: "true"
```
**把数字文本保留为字符串**
```bash
myenv="12" mihomo yq --null-input '.a = strenv(myenv)'
```
```yaml
a: "12"
```
**用环境值更新可信路径**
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
**按名称读取字段**
```bash
myenv="cat" mihomo yq '.[env(myenv)]' - <<'YAML'
cat: meow
dog: woof
YAML
```
```yaml
meow
```
**在文本中展开变量**
```bash
myenv="cat" mihomo yq --null-input '"the ${myenv} meows" | envsubst'
```
```yaml
the cat meows
```
**展开未设置的变量**
```bash
mihomo yq --null-input '"the ${myenvnonexisting} meows" | envsubst'
```
```yaml
the  meows
```
**用 `nu` 拒绝未设置的变量**
```bash
mihomo yq --null-input '"the ${myenvnonexisting} meows" | envsubst(nu)'
```
预期标准错误（退出状态 1）
```text
Error: variable ${myenvnonexisting} not set
```
**用 `ne` 允许未设置的变量**
```bash
mihomo yq --null-input '"the ${myenvnonexisting} meows" | envsubst(ne)'
```
```yaml
the  meows
```
**用 `ne` 拒绝空字符串**
```bash
myenv="" mihomo yq --null-input '"the ${myenv} meows" | envsubst(ne)'
```
预期标准错误（退出状态 1）
```text
Error: variable ${myenv} set but empty
```
**为未设置的变量提供默认值**
```bash
mihomo yq --null-input '"the ${myenvnonexisting-dog} meows" | envsubst'
```
```yaml
the dog meows
```
**配合 `nu` 使用默认值**
```bash
mihomo yq --null-input '"the ${myenvnonexisting-dog} meows" | envsubst(nu)'
```
```yaml
the dog meows
```
**对已设置但为空的变量应用 `ne`**
```bash
myEmptyEnv="" mihomo yq --null-input '"the ${myEmptyEnv-dog} meows" | envsubst(ne)'
```
预期标准错误（退出状态 1）
```text
Error: variable ${myEmptyEnv} set but empty
```
**在文档内替换**
```bash
printf '%s\n' 'v: ${myenv}' | myenv="cat meow" mihomo yq '.v |= envsubst' -
```
```yaml
v: cat meow
```
**收集所有替换错误**
```bash
mihomo yq --null-input '"the ${notThere} ${alsoNotThere}" | envsubst(nu)'
```
预期标准错误（退出状态 1）
```text
Error: variable ${notThere} not set
variable ${alsoNotThere} not set
```
**在第一个替换错误处停止**
```bash
mihomo yq --null-input '"the ${notThere} ${alsoNotThere}" | envsubst(nu,ff)'
```
预期标准错误（退出状态 1）
```text
Error: variable ${notThere} not set
```
**禁用 `env`**
```bash
mihomo yq --security-disable-env-ops --null-input 'env(MYENV)'
```
预期标准错误（退出状态 1）
```text
Error: env operations have been disabled
```
**禁用 `strenv`**
```bash
mihomo yq --security-disable-env-ops --null-input 'strenv(MYENV)'
```
预期标准错误（退出状态 1）
```text
Error: env operations have been disabled
```
**禁用 `envsubst`**
```bash
mihomo yq --security-disable-env-ops --null-input '"value: ${MYENV}" | envsubst'
```
预期标准错误（退出状态 1）
```text
Error: env operations have been disabled
```
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 变量 {: #variables }
用 `as` 绑定一个值，同时让输入仍可供下一个表达式使用。对于想多次更新的节点引用，用 `ref`。shell 单引号可保持 `$name` 原样。

**绑定一个值**
```bash
printf '%s\n' 'a: cat' | mihomo yq '.a as $foo | $foo' -
```
```yaml
cat
```
**绑定多个值**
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
**用变量进行查找**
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
**交换两个值**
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
**多次引用同一路径**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 求值表达式 {: #evaluate-an-expression }
把字符串解析为 mihomo yq 表达式，并在当前上下文中求值。该操作符不同于 [eval 命令](commands.md#evaluate)。只要求值可信的表达式。对于动态字段名，请用 `.[strenv(KEY)]`。

**求值时使用字段中存储的路径**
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
**用环境值更新路径**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 加载 {: #load }
`load(path)` 读取 YAML。多个文档时返回一个序列。`load_str`（也叫 `strload`）把文件按文本读取，包括末尾换行。`load_base64` 解码 Base64 文本。相对路径从工作目录开始。在允许文件访问前，请检查来自输入数据的路径。
在一个空工作目录中准备两个输入文件。第一个文件没有末尾换行，这会影响 `load_str` 示例中的块样式。
```bash
printf '%s' 'a: apple is included
b: cool.' > thing.yml
printf '%s' 'bXkgc2VjcmV0IGNoaWxsaSByZWNpcGUgaXMuLi4u' > base64.txt
```
**从指定文件的字段加载文档**
```bash
printf '%s\n' 'myFile: thing.yml' | mihomo yq 'load(.myFile)' -
```
```yaml
a: apple is included
b: cool.
```
**替换一个引用**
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
**递归替换引用**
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
**把内容加载为字符串**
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
**解码 Base64 文件**
```bash
printf '%s\n' 'cool: things' | mihomo yq '.more_stuff = load_base64("base64.txt")' -
```
```yaml
cool: things
more_stuff: my secret chilli recipe is....
```
**禁用 `load`**
```bash
mihomo yq --security-disable-file-ops --null-input 'load("thing.yml")'
```
预期标准错误（退出状态 1）
```text
Error: file operations have been disabled
```
**禁用 `load_str`**
```bash
mihomo yq --security-disable-file-ops --null-input 'load_str("thing.yml")'
```
预期标准错误（退出状态 1）
```text
Error: file operations have been disabled
```
**禁用 `load_base64`**
```bash
mihomo yq --security-disable-file-ops --null-input 'load_base64("base64.txt")'
```
预期标准错误（退出状态 1）
```text
Error: file operations have been disabled
```
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 系统 {: #system }
外部命令默认禁用。使用 `--security-enable-system-operator` 后，可执行文件会直接运行，每个节点运行一次。节点以 YAML 序列化的形式传入标准输入。标准输出会变成一个字符串，并去掉末尾的一个换行。命令失败会报错。
第二个参数可选。传一个标量作为一个参数，或传一个由非空标量组成的数组作为多个参数。不会自动启动 shell。已启用的程序可以访问文件和环境变量，不受 mihomo yq 操作符限制的影响。

**在 Unix 主机上运行可信可执行文件**
这些例子要求主机 `PATH` 上有相应的可执行文件。它们分别输出 `hello` 和 `hello world`。
```bash
mihomo yq -n --security-enable-system-operator 'system("echo"; "hello")'
mihomo yq -n --security-enable-system-operator 'system("echo"; ["hello", "world"])'
```
**尝试以默认权限运行命令**
```bash
printf '%s\n' 'country: Australia' | mihomo yq '.country = system("echo"; "test")' -
```
预期标准错误（退出状态 1）
```text
Error: system operations are disabled, use --security-enable-system-operator to enable
```
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 文档索引 {: #document-index }
在文件中选择从零开始的文档编号。新文件从零开始。要更新单个文档而保留其他文档，请使用 `(select(di == 1) | .field) = "new"`。

**读取文档索引**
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
**用 `di` 读取索引**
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
**按文档索引过滤**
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
**用 `di` 过滤**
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
**在每个匹配中包含文档索引**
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
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)
### 文件操作符 {: #file-operators }
读取源文件名或它在参数列表中从零开始的索引。`fileIndex` 和 `fi` 是 `file_index` 的别名。对于跨多个文件的操作，请使用[求值全部](commands.md#evaluate-all)。

**读取文件名**
保存为 `sample.yml`。
```yaml
a: cat
```
```bash
mihomo yq 'filename' sample.yml
```
```yaml
sample.yml
```
**读取文件索引**
保存为 `sample.yml`。
```yaml
a: cat
```
```bash
mihomo yq 'file_index' sample.yml
```
```yaml
0
```
**区分两个文件**
保存为 `sample.yml`。
```yaml
a: cat
```
保存为 `another.yml`。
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
**使用简写 `fi`**
保存为 `sample.yml`。
```yaml
a: cat
```
```bash
mihomo yq 'fi' sample.yml
```
```yaml
0
```
[操作符索引](operator-index.md#operator-index) · [目录](index.md#contents)