# yq for mihomo

Use `yq` to read, filter, edit and combine structured data from the command line.
This guide is for the yq integrated in mihomo.

## Basic usage {: #basic-usage }

The official mihomo binary has a built-in `yq` subcommand — invoke it as `mihomo yq`, no separate yq installation needed. Pass the expression as the first argument to `mihomo yq`; the trailing `-` means standard input.

To read a setting, pass its key as the expression. The example below reads the value of `port`:

```bash
mihomo yq '.port' - <<'YAML'
port: 7890
mode: rule
YAML
```

Output:

```yaml
7890
```

To change a setting, assign a new value with `=`. The example below sets `port` to 7891 and writes the result to standard output:

```bash
mihomo yq '.port = 7891' - <<'YAML'
port: 7890
mode: rule
YAML
```

Output:

```yaml
port: 7891
mode: rule
```

To edit a config file directly, give the filename as the last argument with `-i` to write back in place:

```bash
mihomo yq -i '.port = 7891' config.yaml
```

Run `mihomo yq --help` to see all flags. See the contents below for more.

## Contents {: #contents }

- [Commands](commands.md) · [Expression files](commands.md#expression-files) · [Flag reference](commands.md#flag-reference) · [Security](commands.md#security)
- [Formats](formats.md) · [Output formatting](formats.md#output-formatting) · [Front matter](formats.md#front-matter)
- [JSON and JSON Lines](formats.md#json-and-json-lines) · [Base64](formats.md#base64) · [Base64url](formats.md#base64url) · [URI encoding](formats.md#uri-encoding) · [Shell variables](formats.md#shell-variables)
- [Recipes](recipes.md) · [Tips and troubleshooting](tips.md)
- [Operator index](operator-index.md) · [Operators](operators-traverse.md)
