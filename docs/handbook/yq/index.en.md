# yq for mihomo

Use `yq` to read, filter, edit and combine structured data from the command line.
This guide is for the yq integrated in mihomo.

## Basic usage {: #basic-usage }

The expression below reads YAML from standard input and selects the entry whose `name` is `Foo`. The trailing `-` tells yq to read from standard input.

```bash
yq '.[] | select(.name == "Foo")' - <<'YAML'
- name: Foo
  numBuckets: 0
- name: Bar
  numBuckets: 0
YAML
```

Output:

```yaml
name: Foo
numBuckets: 0
```

## Contents {: #contents }

- [Commands](commands.md) · [Expression files](commands.md#expression-files) · [Flag reference](commands.md#flag-reference) · [Security](commands.md#security)
- [Formats](formats.md) · [Output formatting](formats.md#output-formatting) · [Front matter](formats.md#front-matter)
- [JSON and JSON Lines](formats.md#json-and-json-lines) · [Base64](formats.md#base64) · [Base64url](formats.md#base64url) · [URI encoding](formats.md#uri-encoding) · [Shell variables](formats.md#shell-variables)
- [Recipes](recipes.md) · [Tips and troubleshooting](tips.md)
- [Operator index](operator-index.md) · [Operators](operators-traverse.md)
