# yq for MetaCubeX

### Split into documents {: #split-into-documents }

Give each result its own document boundary on the output stream. To emit one YAML
document per array item, first iterate with `.[]`. See
[output formatting](formats.md#output-formatting) for separator control.

**Split empty input**

```bash
yq --null-input 'split_doc'
```

No output.

**Emit one document per array item**

```bash
yq '.[] | split_doc' - <<'YAML'
- a: cat
- b: dog
YAML
```

```yaml
a: cat
---
b: dog
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Anchors and aliases {: #anchors-and-aliases }

Read or set a YAML anchor name or alias without the leading `&` or `*`.
`explode(path)` replaces aliases with their values and removes anchors under the
selected path. Use `explode(.)` before extracting a fragment that would otherwise
refer to anchors outside it.

The YAML 1.1 merge key `<<` remains widely used. This fork preserves plain
`<<:` and an explicit `!!merge` tag when given. Two modes affect both traversal
and expansion.

- `--yaml-fix-merge-anchor-to-spec=false` selects the default legacy behaviour.
  A later merge key can override a local field.
- `--yaml-fix-merge-anchor-to-spec=true` gives local fields precedence. For a
  list of merged maps, earlier maps win over later ones. This mode also handles
  inline merge maps.

Compare the same inputs under both settings in [traverse and read](operators-traverse.md#traverse-and-read).

**Merge one map**

```bash
yq '.[4] | explode(.)' - <<'YAML'
- &CENTRE
  x: 1
  y: 2
- &LEFT
  x: 0
  y: 2
- &BIG
  r: 10
- &SMALL
  r: 1
- <<: *CENTRE
  r: 10
YAML
```

```yaml
x: 1
y: 2
r: 10
```

**Read an anchor name**

```bash
printf '%s\n' 'a: &billyBob cat' | yq '.a | anchor' -
```

```yaml
billyBob
```

**Set an anchor name**

```bash
printf '%s\n' 'a: cat' | yq '.a anchor = "foobar"' -
```

```yaml
a: &foobar cat
```

**Compute the anchor name from the target**

```bash
yq '.a anchor |= .b' - <<'YAML'
a:
  b: cat
YAML
```

```yaml
a: &cat
  b: cat
```

**Read an alias name**

```bash
yq '.a | alias' - <<'YAML'
b: &billyBob meow
a: *billyBob
YAML
```

```yaml
billyBob
```

**Set an alias**

```bash
yq '.a alias = "meow"' - <<'YAML'
b: &meow purr
a: cat
YAML
```

```yaml
b: &meow purr
a: *meow
```

**Try an empty alias name**

```bash
yq '.a alias = ""' - <<'YAML'
b: &meow purr
a: cat
YAML
```

```yaml
b: &meow purr
a: cat
```

**Compute the alias from the target**

```bash
yq '.a alias |= .f' - <<'YAML'
b: &meow purr
a:
  f: meow
YAML
```

```yaml
b: &meow purr
a: *meow
```

**Expand aliases and remove anchors**

```bash
yq 'explode(.f)' - <<'YAML'
f:
  a: &a cat
  b: *a
YAML
```

```yaml
f:
  a: cat
  b: cat
```

**Expand a document without anchors**

```bash
printf '%s\n' 'a: mike' | yq 'explode(.a)' -
```

```yaml
a: mike
```

**Expand aliases used as keys**

```bash
yq 'explode(.f)' - <<'YAML'
f:
  a: &a cat
  *a: b
YAML
```

```yaml
f:
  a: cat
  cat: b
```

**Expand and update one field**

```bash
yq '.thingOne |= (explode(.) | sort_keys(.)) * {"value": false}' - <<'YAML'
item_value: &item_value
  value: true
thingOne:
  name: item_1
  <<: *item_value
thingTwo:
  name: item_2
  <<: *item_value
YAML
```

```yaml
item_value: &item_value
  value: true
thingOne:
  name: item_1
  value: false
thingTwo:
  name: item_2
  <<: *item_value
```

**Expand merge keys in legacy mode**

```bash
yq --yaml-fix-merge-anchor-to-spec=false 'explode(.)' - <<'YAML'
foo: &foo
  a: foo_a
  thing: foo_thing
  c: foo_c
bar: &bar
  b: bar_b
  thing: bar_thing
  c: bar_c
foobarList:
  b: foobarList_b
  <<:
    - *foo
    - *bar
  c: foobarList_c
foobar:
  c: foobar_c
  <<: *foo
  thing: foobar_thing
YAML
```

```yaml
foo:
  a: foo_a
  thing: foo_thing
  c: foo_c
bar:
  b: bar_b
  thing: bar_thing
  c: bar_c
foobarList:
  b: bar_b
  thing: foo_thing
  c: foobarList_c
  a: foo_a
foobar:
  c: foo_c
  a: foo_a
  thing: foobar_thing
```

**Merge several maps in legacy mode**

```bash
yq --yaml-fix-merge-anchor-to-spec=false '.[4] | explode(.)' - <<'YAML'
- &CENTRE
  x: 1
  y: 2
- &LEFT
  x: 0
  y: 2
- &BIG
  r: 10
- &SMALL
  r: 1
- <<:
    - *CENTRE
    - *BIG
YAML
```

```yaml
r: 10
x: 1
y: 2
```

**Override an inherited field in legacy mode**

```bash
yq --yaml-fix-merge-anchor-to-spec=false '.[4] | explode(.)' - <<'YAML'
- &CENTRE
  x: 1
  y: 2
- &LEFT
  x: 0
  y: 2
- &BIG
  r: 10
- &SMALL
  r: 1
- <<:
    - *BIG
    - *LEFT
    - *SMALL
  x: 1
YAML
```

```yaml
r: 10
x: 1
y: 2
```

**Expand merge keys with corrected precedence**

```bash
yq --yaml-fix-merge-anchor-to-spec=true 'explode(.)' - <<'YAML'
foo: &foo
  a: foo_a
  thing: foo_thing
  c: foo_c
bar: &bar
  b: bar_b
  thing: bar_thing
  c: bar_c
foobarList:
  b: foobarList_b
  <<:
    - *foo
    - *bar
  c: foobarList_c
foobar:
  c: foobar_c
  <<: *foo
  thing: foobar_thing
YAML
```

```yaml
foo:
  a: foo_a
  thing: foo_thing
  c: foo_c
bar:
  b: bar_b
  thing: bar_thing
  c: bar_c
foobarList:
  b: foobarList_b
  a: foo_a
  thing: foo_thing
  c: foobarList_c
foobar:
  c: foobar_c
  a: foo_a
  thing: foobar_thing
```

**Merge several maps with corrected precedence**

```bash
yq --yaml-fix-merge-anchor-to-spec=true '.[4] | explode(.)' - <<'YAML'
- &CENTRE
  x: 1
  y: 2
- &LEFT
  x: 0
  y: 2
- &BIG
  r: 10
- &SMALL
  r: 1
- <<:
    - *CENTRE
    - *BIG
YAML
```

```yaml
x: 1
y: 2
r: 10
```

**Override an inherited field with corrected precedence**

```bash
yq --yaml-fix-merge-anchor-to-spec=true '.[4] | explode(.)' - <<'YAML'
- &CENTRE
  x: 1
  y: 2
- &LEFT
  x: 0
  y: 2
- &BIG
  r: 10
- &SMALL
  r: 1
- <<:
    - *BIG
    - *LEFT
    - *SMALL
  x: 1
YAML
```

```yaml
r: 10
y: 2
x: 1
```

**Expand an inline merge map**

```bash
yq --yaml-fix-merge-anchor-to-spec=true 'explode(.) | sort_keys(.)' - <<'YAML'
a:
  b: &b 42
<<:
  c: *b
YAML
```

```yaml
a:
  b: 42
c: 42
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Comments {: #comments }

Read or set comments before, alongside or after a node. The parser may attach a
comment to the map key or first array element. Use `...` and `is_key` to locate it.
Setting `... comments = ""` clears all three kinds on keys and values.

**Set a line comment**

```bash
printf '%s\n' 'a: cat' | yq '.a line_comment="single"' -
```

```yaml
a: cat # single
```

**Comment on a map or array entry**

```bash
yq '(.a | key) line_comment="single"' - <<'YAML'
a:
  b: things
YAML
```

```yaml
a: # single
  b: things
```

**Compute a comment from each target**

```bash
yq '.. line_comment |= .' - <<'YAML'
a: cat
b: dog
YAML
```

```yaml
a: cat # cat
b: dog # dog
```

**Locate a comment on a map key**

The path alone cannot distinguish the key and the value. Inspect `isKey` alongside the three comment fields.

```bash
yq '[... | {"p": path | join("."), "isKey": is_key, "hc": headComment, "lc": lineComment, "fc": footComment}]' - <<'YAML'
hello: # hello-world-comment
  message: world
YAML
```

```yaml
- p: ""
  isKey: false
  hc: ""
  lc: ""
  fc: ""
- p: hello
  isKey: true
  hc: ""
  lc: hello-world-comment
  fc: ""
- p: hello
  isKey: false
  hc: ""
  lc: ""
  fc: ""
- p: hello.message
  isKey: true
  hc: ""
  lc: ""
  fc: ""
- p: hello.message
  isKey: false
  hc: ""
  lc: ""
  fc: ""
```

**Read the comment from a map key**

```bash
yq '.hello | key | line_comment' - <<'YAML'
hello: # hello-world-comment
  message: world
YAML
```

```yaml
hello-world-comment
```

**Locate a comment on an array element**

Here the head comment belongs to the first item of the sequence.

```bash
yq '[... | {"p": path | join("."), "isKey": is_key, "hc": headComment, "lc": lineComment, "fc": footComment}]' - <<'YAML'
name:
  # under-name-comment
  - first-array-child
YAML
```

```yaml
- p: ""
  isKey: false
  hc: ""
  lc: ""
  fc: ""
- p: name
  isKey: true
  hc: ""
  lc: ""
  fc: ""
- p: name
  isKey: false
  hc: ""
  lc: ""
  fc: ""
- p: name.0
  isKey: false
  hc: under-name-comment
  lc: ""
  fc: ""
```

**Read the comment from an array element**

```bash
yq '.name[0] | headComment' - <<'YAML'
name:
  # under-name-comment
  - first-array-child
YAML
```

```yaml
under-name-comment
```

**Set a head comment**

```bash
printf '%s\n' 'a: cat' | yq '. head_comment="single"' -
```

```yaml
# single
a: cat
```

**Comment above a map entry**

```bash
yq '(.a | key) head_comment="single"' - <<'YAML'
f: foo
a:
  b: cat
YAML
```

```yaml
f: foo
# single
a:
  b: cat
```

**Compute a foot comment**

```bash
printf '%s\n' 'a: cat' | yq '. foot_comment=.a' -
```

```yaml
a: cat
# cat
```

**Remove one comment**

```bash
yq '.a line_comment=""' - <<'YAML'
a: cat # comment
b: dog # leave this
YAML
```

```yaml
a: cat
b: dog # leave this
```

**Remove all comments**

```bash
yq '... comments=""' - <<'YAML'
# hi

a: cat # comment
# great
b: # key comment
YAML
```

```yaml
a: cat
b:
```

**Read a line comment**

```bash
yq '.a | line_comment' - <<'YAML'
# welcome!

a: cat # meow
# have a great day
YAML
```

```yaml
meow
```

**Read a head comment**

```bash
yq '. | head_comment' - <<'YAML'
# welcome!

a: cat # meow

# have a great day
YAML
```

```yaml
welcome!
```

**Read a head comment near a document boundary**

```bash
yq 'head_comment' - <<'YAML'
# welcome!
---
# bob
a: cat # meow

# have a great day
YAML
```

```yaml
welcome!
bob
```

**Read a foot comment**

```bash
yq '. | foot_comment' - <<'YAML'
# welcome!

a: cat # meow

# have a great day
# no really
YAML
```

```yaml
have a great day
no really
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Style {: #style }

Read or set YAML presentation. String styles include `double`, `single`, `literal` and
`folded`. Use `flow` for compact collections and `tagged` for explicit tags. Set an
empty style to restore automatic formatting. Use `...` to include map keys.

**Set a value and its style**

```bash
yq '.a.b = "new" | .a.b style="double"' - <<'YAML'
a:
  b: thing
  c: something
YAML
```

```yaml
a:
  b: "new"
  c: something
```

**Use `with` to update a value and style**

```bash
yq 'with(.a.b ; . = "new" | . style="double")' - <<'YAML'
a:
  b: thing
  c: something
YAML
```

```yaml
a:
  b: "new"
  c: something
```

**Show explicit tags**

```bash
yq '.. style="tagged"' - <<'YAML'
a: cat
b: 5
c: 3.2
e: true
f:
  - 1
  - 2
  - 3
g:
  something: cool
YAML
```

```yaml
!!map
a: !!str cat
b: !!int 5
c: !!float 3.2
e: !!bool true
f: !!seq
  - !!int 1
  - !!int 2
  - !!int 3
g: !!map
  something: !!str cool
```

**Double-quote values**

```bash
yq '.. style="double"' - <<'YAML'
a: cat
b: 5
c: 3.2
e: true
f:
  - 1
  - 2
  - 3
g:
  something: cool
YAML
```

```yaml
a: "cat"
b: "5"
c: "3.2"
e: "true"
f:
  - "1"
  - "2"
  - "3"
g:
  something: "cool"
```

**Double-quote keys and values**

```bash
yq '... style="double"' - <<'YAML'
a: cat
b: 5
c: 3.2
e: true
f:
  - 1
  - 2
  - 3
g:
  something: cool
YAML
```

```yaml
"a": "cat"
"b": "5"
"c": "3.2"
"e": "true"
"f":
  - "1"
  - "2"
  - "3"
"g":
  "something": "cool"
```

**Single-quote values**

```bash
yq '.. style="single"' - <<'YAML'
a: cat
b: 5
c: 3.2
e: true
f:
  - 1
  - 2
  - 3
g:
  something: cool
YAML
```

```yaml
a: 'cat'
b: '5'
c: '3.2'
e: 'true'
f:
  - '1'
  - '2'
  - '3'
g:
  something: 'cool'
```

**Use literal blocks**

```bash
yq '.. style="literal"' - <<'YAML'
a: cat
b: 5
c: 3.2
e: true
f:
  - 1
  - 2
  - 3
g:
  something: cool
YAML
```

```yaml
a: |-
  cat
b: |-
  5
c: |-
  3.2
e: |-
  true
f:
  - |-
    1
  - |-
    2
  - |-
    3
g:
  something: |-
    cool
```

**Use folded blocks**

```bash
yq '.. style="folded"' - <<'YAML'
a: cat
b: 5
c: 3.2
e: true
f:
  - 1
  - 2
  - 3
g:
  something: cool
YAML
```

```yaml
a: >-
  cat
b: >-
  5
c: >-
  3.2
e: >-
  true
f:
  - >-
    1
  - >-
    2
  - >-
    3
g:
  something: >-
    cool
```

**Use flow collections**

```bash
yq '.. style="flow"' - <<'YAML'
a: cat
b: 5
c: 3.2
e: true
f:
  - 1
  - 2
  - 3
g:
  something: cool
YAML
```

```yaml
{a: cat, b: 5, c: 3.2, e: true, f: [1, 2, 3], g: {something: cool}}
```

**Reset styles**

```bash
yq '... style=""' - <<'YAML'
{a: cat, "b": 5, 'c': 3.2, "e": true,  f: [1,2,3], "g": { something: "cool"} }
YAML
```

```yaml
a: cat
b: 5
c: 3.2
e: true
f:
  - 1
  - 2
  - 3
g:
  something: cool
```

**Compute styles from the target values**

```bash
yq '.[] style |= .' - <<'YAML'
a: single
b: double
YAML
```

```yaml
a: 'single'
b: "double"
```

**Read styles**

```bash
yq '.. | style' - <<'YAML'
{a: "cat", b: 'thing'}
YAML
```

```yaml
flow
double
single
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Tag {: #tag }

Read or set YAML tags such as `!!str`, `!!int` and `!!bool`. `type` is an alias for
`tag`. Use [kind](operators-traverse.md#kind) to query the underlying structure independently of custom
tags.

**Read tags**

```bash
yq '.. | tag' - <<'YAML'
a: cat
b: 5
c: 3.2
e: true
f: []
YAML
```

```yaml
!!map
!!str
!!int
!!float
!!bool
!!seq
```

**Use the `type` alias**

```bash
yq '.. | type' - <<'YAML'
a: cat
b: 5
c: 3.2
e: true
f: []
YAML
```

```yaml
!!map
!!str
!!int
!!float
!!bool
!!seq
```

**Set a custom tag**

```bash
printf '%s\n' 'a: str' | yq '.a tag = "!!mikefarah"' -
```

```yaml
a: !!mikefarah str
```

**Retag numbers as strings**

```bash
yq '(.. | select(tag == "!!int")) tag= "!!str"' - <<'YAML'
a: cat
b: 5
c: 3.2
e: true
YAML
```

```yaml
a: cat
b: "5"
c: 3.2
e: true
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)
