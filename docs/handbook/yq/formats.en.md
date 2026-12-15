# yq for MetaCubeX

## Formats {: #formats }

| Format and aliases | Read | Write | Typical use |
| --- | --- | --- | --- |
| `auto`, `a` | Yes | Yes | Choose a format from the first input filename. |
| `yaml`, `y`, `yml` | Yes | Yes | YAML documents, including streams separated by `---`. |
| `json`, `j` | Yes | Yes | JSON values and streams of consecutive JSON values. |
| `base64` | Yes | Yes | Text using the standard Base64 alphabet. |
| `base64url` | Yes | Yes | Text using the URL-safe Base64 alphabet. |
| `uri` | Yes | Yes | A URL query component. |
| `shell`, `s`, `sh` | No | Yes | Shell variable assignments. |

With both formats on `auto`, yq uses the first input’s recognised extension for
both directions. Standard input and unknown extensions default to YAML. All files
in a command share one decoder. With an explicit `-p` and automatic output, this
fork writes YAML for compatibility and may warn on standard error. Set both
flags to make conversion predictable, especially for `.ndjson` and `.jsonl` files.

```bash
yq -p=yaml -o=json '.' fruit.yml
yq -p=json -o=yaml -P '.' data.json
yq -p=json -o=json -I=0 '.' events.ndjson
```

Use [encode and decode](operators-string.md#encode-and-decode) operators when the encoded data
is inside a field.

### Output formatting {: #output-formatting }

Colour is automatic for a terminal. Use `-C` for a colour-aware pager and `-M`
for plain text. YAML round trips preserve many comments, quotes, anchors and
styles. Layout and comment placement can change when a document is rewritten.
This fork uses the Go YAML v3 library. Use anchor names such as `&remember_name`, as a dot in
an anchor name can cause a parse error.

```bash
printf '%s\n' '{fruit: [apple, pear]}' | yq -P -I=4 '.' -
```

```yaml
fruit:
    - apple
    - pear
```

The same indentation flag applies to JSON.

```bash
printf '%s\n' '{fruit: [apple, pear]}' | yq -o=json -I=4 '.' -
```

```json
{
    "fruit": [
        "apple",
        "pear"
    ]
}
```

Use `-c` for a compact sequence and `-r=false` to keep a scalar’s style and comment.

```bash
printf '%s\n' '{fruit: [apple, pear]}' | yq -P -c '.' -
```

```yaml
fruit:
- apple
- pear
```

```bash
printf '%s\n' 'fruit: "apple" # ripe' | yq -r=false '.fruit' -
```

```yaml
"apple" # ripe
```

For multi-document YAML, `-N` suppresses the `---` boundaries. Use
[split_doc](operators-advanced.md#split-into-documents) to put each match in a separate document on
the output stream. Use `-0` to preserve multi-line strings as individual shell records.

### Front matter {: #front-matter }

Save this Markdown file as `page.md`.

```markdown
---
title: Orchard
draft: true
---
# Apples

Pick the red ones.
```

`extract` prints just the processed YAML header. `process` also writes the
closing delimiter and the body.

```bash
yq -f=extract '.draft = false' page.md
```

```yaml
---
title: Orchard
draft: false
```

```bash
yq -f=process '.draft = false' page.md
```

```markdown
---
title: Orchard
draft: false
---
# Apples

Pick the red ones.
```

Only the first input is handled as front matter. To change several files,
run a separate command for each file. Preview the result before adding `-i`.

```bash
find . -name '*.md' -exec yq -f=process '.updated_at = now' {} \;
```

### JSON and JSON Lines {: #json-and-json-lines }

Use `-p=json` for standard JSON, including consecutive values and JSON Lines
(NDJSON). The decoder uses Go’s `encoding/json`. Trailing commas can cause
a parse error. Each top-level value is a document with its own `di`.

Use `-o=json -I=0` for one compact value per line. If a consumer expects one
JSON array, collect the results with `[expression]` or use `yq ea -o=json '[.]'`
across documents. Comments disappear and aliases expand when writing JSON.
For block-style YAML from JSON, add `-P -o=yaml`.

**Read a JSON object**

```bash
printf '%s\n' '{"cat": "meow"}' | yq -p=json -o=yaml -
```

```yaml
cat: meow
```

**Read nested JSON**

```bash
printf '%s\n' '{"a":"Easy! as one two three","b":{"c":2,"d":[3,4]}}' | yq -p=json -o=yaml -
```

```yaml
a: Easy! as one two three
b:
  c: 2
  d:
    - 3
    - 4
```

**Write JSON**

```bash
printf '%s\n' 'cat: meow' | yq -o=json '.' -
```

```json
{
  "cat": "meow"
}
```

**Write compact JSON**

```bash
printf '%s\n' 'cat: meow # this is a comment, and it will be dropped.' | yq -o=json -I=0 '.' -
```

```json
{"cat":"meow"}
```

**Drop YAML comments**

```bash
printf '%s\n' 'cat: meow # this is a comment, and it will be dropped.' | yq -o=json '.' -
```

```json
{
  "cat": "meow"
}
```

**Expand aliases**

```bash
yq -o=json '.' - <<'YAML'
cat: &ref meow
anotherCat: *ref
YAML
```

```json
{
  "cat": "meow",
  "anotherCat": "meow"
}
```

**Write multiple results**

```bash
printf '%s\n' 'things: [{stuff: cool}, {whatever: cat}]' | yq -o=json -I=0 '.things[]' -
```

```text
{"stuff":"cool"}
{"whatever":"cat"}
```

**Keep the trailing zero in floats**

```bash
printf '%s\n' 'percentiles: [50.0, 95.0, 99.0, 99.9]' | yq -o=json -I=0 '.' -
```

```json
{"percentiles":[50.0,95.0,99.0,99.9]}
```

**Round-trip JSON Lines**

```bash
yq -p=json -o=json -I=0 - <<'JSON'
{"this": "is a multidoc json file"}
{"each": ["line is a valid json document"]}
{"a number": 4}

JSON
```

```text
{"this":"is a multidoc json file"}
{"each":["line is a valid json document"]}
{"a number":4}
```

**Read consecutive multi-line JSON values**

```bash
yq -p=json -o=json -I=2 - <<'JSON'
{
	"this": "is a multidoc json file"
}
{
	"it": [
		"has",
		"consecutive",
		"json documents"
	]
}
{
	"a number": 4
}

JSON
```

```text
{
  "this": "is a multidoc json file"
}
{
  "it": [
    "has",
    "consecutive",
    "json documents"
  ]
}
{
  "a number": 4
}
```

**Update a document by index**

```bash
yq -p=json -o=json -I=0 '(select(di == 1) | .each ) += "cool"' - <<'JSON'
{"this": "is a multidoc json file"}
{"each": ["line is a valid json document"]}
{"a number": 4}

JSON
```

```text
{"this":"is a multidoc json file"}
{"each":["line is a valid json document","cool"]}
{"a number":4}
```

**Update documents containing a particular field**

```bash
yq -p=json -o=json -I=0 '(select(has("each")) | .each ) += "cool"' - <<'JSON'
{"this": "is a multidoc json file"}
{"each": ["line is a valid json document"]}
{"a number": 4}

JSON
```

```text
{"this":"is a multidoc json file"}
{"each":["line is a valid json document","cool"]}
{"a number":4}
```

**Convert JSON Lines to YAML documents**

```bash
yq -p=json -o=yaml - <<'JSON'
{"this": "is a multidoc json file"}
{"each": ["line is a valid json document"]}
{"a number": 4}

JSON
```

```yaml
this: is a multidoc json file
---
each:
  - line is a valid json document
---
a number: 4
```

### Base64 {: #base64 }

Use `-p=base64` to decode a text stream and `-o=base64` to encode a string.
The decoder trims surrounding whitespace. To encode a whole map, serialise
it first with `@yaml` or `@json`. See [encode and decode](operators-string.md#encode-and-decode)
for conversions inside a document.

**Decode text**

```bash
printf '%s\n' 'YSBzcGVjaWFsIHN0cmluZw==' | yq -p=base64 -oy '.' -
```

```yaml
a special string
```

**Decode UTF-8 text**

```bash
printf '%s\n' 'V29ya3Mgd2l0aCBVVEYtMTYg8J+Yig==' | yq -p=base64 -oy '.' -
```

```yaml
Works with UTF-16 😊
```

**Trim surrounding whitespace**

```bash
yq -p=base64 -oy '.' - <<'TEXT'

 YSBzcGVjaWFsIHN0cmluZw==

TEXT
```

```yaml
a special string
```

**Encode text**

```bash
printf '%s\n' '"a special string"' | yq -o=base64 '.' -
```

```text
YSBzcGVjaWFsIHN0cmluZw==
```

**Encode a field**

```bash
printf '%s\n' 'coolData: "a special string"' | yq -o=base64 '.coolData' -
```

```text
YSBzcGVjaWFsIHN0cmluZw==
```

### Base64url {: #base64url }

Base64url uses `-` and `_` in place of `+` and `/`. The encoder includes
padding. The URL-safe decoder accepts padded and unpadded text.

**Decode text**

```bash
printf '%s\n' 'YSBzcGVjaWFsIHN0cmluZw==' | yq -p=base64url -oy '.' -
```

```yaml
a special string
```

**Decode UTF-8 text**

```bash
printf '%s\n' 'V29ya3Mgd2l0aCBVVEYtMTYg8J-Yig==' | yq -p=base64url -oy '.' -
```

```yaml
Works with UTF-16 😊
```

**Decode URL-safe characters**

```bash
printf '%s\n' 'Pj4tPz8_' | yq -p=base64url -oy '.' -
```

```yaml
>>-???
```

**Trim surrounding whitespace**

```bash
yq -p=base64url -oy '.' - <<'TEXT'

 YSBzcGVjaWFsIHN0cmluZw==

TEXT
```

```yaml
a special string
```

**Encode text**

```bash
printf '%s\n' '"a special string"' | yq -o=base64url '.' -
```

```text
YSBzcGVjaWFsIHN0cmluZw==
```

**Encode a field**

```bash
printf '%s\n' 'coolData: "a special string"' | yq -o=base64url '.coolData' -
```

```text
YSBzcGVjaWFsIHN0cmluZw==
```

### URI encoding {: #uri-encoding }

The URI format escapes a single query component. Spaces become `+` and a
literal plus sign becomes `%2B`. Apply it to the individual values of a URL.

```bash
yq -n -o=uri '"a b+c&d"'
```

```text
a+b%2Bc%26d
```

```bash
printf '%s' 'a+b%2Bc%26d' | yq -p=uri -o=yaml '.' -
```

```text
a b+c&d
```

### Shell variables {: #shell-variables }

`-o=shell` flattens paths into variable names. Array indices become path
components. Empty collections have no leaves to emit. A null leaf produces an
empty assignment. Keys are normalised to shell identifiers, so distinct keys
can produce the same name. Choose a separator that suits your keys.

Values that need quoting are escaped even with `-r`. Avoid feeding generated
assignments to `eval`. For one argument in a custom string, see `@sh` under
[encode and decode](operators-string.md#encode-and-decode).

**Flatten paths into variable names**

```bash
yq -o=shell - <<'YAML'
# comment
name: Mike Wazowski
eyes:
  color: turquoise
  number: 1
friends:
  - James P. Sullivan
  - Celia Mae
YAML
```

```text
name='Mike Wazowski'
eyes_color=turquoise
eyes_number=1
friends_0='James P. Sullivan'
friends_1='Celia Mae'
```

**Normalise unusual key characters**

```bash
yq -o=shell - <<'YAML'
ascii_=_symbols: replaced with _
"ascii_	_controls": dropped (this example uses \t)
nonascii_א_characters: dropped
effort_expeñded_tò_preserve_accented_latin_letters: moderate (via unicode NFKD)

YAML
```

```text
ascii___symbols='replaced with _'
ascii__controls='dropped (this example uses \t)'
nonascii__characters=dropped
effort_expended_to_preserve_accented_latin_letters='moderate (via unicode NFKD)'
```

**Handle empty values and collections**

```bash
yq -o=shell - <<'YAML'
empty:
  value:
  array: []
  map:   {}
YAML
```

```text
empty_value=
```

**Quote apostrophes**

```bash
yq -o=shell - <<'YAML'
name: Miles O'Brien
YAML
```

```text
name='Miles O'"'"'Brien'
```

**Keep shell metacharacters quoted with `-r`**

```bash
yq -o=shell -r - <<'YAML'
app: myservice
cmd: "one; two"
sub: "$(date)"
YAML
```

```text
app=myservice
cmd='one; two'
sub='$(date)'
```

**Choose a path separator**

```bash
yq -o=shell --shell-key-separator="__" - <<'YAML'
my_app:
  db_config:
    host: localhost
    port: 5432
YAML
```

```text
my_app__db_config__host=localhost
my_app__db_config__port=5432
```
