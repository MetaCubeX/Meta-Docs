# yq for MetaCubeX
## 技巧与排错 {: #tips-and-troubleshooting }
### 在脚本中校验输入 {: #validate-input-in-a-script }
单个字符串就是合法的 YAML。当应用程序期待映射或序列时，请显式检查其形状。对于单个文档，`-e` 可让退出状态用于 `if` 语句。
```bash
yq -e 'kind == "map" or kind == "seq"' fruit.yml > /dev/null
```
对于流，只要有一个真值结果就满足 `-e` 检查。若要要求每个文档都满足条件，请收集所有文档并应用 `all_c`。如果空集合也应视为失败，请同时检查长度。
```bash
yq ea -e '[.] | (length > 0 and all_c(kind == "map" or kind == "seq"))' files/*.yml > /dev/null
```
用 [has](operators-select.md#has) 区分缺失的键与被显式设为 null 的键。用 [error](operators-select.md#error) 报告检查失败并给出具体消息。
### 将结果读入 Bash {: #read-results-into-bash }
对于简单字符串，Bash 4.4 或更高版本可以按 NUL 分割。这也会保留内嵌的换行和空格。
```bash
mapfile -d '' -t names < <(yq -0 '.root.items[].name' fruit.yml)
printf '%s\n' "${names[1]}"
```
对于映射，每行输出一个紧凑的 JSON 对象。`read -r` 会保留反斜杠。
```bash
while IFS= read -r item; do
  printf '%s\n' "$item" | yq -p=json -o=yaml '.name' -
done < <(yq -o=json -I=0 '.root.items[]' fruit.yml)
```
### 保留引号和末尾换行 {: #preserve-quotes-and-trailing-newlines }
通过环境传递字符串值，可将 shell 引号与 yq 语法分开处理。Bash 的命令替换会去掉末尾的换行。构建多行变量时，`printf -v` 会保留它们。
```bash
VAL='.a | "quoted"' yq -n '.literal = strenv(VAL)'
printf -v message 'apple\npear\n'
MSG="$message" yq -n '.text = strenv(MSG)'
```
最后一条命令会打印一个带末尾换行的字面块。
```yaml
text: |
  apple
  pear
```
在 Windows PowerShell 中，向原生命令传递嵌套引号取决于 PowerShell 版本。使用环境变量或 `--from-file` 可以避免该问题。
```powershell
$env:FRUIT_NAME = 'A "quoted" name'
yq -n '.name = strenv(FRUIT_NAME)'
```
### 合并文件还是分别编辑 {: #combine-files-or-edit-them-separately }
用 `yq '.' config/*.yml` 生成 YAML 流，用 `yq ea '[.]' config/*.yml` 生成数组。若要独立编辑每个文件，请为每个文件运行一个实例。例如，检查转换效果后，在工作副本中更新文件。
```bash
find ./config -type f -name '*.yml' -exec yq -i '.enabled = true' {} \;
```
在 Unix 上，Bash 的进程替换可将多个流作为文件名提供。当路径来自另一个文档的内容时，请使用 [load](operators-system.md#load)。
```bash
yq '.name' <(printf 'name: apple\n') <(printf 'name: pear\n')
```
### 追踪和比较变更 {: #trace-and-compare-changes }
要查看合并后的值来自何处，可在合并两个单文档输入之前，用其文件名和行号标注每个值。这会替换显示结果中已有的行注释。
```bash
yq ea '(.. line_comment |= filename + ":" + line) |
  select(fi == 0) * select(fi == 1)' base.yml local.yml
```
对于忽略注释、映射顺序和呈现风格的文本比较，请先规范化两个输入。对于带锚点的 YAML，排序前可考虑 `explode(.)`，因为排序可能把别名移到其定义之前。
```bash
diff -u <(yq -MP '... comments = "" | sort_keys(..)' base.yml) \
        <(yq -MP '... comments = "" | sort_keys(..)' local.yml)
```
### 在自动化中使用该分支 {: #use-the-fork-in-automation }
在包含此检出目录且安装了 Go 的 GitHub Actions Bash 步骤中，从检出目录构建二进制文件。示例使用[快速开始](index.md#quick-start)中的示例文件，将单个数值结果写入步骤的 outputs。
```bash
go build -o ./yq .
count=$(./yq -e '.root.items | length' fruit.yml)
printf 'count=%s\n' "$count" >> "$GITHUB_OUTPUT"
```
### 诊断意外结果 {: #diagnose-unexpected-results }

| 现象 | 检查项 |
| --- | --- |
| 只显示被编辑的片段 | 在整个[赋值目标](index.md#choosing-an-assignment)外加上括号。 |
| 含点的键看起来像路径 | 使用 `.["a.b"]` 或 `.[strenv(KEY)]`。 |
| 默认值替换了 `false` | [alternative](operators-select.md#alternative) 操作符可同时处理 false 和 null。当 false 有意义时，请检查 `has`。 |
| 注释似乎消失了 | 用[注释操作符](operators-advanced.md#comments)检查键及其第一个子节点。对标量可尝试 `-r=false`。 |
| 开头的注释一直跟着文档 | 尝试 `--header-preprocess=false`，让 YAML 解析器把它附加到某个节点。 |
| 数字或布尔值变成了字符串 | 比较 `tag` 和 `kind`。检查输入是否被加了引号或用 `strenv` 读取。 |
| 合并忽略了某个局部值 | 检查[合并键优先级](operators-advanced.md#anchors-and-aliases)并显式选择模式。 |
| 文件可用但相同数据在管道中失败 | 指定 `-p` 和 `-o`。标准输入没有文件扩展名。 |
| 模板被意外展开 | 对表达式中字面的 `\(…)` 使用 `--string-interpolation=false`。 |

要了解更多细节，可运行 `yq --debug-node-info '.root.items[0]' fruit.yml`，或加上 `-v` 在标准错误上跟踪求值过程。