# yq for mihomo

使用 `yq` 在命令行读取、过滤、编辑和合并结构化数据。本指南面向 mihomo 集成的 yq。

## 基本用法 {: #basic-usage }

下面的表达式读取标准输入中的 YAML，选出 `name` 为 `Foo` 的条目。命令末尾的 `-` 表示从标准输入读取。

```bash
yq '.[] | select(.name == "Foo")' - <<'YAML'
- name: Foo
  numBuckets: 0
- name: Bar
  numBuckets: 0
YAML
```

输出：

```yaml
name: Foo
numBuckets: 0
```

## 目录 {: #contents }

- [命令](commands.md) · [表达式文件](commands.md#expression-files) · [参数参考](commands.md#flag-reference) · [安全](commands.md#security)
- [格式](formats.md) · [输出格式](formats.md#output-formatting) · [前置元数据](formats.md#front-matter)
- [JSON 与 JSON Lines](formats.md#json-and-json-lines) · [Base64](formats.md#base64) · [Base64url](formats.md#base64url) · [URI 编码](formats.md#uri-encoding) · [Shell 变量](formats.md#shell-variables)
- [实用配方](recipes.md) · [技巧与排错](tips.md)
- [操作符索引](operator-index.md) · [操作符](operators-traverse.md)
