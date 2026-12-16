# yq for mihomo

使用 `yq` 在命令行读取、过滤、编辑和合并结构化数据。本指南面向 mihomo 集成的 yq。

## 基本用法 {: #basic-usage }

mihomo 官方二进制内置了 `yq` 子命令，直接用 `mihomo yq` 调用即可，无需另行安装 yq。下例把表达式作为第一个参数传给 `mihomo yq`；末尾的 `-` 表示从标准输入读取。

读取配置时，把字段名作为表达式。下例读取 `port` 的值：

```bash
mihomo yq '.port' - <<'YAML'
port: 7890
mode: rule
YAML
```

输出：

```yaml
7890
```

修改配置时，用 `=` 给字段赋新值。下例把 `port` 改为 7891，结果写到标准输出：

```bash
mihomo yq '.port = 7891' - <<'YAML'
port: 7890
mode: rule
YAML
```

输出：

```yaml
port: 7891
mode: rule
```

要直接修改配置文件，把文件名作为最后一个参数，并加 `-i` 原地写回：

```bash
mihomo yq -i '.port = 7891' config.yaml
```

可用 `mihomo yq --help` 查看全部参数。更多用法见下方目录。

## 目录 {: #contents }

- [命令](commands.md) · [表达式文件](commands.md#expression-files) · [参数参考](commands.md#flag-reference) · [安全](commands.md#security)
- [格式](formats.md) · [输出格式](formats.md#output-formatting) · [前置元数据](formats.md#front-matter)
- [JSON 与 JSON Lines](formats.md#json-and-json-lines) · [Base64](formats.md#base64) · [Base64url](formats.md#base64url) · [URI 编码](formats.md#uri-encoding) · [Shell 变量](formats.md#shell-variables)
- [实用配方](recipes.md) · [技巧与排错](tips.md)
- [操作符索引](operator-index.md) · [操作符](operators-traverse.md)
