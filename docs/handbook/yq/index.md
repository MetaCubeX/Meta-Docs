# yq for MetaCubeX

使用 `yq` 在命令行读取、过滤、编辑和合并结构化数据。本指南改编自 [Mike Farah 的 yq v4 文档](https://mikefarah.gitbook.io/yq/)，面向 `github.com/metacubex/yq`，涵盖该分支默认构建中的格式、命令和操作符。

## 目录 {: #contents }

- [快速开始](#quick-start) · [表达式如何工作](#how-expressions-work)
- [命令](commands.md) · [表达式文件](commands.md#expression-files) · [参数参考](commands.md#flag-reference) · [安全](commands.md#security)
- [格式](formats.md) · [输出格式](formats.md#output-formatting) · [前置元数据](formats.md#front-matter)
- [JSON 与 JSON Lines](formats.md#json-and-json-lines) · [Base64](formats.md#base64) · [Base64url](formats.md#base64url) · [URI 编码](formats.md#uri-encoding) · [Shell 变量](formats.md#shell-variables)
- [实用配方](recipes.md) · [技巧与排错](tips.md)
- [操作符索引](operator-index.md) · [操作符](operators-traverse.md) · [来源与许可](#sources-and-licence)

## 快速开始 {: #quick-start }

从该分支的检出目录构建，需使用 Go 1.20.14 或兼容的更新工具链。在该目录运行 `./yq`，或将二进制文件放入 `PATH`。

```bash
go build -o yq .
./yq --help
```

将以下内容保存为 `fruit.yml`，供后续示例使用。

```yaml
root:
  items:
    - name: apple
      type: fruit
    - name: carrot
      type: vegetable
    - name: banana
      type: fruit
```

```bash
# 读取单个字段
yq '.root.items[0].name' fruit.yml

# 列出所有水果的名称
yq '.root.items[] | select(.type == "fruit") | .name' fruit.yml

# 输出紧凑的 JSON 数组
yq -o=json -I=0 '[.root.items[].name]' fruit.yml

# 预览修改，将 shell 值作为数据传入
NAME=pear yq '.root.items[0].name = strenv(NAME)' fruit.yml

# 不读取文件而创建文档
yq -n '.root.items[0] = {"name": "apple", "type": "fruit"}'
```

编辑结果默认输出到标准输出。确认结果后加上 `-i` 可替换第一个输入文件。用 `>` 将输出重定向到输入文件路径，可能在 yq 读取前就截断该文件。要在副本上试运行原地编辑，请在临时目录中执行以下命令。

```bash
cp fruit.yml edited.yml
NAME=pear yq -i '.root.items[0].name = strenv(NAME)' edited.yml
yq '.root.items[0].name' edited.yml
```

**阅读示例。** 示例使用 Bash 引号规则。单引号保护表达式不被 shell 解释，表达式内的双引号表示字符串字面量。单独的 `-` 表示读取标准输入。在格式示例、配方和操作符参考中，每条命令后的代码块显示去除终端颜色后的输出。错误和随变量变化的结果会标注说明。诊断类警告（包括旧版合并行为的警告）已省略。运行某示例前，请将其中用到的具名输入文件保存到临时目录。每个示例都从全新输入开始。

## 表达式如何工作 {: #how-expressions-work }

表达式处理一串节点。每个节点都有值，还可携带键、父节点、路径、YAML 标签、注释和源码位置。点号 `.` 表示当前节点，管道 `|` 将一步操作的结果传给下一步。

以下追踪快速开始中针对 `fruit.yml` 的查询过程。

| 步骤 | 此时的表达式 | 传递到下一步的内容 |
| --- | --- | --- |
| 开始 | `.` | 一个文档 |
| 遍历 | `.root.items` | 一个包含三个映射的数组 |
| 迭代 | `.[]` | 三个独立的映射 |
| 过滤 | `select(.type == "fruit")` | apple 和 banana 两个映射 |
| 读取 | `.name` | 两个字符串 `apple` 和 `banana` |

用方括号包裹管道，可将其结果收集为一个数组。

```bash
yq '[.root.items[] | select(.type == "fruit") | .name]' fruit.yml
```

```yaml
- apple
- banana
```

### 选择赋值方式 {: #choosing-an-assignment }

在 `.a = .b` 中，等号两边看到的都是赋值的输入，同级节点 `.b` 的值被复制到 `.a`。在 `.a |= .b` 中，右侧对每个目标单独运行，因此读取的是 `.a.b`。若要基于原值进行转换，请使用 `|=`。

```bash
printf '%s\n' 'a: {b: inner}' 'b: outer' | yq '.a = .b' -
# a: outer
# b: outer

printf '%s\n' 'a: {b: inner}' 'b: outer' | yq '.a |= .b' -
# a: inner
# b: outer
```

管道优先级较低。下面第一条命令中，赋值只作用于筛选出的映射；第二条中，括号使整个筛选结果成为赋值的目标，结果包含文档中的每一项。使用 `-i` 时这一区别尤其重要。

```bash
yq '.root.items[] | select(.name == "apple") | .name = "pear"' fruit.yml
yq '(.root.items[] | select(.name == "apple") | .name) = "pear"' fruit.yml
```

使用 [with](operators-update.md#with) 可对同一选中节点做多处修改，使用 [variables](operators-system.md#variables) 可让文档的其他部分保持在作用域内。

## 来源与许可 {: #sources-and-licence }

改编自 [Mike Farah 及贡献者的 yq v4](https://mikefarah.gitbook.io/yq/)。示例反映 MetaCubeX 分支中的命令和测试场景，适用项目的 [MIT 许可](https://github.com/metacubex/yq/blob/meta-v4.55.1/LICENSE)。
