# Operator reference {: #operator-reference }

### Traverse and read {: #traverse-and-read }

Follow a path with dots and zero-based indices. Negative indices count from the end.
Use brackets for special characters, a numeric key or a computed name. `.[]` emits
each child of an array or map. The optional forms `.[]?` and `.key?` suppress errors
on incompatible values. Reading a missing field usually yields null. A quoted key
pattern can contain `*`. See [anchors and aliases](operators-advanced.md#anchors-and-aliases) for merge key
precedence.

**Read a nested map**
```bash
mihomo yq '.a' - <<'YAML'
a:
  b: apple
YAML
```

```yaml
b: apple
```

**Iterate over children**
```bash
mihomo yq '.[]' - <<'YAML'
- b: apple
- c: banana
YAML
```

```yaml
b: apple
c: banana
```

**Use optional iteration**
```bash
printf '%s\n' 'cat' | mihomo yq '.[]?' -
```

No output.

**Read a key with punctuation**
```bash
printf '%s\n' '"{}": frog' | mihomo yq '.["{}"]' -
```

```yaml
frog
```

**Read nested keys with punctuation**
```bash
mihomo yq '.a["key.withdots"]["another.key"]' - <<'YAML'
a:
  "key.withdots":
    "another.key": apple
YAML
```

```yaml
apple
```

**Read a key with spaces**
```bash
printf '%s\n' '"red rabbit": frog' | mihomo yq '.["red rabbit"]' -
```

```yaml
frog
```

**Compute a key**
```bash
mihomo yq '.[.b]' - <<'YAML'
b: apple
apple: crispy yum
banana: soft yum
YAML
```

```yaml
crispy yum
```

**Read a missing path**
```bash
printf '%s\n' 'c: banana' | mihomo yq '.a.b' -
```

```yaml
null
```

**Use an optional identifier**
```bash
mihomo yq '.a?' - <<'YAML'
- 1
- 2
- 3
YAML
```

No output.

**Match keys with wildcards**
```bash
mihomo yq '.a."*a*"' - <<'YAML'
a:
  cat: apple
  mad: things
YAML
```

```yaml
apple
things
```

**Read the alias itself**
```bash
mihomo yq '.b' - <<'YAML'
a: &cat
  c: frog
b: *cat
YAML
```

```yaml
*cat
```

**Iterate through an alias**
```bash
mihomo yq '.b[]' - <<'YAML'
a: &cat
  c: frog
b: *cat
YAML
```

```yaml
frog
```

**Read a field through an alias**
```bash
mihomo yq '.b.c' - <<'YAML'
a: &cat
  c: frog
b: *cat
YAML
```

```yaml
frog
```

**Index an array**
```bash
mihomo yq '.[0]' - <<'YAML'
- 1
- 2
- 3
YAML
```

```yaml
1
```

**Index nested arrays**
```bash
printf '%s\n' '[[], [cat]]' | mihomo yq '.[1][0]' -
```

```yaml
cat
```

**Read a numeric map key**
```bash
printf '%s\n' '2: cat' | mihomo yq '.[2]' -
```

```yaml
cat
```

**Read a missing numeric key**
```bash
printf '%s\n' 'a: b' | mihomo yq '.[0]' -
```

```yaml
null
```

**Read an inherited field**
```bash
mihomo yq '.foobar.a' - <<'YAML'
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
foo_a
```

**Read a local override**
```bash
mihomo yq '.foobar.thing' - <<'YAML'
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
foobar_thing
```

**Read multiple indices**
```bash
mihomo yq '.a[0, 2]' - <<'YAML'
a:
  - a
  - b
  - c
YAML
```

```yaml
a
c
```

**Read an override in legacy mode**
```bash
mihomo yq --yaml-fix-merge-anchor-to-spec=false '.foobar.c' - <<'YAML'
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
foo_c
```

**Read a merge list in legacy mode**
```bash
mihomo yq --yaml-fix-merge-anchor-to-spec=false '.foobarList.thing' - <<'YAML'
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
bar_thing
```

**Iterate over a merged map in legacy mode**
```bash
mihomo yq --yaml-fix-merge-anchor-to-spec=false '.foobar[]' - <<'YAML'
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
foo_c
foo_a
foobar_thing
```

**Iterate over a merge list in legacy mode**
```bash
mihomo yq --yaml-fix-merge-anchor-to-spec=false '.foobarList[]' - <<'YAML'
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
bar_b
foo_a
bar_thing
foobarList_c
```

**Read an override with corrected precedence**
```bash
mihomo yq --yaml-fix-merge-anchor-to-spec=true '.foobar.c' - <<'YAML'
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
foobar_c
```

**Read a merge list with corrected precedence**
```bash
mihomo yq --yaml-fix-merge-anchor-to-spec=true '.foobarList.thing' - <<'YAML'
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
foo_thing
```

**Iterate over a merged map with corrected precedence**
```bash
mihomo yq --yaml-fix-merge-anchor-to-spec=true '.foobar[]' - <<'YAML'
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
foo_a
foobar_thing
foobar_c
```

**Iterate over a merge list with corrected precedence**
```bash
mihomo yq --yaml-fix-merge-anchor-to-spec=true '.foobarList[]' - <<'YAML'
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
foobarList_b
foo_thing
foobarList_c
foo_a
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Recursive descent {: #recursive-descent }

Both forms include the starting node. `..` walks values and `...` visits map keys too.
Pair either with `select` to search at any depth. Recursion does not follow aliases or
expand merge keys. Use `explode(.)` first if you need to visit the inherited values.

**Visit nested values**
```bash
printf '%s\n' 'a: frog' | mihomo yq '..' -
```

```yaml
a: frog
frog
```

**Find nodes by key**
```bash
mihomo yq '[.. | select(has("name"))]' - <<'YAML'
a:
  name: frog
  b:
    name: blog
    age: 12
YAML
```

```yaml
- name: frog
  b:
    name: blog
    age: 12
- name: blog
  age: 12
```

**Find nodes by value**
```bash
mihomo yq '.. | select(. == "frog")' - <<'YAML'
a:
  nameA: frog
  b:
    nameB: frog
    age: 12
YAML
```

```yaml
frog
frog
```

**Visit both keys and values**
```bash
printf '%s\n' 'a: frog' | mihomo yq '...' -
```

```yaml
a: frog
a
frog
```

**Visit aliases without expanding them**
```bash
mihomo yq '[..]' - <<'YAML'
a: &cat
  c: frog
b: *cat
YAML
```

```yaml
- a: &cat
    c: frog
  b: *cat
- &cat
  c: frog
- frog
- *cat
```

**Walk a map containing merge keys**
```bash
mihomo yq '.foobar | [..]' - <<'YAML'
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
- c: foobar_c
  <<: *foo
  thing: foobar_thing
- foobar_c
- *foo
- foobar_thing
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Keys {: #keys }

`keys` lists the keys of a map or the indices of an array. `key` accesses the key of
the current node, so assigning to it can rename an entry. `is_key` identifies key
nodes while walking with `...`.

**List map keys**
```bash
mihomo yq 'keys' - <<'YAML'
dog: woof
cat: meow
YAML
```

```yaml
- dog
- cat
```

**List array indices**
```bash
mihomo yq 'keys' - <<'YAML'
- apple
- banana
YAML
```

```yaml
- 0
- 1
```

**Read an array index**
```bash
mihomo yq '.[1] | key' - <<'YAML'
- 1
- 2
- 3
YAML
```

```yaml
1
```

**Read a map key**
```bash
printf '%s\n' 'a: thing' | mihomo yq '.a | key' -
```

```yaml
a
```

**Look for a key at the root**
```bash
printf '%s\n' '{}' | mihomo yq 'key' -
```

No output.

**Rename a map key**
```bash
mihomo yq '(.a.x | key) = "meow"' - <<'YAML'
a:
  x: 3
  y: 4
YAML
```

```yaml
a:
  meow: 3
  y: 4
```

**Read a key’s comment**
```bash
mihomo yq '.a.x | key | headComment' - <<'YAML'
a:
  # comment on key
  x: 3
  y: 4
YAML
```

```yaml
comment on key
```

**Identify key nodes**
```bash
mihomo yq '[... | { "p": path | join("."), "isKey": is_key, "tag": tag }]' - <<'YAML'
a:
  b:
    - cat
  c: frog
YAML
```

```yaml
- p: ""
  isKey: false
  tag: '!!map'
- p: a
  isKey: true
  tag: '!!str'
- p: a
  isKey: false
  tag: '!!map'
- p: a.b
  isKey: true
  tag: '!!str'
- p: a.b
  isKey: false
  tag: '!!seq'
- p: a.b.0
  isKey: false
  tag: '!!str'
- p: a.c
  isKey: true
  tag: '!!str'
- p: a.c
  isKey: false
  tag: '!!str'
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Path {: #path }

A path is an array of map keys and array indices. `setpath(pathArray; value)` creates
missing containers. `delpaths` accepts an array of paths, even when deleting one path.
Keep paths as arrays if a key can contain a dot.

**Read a map path**
```bash
mihomo yq '.a.b | path' - <<'YAML'
a:
  b: cat
YAML
```

```yaml
- a
- b
```

**Read the last key**
```bash
mihomo yq '.a.b | path | .[-1]' - <<'YAML'
a:
  b: cat
YAML
```

```yaml
b
```

**Read an array path**
```bash
mihomo yq '.a.[] | select(. == "dog") | path' - <<'YAML'
a:
  - cat
  - dog
YAML
```

```yaml
- a
- 1
```

**Read the last index**
```bash
mihomo yq '.a.[] | select(. == "dog") | path | .[-1]' - <<'YAML'
a:
  - cat
  - dog
YAML
```

```yaml
1
```

**Return paths with values**
```bash
mihomo yq '.a[] | select(. == "*og") | [{"path":path, "value":.}]' - <<'YAML'
a:
  - cat
  - dog
  - frog
YAML
```

```yaml
- path:
    - a
    - 1
  value: dog
- path:
    - a
    - 2
  value: frog
```

**Set a path**
```bash
mihomo yq 'setpath(["a", "b"]; "things")' - <<'YAML'
a:
  b: cat
YAML
```

```yaml
a:
  b: things
```

**Build a map from a path**
```bash
mihomo yq --null-input 'setpath(["a", "b"]; "things")'
```

```yaml
a:
  b: things
```

**Keep only selected paths**
```bash
mihomo yq '(.parentB.child2, .parentC.child1) as $i
  ireduce({}; setpath($i | path; $i))' - <<'YAML'

parentA: bob
parentB:
  child1: i am child1
  child2: i am child2
parentC:
  child1: me child1
  child2: me child2
YAML
```

```yaml
parentB:
  child2: i am child2
parentC:
  child1: me child1
```

**Set an array element**
```bash
mihomo yq 'setpath(["a", 0]; "things")' - <<'YAML'
a:
  - cat
  - frog
YAML
```

```yaml
a:
  - things
  - frog
```

**Create an array from a path**
```bash
mihomo yq --null-input 'setpath(["a", 0]; "things")'
```

```yaml
a:
  - things
```

**Delete map paths**
```bash
mihomo yq 'delpaths([["a", "c"], ["a", "d"]])' - <<'YAML'
a:
  b: cat
  c: dog
  d: frog
YAML
```

```yaml
a:
  b: cat
```

**Delete an array path**
```bash
mihomo yq 'delpaths([["a", 0]])' - <<'YAML'
a:
  - cat
  - frog
YAML
```

```yaml
a:
  - frog
```

**Pass an invalid list of paths**
```bash
mihomo yq 'delpaths(["a", 0])' - <<'YAML'
a:
  - cat
  - frog
YAML
```

Expected standard error (exit status 1)

```text
Error: DELPATHS: expected entry [0] to be a sequence, but its a !!str. Note that delpaths takes an array of path arrays, e.g. [["a", "b"]]
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Parent and root {: #parent-and-root }

`parent` moves up one level. `parent(2)` moves up two. `parents` lists ancestors from
nearest to furthest. A negative index counts from the root, so `parent(-1)` selects
the root. A parent lookup at the root has no results.

**Move up one level**
```bash
mihomo yq '.a.nested | parent' - <<'YAML'
a:
  nested: cat
YAML
```

```yaml
nested: cat
```

**Find parents of matching nodes**
```bash
mihomo yq '.. | select(. == "banana") | parent' - <<'YAML'
a:
  fruit: apple
  name: bob
b:
  fruit: banana
  name: sam
YAML
```

```yaml
fruit: banana
name: sam
```

**Read a sibling through the parent**
```bash
mihomo yq '.. | select(. == "banana") | parent.name' - <<'YAML'
a:
  fruit: apple
  name: bob
b:
  fruit: banana
  name: sam
YAML
```

```yaml
sam
```

**List ancestors**
```bash
mihomo yq '.a.b.c | parents' - <<'YAML'
a:
  b:
    c: cat
YAML
```

```yaml
- c: cat
- b:
    c: cat
- a:
    b:
      c: cat
```

**Select the root by negative index**
```bash
mihomo yq '.a.b.c | parent(-1)' - <<'YAML'
a:
  b:
    c: cat
YAML
```

```yaml
a:
  b:
    c: cat
```

**Select the root directly**
```bash
mihomo yq '.a.b.c | root' - <<'YAML'
a:
  b:
    c: cat
YAML
```

```yaml
a:
  b:
    c: cat
```

**Move up two levels**
```bash
mihomo yq '.a.b.c | parent(2)' - <<'YAML'
a:
  b:
    c: cat
YAML
```

```yaml
b:
  c: cat
```

**Move up three levels**
```bash
mihomo yq '.a.b.c | parent(3)' - <<'YAML'
a:
  b:
    c: cat
YAML
```

```yaml
a:
  b:
    c: cat
```

**Index ancestors from the root**
```bash
mihomo yq '.a.b.c | parent(-2)' - <<'YAML'
a:
  b:
    c: cat
YAML
```

```yaml
b:
  c: cat
```

**Request a parent at the root**
```bash
printf '%s\n' '{}' | mihomo yq 'parent' -
```

No output.

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Slice arrays and strings {: #slice-arrays-and-strings }

The start is inclusive and the end exclusive. Omit either bound to extend to that
edge. Negative bounds count from the end. On a string, slicing works with Unicode code
points.

**Slice an array**
```bash
mihomo yq '.[1:3]' - <<'YAML'
- cat
- dog
- frog
- cow
YAML
```

```yaml
- dog
- frog
```

**Omit the start**
```bash
mihomo yq '.[:2]' - <<'YAML'
- cat
- dog
- frog
- cow
YAML
```

```yaml
- cat
- dog
```

**Omit the end**
```bash
mihomo yq '.[2:]' - <<'YAML'
- cat
- dog
- frog
- cow
YAML
```

```yaml
- frog
- cow
```

**Count back from the end**
```bash
mihomo yq '.[1:-1]' - <<'YAML'
- cat
- dog
- frog
- cow
YAML
```

```yaml
- dog
- frog
```

**Insert into the middle of an array**
```bash
mihomo yq '(.[] | select(. == "dog") | key + 1) as $pos | .[0:($pos)] + ["rabbit"] + .[$pos:]' - <<'YAML'
- cat
- dog
- frog
- cow
YAML
```

```yaml
- cat
- dog
- rabbit
- frog
- cow
```

**Slice a string**
```bash
printf '%s\n' 'country: Australia' | mihomo yq '.country[0:5]' -
```

```yaml
Austr
```

**Take the end of a string**
```bash
printf '%s\n' 'country: Australia' | mihomo yq '.country[5:]' -
```

```yaml
alia
```

**Take the start of a string**
```bash
printf '%s\n' 'country: Australia' | mihomo yq '.country[:5]' -
```

```yaml
Austr
```

**Count back from the end of a string**
```bash
printf '%s\n' 'country: Australia' | mihomo yq '.country[-5:]' -
```

```yaml
ralia
```

**Slice Unicode text**
```bash
printf '%s\n' 'greeting: héllo' | mihomo yq '.greeting[1:3]' -
```

```yaml
él
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Length {: #length }

Count entries in a map, items in a sequence or UTF-8 bytes in a scalar’s text. Null
has length zero. For non-ASCII strings, the byte count can differ from the number of
characters.

**Measure a string**
```bash
printf '%s\n' 'a: cat' | mihomo yq '.a | length' -
```

```yaml
3
```

**Measure null**
```bash
printf '%s\n' 'a: null' | mihomo yq '.a | length' -
```

```yaml
0
```

**Count map entries**
```bash
mihomo yq 'length' - <<'YAML'
a: cat
c: dog
YAML
```

```yaml
2
```

**Count array elements**
```bash
mihomo yq 'length' - <<'YAML'
- 2
- 4
- 6
- 8
YAML
```

```yaml
4
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Kind {: #kind }

Inspect a node’s structure. The common results are `map`, `seq` and `scalar`. A custom
YAML tag does not change that structure. Use [tag](operators-advanced.md#tag) for the scalar type.

**Inspect the structure of each node**
```bash
mihomo yq '.. | kind' - <<'YAML'
a: cat
b: 5
c: 3.2
e: true
f: []
g: {}
h: null
YAML
```

```yaml
map
scalar
scalar
scalar
scalar
seq
map
scalar
```

**Inspect nodes with custom tags**
```bash
mihomo yq '.. | kind' - <<'YAML'
a: !!thing cat
b: !!foo {}
c: !!bar []
YAML
```

```yaml
map
scalar
map
seq
```

**Comment only on scalars**
```bash
mihomo yq '(.. | select(kind == "scalar")) line_comment = "this is a scalar"' - <<'YAML'
a:
  b: 5
  c: 3.2
e: true
f: []
g: {}
h: null
YAML
```

```yaml
a:
  b: 5 # this is a scalar
  c: 3.2 # this is a scalar
e: true # this is a scalar
f: []
g: {}
h: null # this is a scalar
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Line {: #line }

Read the original one-based line number. Use `key | line` for the key’s position. A
constructed node without a recorded line reports zero.

**Find a value’s line**
```bash
mihomo yq '.b | line' - <<'YAML'
a: cat
b:
  c: cat
YAML
```

```yaml
3
```

**Find a key’s line**
```bash
mihomo yq '.b | key | line' - <<'YAML'
a: cat
b:
  c: cat
YAML
```

```yaml
2
```

**Read the first line**
```bash
printf '%s\n' 'a: cat' | mihomo yq '.a | line' -
```

```yaml
1
```

**Inspect a generated node**
```bash
mihomo yq --null-input '{"a": "new entry"} | line'
```

```yaml
0
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Column {: #column }

Read the original one-based column. The key and value can start in different columns.
A missing position is reported as zero.

**Find a value’s column**
```bash
mihomo yq '.b | column' - <<'YAML'
a: cat
b: bob
YAML
```

```yaml
4
```

**Find a key’s column**
```bash
mihomo yq '.b | key | column' - <<'YAML'
a: cat
b: bob
YAML
```

```yaml
1
```

**Read the first column**
```bash
printf '%s\n' 'a: cat' | mihomo yq '.a | key | column' -
```

```yaml
1
```

**Inspect a generated node**
```bash
mihomo yq --null-input '{"a": "new entry"} | column'
```

```yaml
0
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)
