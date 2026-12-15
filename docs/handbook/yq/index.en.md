# yq for mihomo

Use `yq` to read, filter, edit and combine structured data from the command line.
This guide is for the yq integrated in mihomo.

## Contents {: #contents }

- [How expressions work](#how-expressions-work)
- [Commands](commands.md) · [Expression files](commands.md#expression-files) · [Flag reference](commands.md#flag-reference) · [Security](commands.md#security)
- [Formats](formats.md) · [Output formatting](formats.md#output-formatting) · [Front matter](formats.md#front-matter)
- [JSON and JSON Lines](formats.md#json-and-json-lines) · [Base64](formats.md#base64) · [Base64url](formats.md#base64url) · [URI encoding](formats.md#uri-encoding) · [Shell variables](formats.md#shell-variables)
- [Recipes](recipes.md) · [Tips and troubleshooting](tips.md)
- [Operator index](operator-index.md) · [Operators](operators-traverse.md)

## How expressions work

An expression processes a sequence of nodes. Each node has a value and can also
carry a key, a parent, a path, a YAML tag, comments and a source location. The dot
`.` means the current node. A pipe `|` passes the results of one operation to the next.

Follow the query through `fruit.yml`.

| Step | Expression at this step | What reaches the next step |
| --- | --- | --- |
| Start | `.` | One document |
| Traverse | `.root.items` | One array of three maps |
| Iterate | `.[]` | Three separate maps |
| Filter | `select(.type == "fruit")` | The apple and banana maps |
| Read | `.name` | Two strings, `apple` and `banana` |

Wrap the pipeline in square brackets to collect its results into one array.

```bash
yq '[.root.items[] | select(.type == "fruit") | .name]' fruit.yml
```

```yaml
- apple
- banana
```

### Choosing an assignment {: #choosing-an-assignment }

In `.a = .b` both sides see the input to the assignment. The value of the sibling
`.b` is copied to `.a`. In `.a |= .b` the right side runs separately on each target,
so it reads `.a.b`. Use `|=` when transforming the previous value.

```bash
printf '%s\n' 'a: {b: inner}' 'b: outer' | yq '.a = .b' -
# a: outer
# b: outer

printf '%s\n' 'a: {b: inner}' 'b: outer' | yq '.a |= .b' -
# a: inner
# b: outer
```

Pipes have low precedence. In the first command below the assignment receives
only the selected map. In the second, the parentheses make the whole selection
the target of the assignment. The result includes every item in the document.
This distinction matters especially with `-i`.

```bash
yq '.root.items[] | select(.name == "apple") | .name = "pear"' fruit.yml
yq '(.root.items[] | select(.name == "apple") | .name) = "pear"' fruit.yml
```

Use [with](operators-update.md#with) to make several changes to the same selected node, or
[variables](operators-system.md#variables) to keep another part of the document in scope.
