# 命令 {: #commands }
```text
mihomo yq [eval | e] [flags] [expression] [file ...]
mihomo yq eval-all [flags] [expression] [file ...]
mihomo yq ea [flags] [expression] [file ...]
mihomo yq help [command]
```
### 求值 {: #evaluate }
`eval`（别名 `e`）是默认命令。它按文件顺序逐个读取文档：在每个文档上运行表达式、打印结果，再处理下一个。省略表达式时原样打印输入，效果与 `.` 相同。在使用管道输入时，mihomo yq 可以推断出末尾的 `-`。若要在一个由多个文件组成的流中插入标准输入，请显式写出 `-`。
```bash
mihomo yq fruit.yml
mihomo yq e '.root.items | length' fruit.yml
printf '%s\n' 'root: {items: []}' | mihomo yq '.root.items | length' fruit.yml -
mihomo yq eval --help
```
### 求值全部 {: #evaluate-all }
`eval-all`（别名 `ea`）会把每个输入中的所有文档载入内存，并对它们统一运行一个表达式。当某个操作需要同时看到多个文档时请使用它。对于可以独立处理的大型输入，`eval` 占用的内存更少。
```bash
# Merge two single-document files, with local values taking precedence
mihomo yq ea 'select(fi == 0) * select(fi == 1)' base.yml local.yml

# Apply an overlay from standard input
printf '%s\n' 'enabled: true' | mihomo yq ea 'select(fi == 0) * select(fi == 1)' base.yml -

# Fold any number of documents in the order the shell supplies them
mihomo yq ea '. as $doc ireduce ({}; . * $doc)' config/*.yml

# Collect all documents into a single array
mihomo yq ea '[.]' base.yml local.yml
```
`fi` 是[文件索引](operators-system.md#file-operators)，`di` 是文件中的[文档索引](operators-system.md#document-index)。两个文件可以各有一个 `di == 0` 的文档。对于一系列叠加覆盖操作，请使用 [reduce](operators-update.md#reduce)。[合并选项](operators-aggregate.md#multiply-and-merge)用于控制数组、新字段和自定义标签的处理方式。
### 表达式文件 {: #expression-files }
将较长的表达式保存为 `edit.yq`。可以把它拆成多行，并在字符串之外用 `#` 添加注释。
```text
# Keep the original document and update only fruit.
with(.root.items[] | select(.type == "fruit");
  .name |= upcase |
  .name style = "double"
)
```
```bash
mihomo yq --from-file edit.yq fruit.yml
mihomo yq edit.yq fruit.yml
```
如果第一个参数是以 `.yq` 结尾的既有文件，它会被当作表达式文件。在 Unix 上，独立脚本可以以 `#!/usr/bin/env yq` 开头，并用 `chmod +x edit.yq` 设为可执行。请保留 `.yq` 后缀。当表达式看起来像一个已有文件名时，请使用 `--expression`。对于以短横线开头的位置参数，请在它前面加上 `--`，例如 `mihomo yq -n -- '-1 + 2'`。
### 参数参考 {: #flag-reference }
布尔参数接受 `=true` 或 `=false`。用 `mihomo yq --help` 查看当前二进制文件支持的选项，用 `mihomo yq help eval-all` 查看特定命令的帮助。

| 选项 | 作用 |
| --- | --- |
| `-h`, `--help` | 打印帮助。 |
| `-V`, `--version` | 打印版本信息。 |
| `-v`, `--verbose` | 将详细诊断信息写入标准错误。 |
| `--debug-node-info` | 检查节点及其元数据。 |
| `--expression EXPR` | 显式设置表达式。 |
| `--from-file FILE` | 从文件读取表达式。 |
| `-n`, `--null-input` | 无输入时求值。省略文件名。 |
| `-i`, `--inplace` | 用输出替换第一个指定文件。第一个输入必须是文件。 |
| `-e`, `--exit-status` | 若没有结果，或所有结果均为 null 或 false，则以状态码 1 退出。 |
| `-p`, `--input-format FORMAT` | 选择解码器。默认为 `auto`。 |
| `-o`, `--output-format FORMAT` | 选择编码器。默认为 `auto`。用 `-o=json` 代替已弃用的 `-j` 或 `--tojson`。 |
| `-f`, `--front-matter MODE` | `extract` 或 `process` 第一个输入的 YAML 头部。 |
| `-I`, `--indent N` | 设置缩进。默认为 2 个空格。设为 0 可输出紧凑 JSON。 |
| `-P`, `--prettyPrint` | 重置 YAML 样式，等同于 `... style = ""`。 |
| `-r`, `--unwrapScalar` | 打印标量值时不带引号、颜色或注释。对 YAML 默认开启。 |
| `-C`, `--colors` | 强制彩色输出。 |
| `-M`, `--no-colors` | 关闭彩色输出。 |
| `-N`, `--no-doc` | 不输出 YAML 文档分隔符。 |
| `-0`, `--nul-output` | 用 NUL 分隔结果。若解包后的标量包含 NUL 则报错。 |
| `-c`, `--yaml-compact-seq-indent` | 把序列标记 `- ` 计入缩进的一部分。 |
| `--header-preprocess` | 在求值前收集开头的注释和分隔符。默认开启。 |
| `--yaml-fix-merge-anchor-to-spec` | 使用修正后的合并键优先级。mihomo 集成的 mihomo yq 默认关闭。 |
| `--string-interpolation` | 对表达式字符串中的 `\(expression)` 求值。默认开启。 |
| `--shell-key-separator TEXT` | 用此文本连接 shell 变量路径的各个部分。默认为 `_`。 |
| `--security-disable-env-ops` | 禁用 `env`、`strenv` 和 `envsubst`。 |
| `--security-disable-file-ops` | 禁用文件加载操作符。 |
| `--security-enable-system-operator` | 允许 `system` 运行外部程序。默认关闭。 |
| `--security-force-never-escape-shell-output` | 配合 `-o=shell -r` 使用时不转义值。用于 shell 执行时不安全。 |

### 安全 {: #security }
把表达式当作代码对待。用 `strenv` 或作为输入数据传入用户提供的值。对于字段名，使用形如 `.[strenv(KEY)]` 的动态键。仅对可信表达式使用 `eval(strenv(EXPR))`。
```bash
KEY=name mihomo yq '.root.items[0][strenv(KEY)]' fruit.yml
mihomo yq --security-disable-env-ops --security-disable-file-ops '.root.items' fruit.yml
```
对[环境变量](operators-system.md#environment-variables)和[文件加载](operators-system.md#load)操作符的限制，不影响命令行文件处理、表达式文件和 `-i`。已启用的 [system](operators-system.md#system) 操作符可以用进程自身的权限和环境运行程序。处理不受信任的表达式时应保持其禁用状态。在脚本中使用 shell 输出前，请先以文本形式检查它。