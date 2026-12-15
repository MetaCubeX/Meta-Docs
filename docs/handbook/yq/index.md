# yq for mihomo

使用 `yq` 在命令行读取、过滤、编辑和合并结构化数据。本指南面向 mihomo 集成的 yq。

## 目录 {: #contents }

- [表达式如何工作](#how-expressions-work)
- [命令](commands.md) · [表达式文件](commands.md#expression-files) · [参数参考](commands.md#flag-reference) · [安全](commands.md#security)
- [格式](formats.md) · [输出格式](formats.md#output-formatting) · [前置元数据](formats.md#front-matter)
- [JSON 与 JSON Lines](formats.md#json-and-json-lines) · [Base64](formats.md#base64) · [Base64url](formats.md#base64url) · [URI 编码](formats.md#uri-encoding) · [Shell 变量](formats.md#shell-variables)
- [实用配方](recipes.md) · [技巧与排错](tips.md)
- [操作符索引](operator-index.md) · [操作符](operators-traverse.md)

## 表达式如何工作 {: #how-expressions-work }

表达式处理一串节点。每个节点都有值，还可携带键、父节点、路径、YAML 标签、注释和源码位置。点号 `.` 表示当前节点，管道 `|` 将一步操作的结果传给下一步。

以下追踪针对 `fruit.yml` 的查询过程。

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
