# Commands {: #commands }

```text
mihomo yq [eval | e] [flags] [expression] [file ...]
mihomo yq eval-all [flags] [expression] [file ...]
mihomo yq ea [flags] [expression] [file ...]
mihomo yq help [command]
```

### Evaluate {: #evaluate }

`eval` (alias `e`) is the default. It reads each document in file order, runs
the expression on that document and prints the results before moving on.
Omitting the expression prints the input, like `.`. With piped input, mihomo yq can
infer a final `-`. Use an explicit `-` to place a stream among other files.

```bash
mihomo yq fruit.yml
mihomo yq e '.root.items | length' fruit.yml
printf '%s\n' 'root: {items: []}' | mihomo yq '.root.items | length' fruit.yml -
mihomo yq eval --help
```

### Evaluate all {: #evaluate-all }

`eval-all` (alias `ea`) loads every document from every input into memory and
runs one expression across them. Use it when an operation needs to see multiple
documents. For large inputs that can be handled independently, `eval` uses less memory.

```bash
# Merge two single-document files, with local values taking precedence
mihomo yq ea 'select(fi == 0) * select(fi == 1)' base.yml local.yml

# Apply an overlay from standard input
printf '%s\n' 'enabled: true' | mihomo yq ea 'select(fi == 0) * select(fi == 1)' base.yml -

# Fold any number of documents in the order the shell supplies them
mihomo yq ea '. as $doc ireduce ({}; . * $doc)' config/*.yml

# Collect all documents into a single array
mihomo yq ea '[.]' base.yml local.yml
```

`fi` is the [file index](operators-system.md#file-operators) and `di` is the
[document index](operators-system.md#document-index) within a file. Two files can each have a
document with `di == 0`. Use [reduce](operators-update.md#reduce) for a series of overlays.
The [merge options](operators-aggregate.md#multiply-and-merge) control arrays, new fields and custom tags.

### Expression files {: #expression-files }

Save a long expression as `edit.yq`. Break it over several lines and use `#`
for comments outside strings.

```text
# Keep the original document and update only fruit.
with(.root.items[] | select(.type == "fruit");
  .name |= upcase |
  .name style = "double"
)
```

```bash
mihomo yq --from-file edit.yq fruit.yml
mihomo yq edit.yq fruit.yml
```

An existing first argument ending in `.yq` is treated as an expression file.
On Unix, a standalone script can start with `#!/usr/bin/env yq` and be made
executable with `chmod +x edit.yq`. Keep the `.yq` suffix. Use `--expression`
when an expression looks like an existing filename. Put `--` before positional
arguments beginning with a dash, as in `mihomo yq -n -- '-1 + 2'`.

### Flag reference {: #flag-reference }

Boolean flags accept `=true` or `=false`. Use `mihomo yq --help` for the options in
your binary and `mihomo yq help eval-all` for command-specific help.

| Option | Effect |
| --- | --- |
| `-h`, `--help` | Print help. |
| `-V`, `--version` | Print version information. |
| `-v`, `--verbose` | Write detailed diagnostics to standard error. |
| `--debug-node-info` | Inspect nodes and their metadata. |
| `--expression EXPR` | Set the expression explicitly. |
| `--from-file FILE` | Read the expression from a file. |
| `-n`, `--null-input` | Evaluate without input. Omit filenames. |
| `-i`, `--inplace` | Replace the first named file with the output. The first input must be a file. |
| `-e`, `--exit-status` | Exit with status 1 if there are no results or all results are null or false. |
| `-p`, `--input-format FORMAT` | Choose a decoder. Defaults to `auto`. |
| `-o`, `--output-format FORMAT` | Choose an encoder. Defaults to `auto`. Use `-o=json` in place of the deprecated `-j` or `--tojson`. |
| `-f`, `--front-matter MODE` | `extract` or `process` the YAML header of the first input. |
| `-I`, `--indent N` | Set indentation. Defaults to 2 spaces. Use 0 for compact JSON. |
| `-P`, `--prettyPrint` | Reset YAML styles, equivalent to `... style = ""`. |
| `-r`, `--unwrapScalar` | Print scalar values without quotes, colours or comments. On by default for YAML. |
| `-C`, `--colors` | Force colour output. |
| `-M`, `--no-colors` | Turn off colour output. |
| `-N`, `--no-doc` | Suppress YAML document separators. |
| `-0`, `--nul-output` | Delimit results with NUL. An unwrapped scalar containing NUL causes an error. |
| `-c`, `--yaml-compact-seq-indent` | Count the sequence marker `- ` as part of the indentation. |
| `--header-preprocess` | Collect leading comments and separators before evaluation. On by default. |
| `--yaml-fix-merge-anchor-to-spec` | Use the corrected merge key precedence. Off by default in the mihomo yq integrated in mihomo. |
| `--string-interpolation` | Evaluate `\(expression)` in expression strings. On by default. |
| `--shell-key-separator TEXT` | Join shell variable path components with this text. Defaults to `_`. |
| `--security-disable-env-ops` | Disable `env`, `strenv` and `envsubst`. |
| `--security-disable-file-ops` | Disable file loading operators. |
| `--security-enable-system-operator` | Allow `system` to run external programs. Off by default. |
| `--security-force-never-escape-shell-output` | With `-o=shell -r`, suppress value escaping. Unsafe for shell execution. |

### Security {: #security }

Treat expressions as code. Pass user values with `strenv` or as input data.
Use a dynamic key such as `.[strenv(KEY)]` for a field name. Reserve
`eval(strenv(EXPR))` for expressions you trust.

```bash
KEY=name mihomo yq '.root.items[0][strenv(KEY)]' fruit.yml
mihomo yq --security-disable-env-ops --security-disable-file-ops '.root.items' fruit.yml
```

The restrictions on [environment](operators-system.md#environment-variables) and [file loading](operators-system.md#load)
operators leave command-line file handling, expression files and `-i` available.
An enabled [system](operators-system.md#system) operator can run programs with the process’s own
permissions and environment. Keep it disabled when processing untrusted expressions.
Review shell output as text before using it in a script.
