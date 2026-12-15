# yq for MetaCubeX

Use `yq` to read, filter, edit and combine structured data from the command line.
This guide adapts [Mike Farah's yq v4 documentation](https://mikefarah.gitbook.io/yq/)
to `github.com/metacubex/yq`. It covers the formats, commands and operators in the
default build of this fork.

## Contents {: #contents }

- [Quick start](#quick-start) · [How expressions work](#how-expressions-work)
- [Commands](commands.md) · [Expression files](commands.md#expression-files) · [Flag reference](commands.md#flag-reference) · [Security](commands.md#security)
- [Formats](formats.md) · [Output formatting](formats.md#output-formatting) · [Front matter](formats.md#front-matter)
- [JSON and JSON Lines](formats.md#json-and-json-lines) · [Base64](formats.md#base64) · [Base64url](formats.md#base64url) · [URI encoding](formats.md#uri-encoding) · [Shell variables](formats.md#shell-variables)
- [Recipes](recipes.md) · [Tips and troubleshooting](tips.md)
- [Operator index](operator-index.md) · [Operators](operators-traverse.md) · [Sources and licence](#sources-and-licence)

## Quick start

Build from a checkout of this fork with Go 1.20.14 or a compatible newer toolchain.
Run `./yq` from that directory, or put the binary on your `PATH`.

```bash
go build -o yq .
./yq --help
```

Save this document as `fruit.yml` for the next few examples.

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
# Read one field
yq '.root.items[0].name' fruit.yml

# List the names of all fruit
yq '.root.items[] | select(.type == "fruit") | .name' fruit.yml

# Print a compact JSON array
yq -o=json -I=0 '[.root.items[].name]' fruit.yml

# Preview a change, passing a shell value as data
NAME=pear yq '.root.items[0].name = strenv(NAME)' fruit.yml

# Create a document without reading a file
yq -n '.root.items[0] = {"name": "apple", "type": "fruit"}'
```

Edits go to standard output by default. Add `-i` to replace the first input file
after checking the result. Redirecting output to the input path with `>` can truncate
the file before yq reads it. To try an in-place edit on a copy, run the following
in a scratch directory.

```bash
cp fruit.yml edited.yml
NAME=pear yq -i '.root.items[0].name = strenv(NAME)' edited.yml
yq '.root.items[0].name' edited.yml
```

**Reading the examples.** The examples use Bash quoting. Single quotes protect the
expression from the shell. Double quotes inside an expression mark string literals.
A lone `-` reads standard input. In the format examples, recipes and operator reference,
the block after each command shows its output with terminal colours removed.
Errors and variable results are labelled. Diagnostic warnings, including warnings
about legacy merge behaviour, are omitted. Save any named inputs in a scratch
directory before running that example. Each example starts with fresh inputs.

## How expressions work

An expression processes a sequence of nodes. Each node has a value and can also
carry a key, a parent, a path, a YAML tag, comments and a source location. The dot
`.` means the current node. A pipe `|` passes the results of one operation to the next.

Follow the query from the quick start through `fruit.yml`.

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

## Sources and licence

Adapted from [yq v4 by Mike Farah and contributors](https://mikefarah.gitbook.io/yq/).
The examples reflect the commands and test scenarios in the MetaCubeX fork.
The project's [MIT licence](https://github.com/metacubex/yq/blob/meta-v4.55.1/LICENSE) applies.
