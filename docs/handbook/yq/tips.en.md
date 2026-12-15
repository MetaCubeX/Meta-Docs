# yq for MetaCubeX

## Tips and troubleshooting {: #tips-and-troubleshooting }

### Validate input in a script {: #validate-input-in-a-script }

A single string is valid YAML. When an application expects a map or sequence,
test the shape explicitly. For one document, `-e` makes the exit status usable
in an `if` statement.

```bash
yq -e 'kind == "map" or kind == "seq"' fruit.yml > /dev/null
```

For a stream, one truthy result satisfies the `-e` check.
To require the condition for every document, collect the documents and apply
`all_c`. Check the length too if an empty collection should fail.

```bash
yq ea -e '[.] | (length > 0 and all_c(kind == "map" or kind == "seq"))' files/*.yml > /dev/null
```

Use [has](operators-select.md#has) to distinguish a missing key from one explicitly set to null.
Use [error](operators-select.md#error) to report a failed check with a specific message.

### Read results into Bash {: #read-results-into-bash }

For simple strings, Bash 4.4 or later can split on NUL. This also preserves
embedded newlines and spaces.

```bash
mapfile -d '' -t names < <(yq -0 '.root.items[].name' fruit.yml)
printf '%s\n' "${names[1]}"
```

For maps, emit one compact JSON object per line. `read -r` preserves backslashes.

```bash
while IFS= read -r item; do
  printf '%s\n' "$item" | yq -p=json -o=yaml '.name' -
done < <(yq -o=json -I=0 '.root.items[]' fruit.yml)
```

### Preserve quotes and trailing newlines {: #preserve-quotes-and-trailing-newlines }

Pass string values through the environment to keep shell quoting separate from
yq syntax. Bash command substitution strips trailing newlines. `printf -v`
preserves them when building a multi-line variable.

```bash
VAL='.a | "quoted"' yq -n '.literal = strenv(VAL)'
printf -v message 'apple\npear\n'
MSG="$message" yq -n '.text = strenv(MSG)'
```

The last command prints a literal block with a final newline.

```yaml
text: |
  apple
  pear
```

In Windows PowerShell, passing nested quotes to native commands depends on the
PowerShell version. An environment variable or `--from-file` avoids that issue.

```powershell
$env:FRUIT_NAME = 'A "quoted" name'
yq -n '.name = strenv(FRUIT_NAME)'
```

### Combine files or edit them separately {: #combine-files-or-edit-them-separately }

Use `yq '.' config/*.yml` for a YAML stream and `yq ea '[.]' config/*.yml` for
an array. To edit each file independently, run one instance per file. For example,
after reviewing the transformation, update the files in a working copy.

```bash
find ./config -type f -name '*.yml' -exec yq -i '.enabled = true' {} \;
```

On Unix, Bash process substitution supplies multiple streams as filenames. Use
[load](operators-system.md#load) when a path comes from the contents of another document.

```bash
yq '.name' <(printf 'name: apple\n') <(printf 'name: pear\n')
```

### Trace and compare changes {: #trace-and-compare-changes }

To see where a merged value came from, annotate each value with its filename
and line before merging two single-document inputs. This replaces existing line
comments in the displayed result.

```bash
yq ea '(.. line_comment |= filename + ":" + line) |
  select(fi == 0) * select(fi == 1)' base.yml local.yml
```

For a text comparison that ignores comments, map order and presentation styles,
normalise both inputs first. For YAML with anchors, consider `explode(.)` before
sorting because a sort can move an alias before its definition.

```bash
diff -u <(yq -MP '... comments = "" | sort_keys(..)' base.yml) \
        <(yq -MP '... comments = "" | sort_keys(..)' local.yml)
```

### Use the fork in automation {: #use-the-fork-in-automation }

In a GitHub Actions Bash step with this checkout and Go available, build the
binary from the checkout. The example writes a single numeric result to the
step’s outputs using the sample file from [Quick start](index.md#quick-start).

```bash
go build -o ./yq .
count=$(./yq -e '.root.items | length' fruit.yml)
printf 'count=%s\n' "$count" >> "$GITHUB_OUTPUT"
```

### Diagnose unexpected results {: #diagnose-unexpected-results }

| Symptom | What to check |
| --- | --- |
| Only the edited fragment appears | Put parentheses around the entire [assignment target](index.md#choosing-an-assignment). |
| A key containing a dot looks like a path | Use `.["a.b"]` or `.[strenv(KEY)]`. |
| A default replaces `false` | The [alternative](operators-select.md#alternative) operator handles both false and null. Test `has` when false is meaningful. |
| A comment seems to have disappeared | Inspect the key and the first child with [comment operators](operators-advanced.md#comments). Try `-r=false` for a scalar. |
| A leading comment stays with the document | Try `--header-preprocess=false` to let the YAML parser attach it to a node. |
| A number or boolean becomes a string | Compare `tag` and `kind`. Check whether the input was quoted or read with `strenv`. |
| A merge ignores a local value | Check the [merge key precedence](operators-advanced.md#anchors-and-aliases) and choose the mode explicitly. |
| A file works but the same data fails in a pipe | Specify `-p` and `-o`. Standard input has no filename extension. |
| A template is expanded unexpectedly | Use `--string-interpolation=false` for literal `\(…)` in expressions. |

For more detail, run `yq --debug-node-info '.root.items[0]' fruit.yml` or
add `-v` to trace evaluation on standard error.
