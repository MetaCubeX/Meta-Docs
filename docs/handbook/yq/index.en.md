# yq for mihomo

Use `yq` to read, filter, edit and combine structured data from the command line.
This guide is for the yq integrated in mihomo.

## Basic usage {: #basic-usage }

To read a setting, pass its key to yq as the expression. The example below reads the value of `port`; the trailing `-` means standard input.

```bash
yq '.port' - <<'YAML'
port: 7890
mode: rule
YAML
```

Output:

```yaml
7890
```

To change a setting, assign a new value with `=`. The example below sets `port` to 7891 and writes the result to standard output. Add `-i` to update the file in place once the result is correct.

```bash
yq '.port = 7891' - <<'YAML'
port: 7890
mode: rule
YAML
```

Output:

```yaml
port: 7891
mode: rule
```

## Contents {: #contents }

- [Commands](commands.md) · [Expression files](commands.md#expression-files) · [Flag reference](commands.md#flag-reference) · [Security](commands.md#security)
- [Formats](formats.md) · [Output formatting](formats.md#output-formatting) · [Front matter](formats.md#front-matter)
- [JSON and JSON Lines](formats.md#json-and-json-lines) · [Base64](formats.md#base64) · [Base64url](formats.md#base64url) · [URI encoding](formats.md#uri-encoding) · [Shell variables](formats.md#shell-variables)
- [Recipes](recipes.md) · [Tips and troubleshooting](tips.md)
- [Operator index](operator-index.md) · [Operators](operators-traverse.md)
