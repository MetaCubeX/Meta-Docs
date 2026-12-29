# Construct and update

### Collect into an array {: #collect-into-an-array }

Collect zero or more results into one sequence. An expression with no matches gives an
empty sequence. The brackets in `[.items[]]` collect the items emitted by the inner
`[]`.

**Construct an empty array**
```bash
mihomo yq --null-input '[]'
```

```yaml
[]
```

**Collect one value**
```bash
mihomo yq --null-input '["cat"]'
```

```yaml
- cat
```

**Collect multiple results**
```bash
mihomo yq '[.a, .b]' - <<'YAML'
a: cat
b: dog
YAML
```

```yaml
- cat
- dog
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Create a map {: #create-a-map }

Construct a map from literal or computed keys and values. Parenthesise computed keys,
as in `{(.name): .value}`. An expression that emits multiple values can produce
multiple maps.

**Create an empty map**
```bash
mihomo yq --null-input '{}'
```

```yaml
{}
```

**Wrap an existing map**
```bash
printf '%s\n' 'name: Mike' | mihomo yq '{"wrap": .}' -
```

```yaml
wrap:
  name: Mike
```

**Use a computed key with several values**

Several values can give the same key more than once. Use a single array value, such as `{.name: [.pets[]]}`, when the result must have unique keys.

```bash
mihomo yq '{.name: .pets.[]}' - <<'YAML'
name: Mike
pets:
  - cat
  - dog
YAML
```

```yaml
Mike: cat
Mike: dog
```

**Construct maps across documents**
```bash
mihomo yq '{.name: .pets.[]}' - <<'YAML'
name: Mike
pets:
  - cat
  - dog
---
name: Rosey
pets:
  - monkey
  - sheep
YAML
```

```yaml
Mike: cat
Mike: dog
---
Rosey: monkey
Rosey: sheep
```

**Create a map without input**
```bash
mihomo yq --null-input '{"wrap": "frog"}'
```

```yaml
wrap: frog
```

**Create several nested maps**
```bash
mihomo yq --null-input '(.a.b = "foo") | (.d.e = "bar")'
```

```yaml
a:
  b: foo
d:
  e: bar
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Assign and update {: #assign-and-update }

Plain assignment evaluates the replacement in the input context. Relative assignment
evaluates it at each selected target. Missing containers can be created along the
target path. A custom tag on a target is normally preserved. Use `=c` to take the
replacement’s tag.

**Create a nested document**
```bash
mihomo yq --null-input '.a.b = "cat" | .x = "frog"'
```

```yaml
a:
  b: cat
x: frog
```

**Replace a node with its child**
```bash
mihomo yq '.a |= .b' - <<'YAML'
a:
  b:
    g: foof
YAML
```

```yaml
a:
  g: foof
```

**Double every array element**
```bash
mihomo yq '.[] |= . * 2' - <<'YAML'
- 1
- 2
- 3
YAML
```

```yaml
- 2
- 4
- 6
```

**Copy a value from another file**

Save as `sample.yml`.

```yaml
a: apples
```

Save as `another.yml`.

```yaml
b: bob
```

```bash
mihomo yq eval-all 'select(fileIndex==0).a = select(fileIndex==1) | select(fileIndex==0)' sample.yml another.yml
```

```yaml
a:
  b: bob
```

**Copy a sibling’s value**
```bash
mihomo yq '.a = .b' - <<'YAML'
a:
  b: child
b: sibling
YAML
```

```yaml
a: sibling
b: sibling
```

**Update several paths**
```bash
mihomo yq '(.a, .c) = "potato"' - <<'YAML'
a: fieldA
b: fieldB
c: fieldC
YAML
```

```yaml
a: potato
b: fieldB
c: potato
```

**Assign a string**
```bash
mihomo yq '.a.b = "frog"' - <<'YAML'
a:
  b: apple
YAML
```

```yaml
a:
  b: frog
```

**Use a relative assignment**
```bash
mihomo yq '.a.b |= "frog"' - <<'YAML'
a:
  b: apple
YAML
```

```yaml
a:
  b: frog
```

**Update a nested selection**
```bash
mihomo yq '(.a[] | select(. == "apple")) = "frog"' - <<'YAML'
a:
  b: apple
  c: cactus
YAML
```

```yaml
a:
  b: frog
  c: cactus
```

**Replace selected array elements**
```bash
mihomo yq '(.[] | select(. == "*andy")) = "bogs"' - <<'YAML'
- candy
- apple
- sandy
YAML
```

```yaml
- bogs
- apple
- bogs
```

**Create a missing map**
```bash
printf '%s\n' '{}' | mihomo yq '.a.b |= "bogs"' -
```

```yaml
a:
  b: bogs
```

**Keep an anchor when replacing its value**
```bash
printf '%s\n' 'a: &cool cat' | mihomo yq '.a = "dog"' -
```

```yaml
a: &cool dog
```

**Create missing maps and arrays**
```bash
printf '%s\n' '{}' | mihomo yq '.a.b.[0] |= "bogs"' -
```

```yaml
a:
  b:
    - bogs
```

**Keep the target’s custom tag**
```bash
mihomo yq '.a = .b' - <<'YAML'
a: !cat meow
b: !dog woof
YAML
```

```yaml
a: !cat woof
b: !dog woof
```

**Replace the target’s custom tag**
```bash
mihomo yq '.a =c .b' - <<'YAML'
a: !cat meow
b: !dog woof
YAML
```

```yaml
a: !dog woof
b: !dog woof
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### With {: #with }

Run a block of updates relative to each selected node and return the enclosing
document. This keeps a long path in one place and makes sibling fields accessible in
each update.

**Update a value and its style**
```bash
mihomo yq 'with(.a.deeply.nested; . = "newValue" | . style="single")' - <<'YAML'
a:
  deeply:
    nested: value
YAML
```

```yaml
a:
  deeply:
    nested: 'newValue'
```

**Edit several nested properties**
```bash
mihomo yq 'with(.a.deeply; .nested = "newValue" | .other= "newThing")' - <<'YAML'
a:
  deeply:
    nested: value
    other: thing
YAML
```

```yaml
a:
  deeply:
    nested: newValue
    other: newThing
```

**Update array items relative to each item**
```bash
mihomo yq 'with(.myArray[]; .b = .a + " yum")' - <<'YAML'
myArray:
  - a: apple
  - a: banana
YAML
```

```yaml
myArray:
  - a: apple
    b: apple yum
  - a: banana
    b: banana yum
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Delete {: #delete }

Remove selected map entries or array elements and return the enclosing document. An
unmatched selection leaves the input unchanged. Use [delpaths](operators-traverse.md#path) when the paths
are already stored as arrays.

**Delete a map entry**
```bash
mihomo yq 'del(.b)' - <<'YAML'
a: cat
b: dog
YAML
```

```yaml
a: cat
```

**Delete a nested field**
```bash
mihomo yq 'del(.a.a1)' - <<'YAML'
a:
  a1: fred
  a2: frood
YAML
```

```yaml
a:
  a2: frood
```

**Delete an array element**
```bash
mihomo yq 'del(.[1])' - <<'YAML'
- 1
- 2
- 3
YAML
```

```yaml
- 1
- 3
```

**Delete a nested array element**
```bash
mihomo yq 'del(.[0].a)' - <<'YAML'
- a: cat
  b: dog
YAML
```

```yaml
- b: dog
```

**Leave unmatched entries intact**
```bash
mihomo yq 'del(.c)' - <<'YAML'
a: cat
b: dog
YAML
```

```yaml
a: cat
b: dog
```

**Delete matching entries**
```bash
mihomo yq 'del( .[] | select(. == "*at") )' - <<'YAML'
a: cat
b: dog
c: bat
YAML
```

```yaml
b: dog
```

**Delete matching keys recursively**
```bash
mihomo yq 'del(.. | select(has("name")).name)' - <<'YAML'
a:
  name: frog
  b:
    name: blog
    age: 12
YAML
```

```yaml
a:
  b:
    age: 12
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Pick {: #pick }

Retain only the requested map keys or array indices. Supply the keys or indices in an
array, in the desired result order.

**Choose map keys**
```bash
mihomo yq '.myMap |= pick(["hamster", "cat", "goat"])' - <<'YAML'
myMap:
  cat: meow
  dog: bark
  thing: hamster
  hamster: squeak
YAML
```

```yaml
myMap:
  hamster: squeak
  cat: meow
```

**Put one key first and keep the others**
```bash
mihomo yq '.myMap |= pick( (["thing"] + keys) | unique)' - <<'YAML'
myMap:
  cat: meow
  dog: bark
  thing: hamster
  hamster: squeak
YAML
```

```yaml
myMap:
  thing: hamster
  cat: meow
  dog: bark
  hamster: squeak
```

**Choose array indices**
```bash
mihomo yq 'pick([2, 0, 734, -5])' - <<'YAML'
- cat
- leopard
- lion
YAML
```

```yaml
- lion
- cat
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Omit {: #omit }

Remove a list of map keys or array indices. This is useful for projecting a value
while leaving all fields except a few.

**Omit map keys**
```bash
mihomo yq '.myMap |= omit(["hamster", "cat", "goat"])' - <<'YAML'
myMap:
  cat: meow
  dog: bark
  thing: hamster
  hamster: squeak
YAML
```

```yaml
myMap:
  dog: bark
  thing: hamster
```

**Omit array indices**
```bash
mihomo yq 'omit([2, 0, 734, -5])' - <<'YAML'
- cat
- leopard
- lion
YAML
```

```yaml
- leopard
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Entries {: #entries }

`to_entries` produces an array of `key` and `value` pairs. `from_entries` builds a
map, even from numeric keys. `with_entries(expression)` transforms the pairs and
rebuilds the map. Use it to rename, sort or filter keys.

**List the entries of a map**
```bash
mihomo yq 'to_entries' - <<'YAML'
a: 1
b: 2
YAML
```

```yaml
- key: a
  value: 1
- key: b
  value: 2
```

**List indexed array entries**
```bash
mihomo yq 'to_entries' - <<'YAML'
- a
- b
YAML
```

```yaml
- key: 0
  value: a
- key: 1
  value: b
```

**List entries of null**
```bash
printf '%s\n' 'null' | mihomo yq 'to_entries' -
```

No output.

**Rebuild a map from entries**
```bash
mihomo yq 'to_entries | from_entries' - <<'YAML'
a: 1
b: 2
YAML
```

```yaml
a: 1
b: 2
```

**Build a map with numeric keys**
```bash
mihomo yq 'to_entries | from_entries' - <<'YAML'
- a
- b
YAML
```

```yaml
0: a
1: b
```

**Rename keys**
```bash
mihomo yq 'with_entries(.key |= "KEY_" + .)' - <<'YAML'
a: 1
b: 2
YAML
```

```yaml
KEY_a: 1
KEY_b: 2
```

**Rename keys recursively**
```bash
mihomo yq '(.. | select(tag=="!!map")) |= with_entries(.key |= "KEY_" + .)' - <<'YAML'
a: 1
b:
  b_a: nested
  b_b: thing
YAML
```

```yaml
KEY_a: 1
KEY_b:
  KEY_b_a: nested
  KEY_b_b: thing
```

**Sort map keys in descending order**
```bash
mihomo yq 'to_entries | sort_by(.key) | reverse | from_entries' - <<'YAML'
a: 1
c: 3
b: 2
YAML
```

```yaml
c: 3
b: 2
a: 1
```

**Filter entries by value**
```bash
mihomo yq 'with_entries(select(.value | has("b")))' - <<'YAML'
a:
  b: bird
c:
  d: dog
YAML
```

```yaml
a:
  b: bird
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Array to map {: #array-to-map }

Use each array index as a numeric map key. Null elements are skipped, so the resulting
keys can have gaps.

**Keep the original indices of non-null items**
```bash
mihomo yq '.cool |= array_to_map' - <<'YAML'
cool:
  - null
  - null
  - hello
YAML
```

```yaml
cool:
  2: hello
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Map {: #map }

`map(expression)` evaluates the expression for each child and collects the results in
an array. Use `map_values(expression)` to retain map keys. A value that produces no
results can remove its entry.

**Transform each array element**
```bash
mihomo yq 'map(. + 1)' - <<'YAML'
- 1
- 2
- 3
YAML
```

```yaml
- 2
- 3
- 4
```

**Transform each map value**
```bash
mihomo yq 'map_values(. + 1)' - <<'YAML'
a: 1
b: 2
c: 3
YAML
```

```yaml
a: 2
b: 3
c: 4
```

**Remove entries while mapping**
```bash
mihomo yq 'map_values(select(. != null))' - <<'YAML'
a: 1
b: null
c: 3
YAML
```

```yaml
a: 1
c: 3
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Reduce {: #reduce }

Fold a sequence of results into a single value. The `ireduce` operator goes between
the variable binding and the parenthesised block. For each iteration `.` is the
accumulator and `$item` is the next input. Start with `0` for a sum, `{}` for a map or
`[]` for an array. Use `eval-all` when the inputs come from different documents.

**Sum numbers**
```bash
mihomo yq '.[] as $item ireduce (0; . + $item)' - <<'YAML'
- 10
- 2
- 5
- 3
YAML
```

```yaml
20
```

#### Merge every document {: #merge-every-document }

`eval-all` makes all the documents available to the same reduction. Later maps supply the values for overlapping fields.

Save as `sample.yml`.

```yaml
a: cat
```

Save as `another.yml`.

```yaml
b: dog
```

```bash
mihomo yq eval-all '. as $item ireduce ({}; . * $item )' sample.yml another.yml
```

```yaml
a: cat
b: dog
```

**Index an array by a field**
```bash
mihomo yq '.[] as $item ireduce ({}; .[$item | .name] = ($item | .has) )' - <<'YAML'
- name: Cathy
  has: apples
- name: Bob
  has: bananas
YAML
```

```yaml
Cathy: apples
Bob: bananas
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Flatten {: #flatten }

Remove nesting from an array. The optional depth limits how many array levels are
removed. Maps within the array are retained.

**Remove all nested array levels**
```bash
mihomo yq 'flatten' - <<'YAML'
- 1
- - 2
- - - 3
YAML
```

```yaml
- 1
- 2
- 3
```

**Remove one level**
```bash
mihomo yq 'flatten(1)' - <<'YAML'
- 1
- - 2
- - - 3
YAML
```

```yaml
- 1
- 2
- - 3
```

**Flatten an empty array**
```bash
printf '%s\n' '- []' | mihomo yq 'flatten' -
```

```yaml
[]
```

**Keep maps intact**
```bash
mihomo yq 'flatten' - <<'YAML'
- foo: bar
- - foo: baz
YAML
```

```yaml
- foo: bar
- foo: baz
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Group by {: #group-by }

Partition an array into arrays of items sharing a computed key. Items with a missing
grouping field can appear together in a null group.

**Group items by a field**
```bash
mihomo yq 'group_by(.foo)' - <<'YAML'
- foo: 1
  bar: 10
- foo: 3
  bar: 100
- foo: 1
  bar: 1
YAML
```

```yaml
- - foo: 1
    bar: 10
  - foo: 1
    bar: 1
- - foo: 3
    bar: 100
```

**Group items with missing or null keys**
```bash
mihomo yq 'group_by(.foo)' - <<'YAML'
- cat: dog
- foo: 1
  bar: 10
- foo: 3
  bar: 100
- no: foo for you
- foo: 1
  bar: 1
YAML
```

```yaml
- - cat: dog
  - no: foo for you
- - foo: 1
    bar: 10
  - foo: 1
    bar: 1
- - foo: 3
    bar: 100
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Pivot {: #pivot }

Transpose rows of arrays into columns, or turn rows of maps into a map of column
arrays. Missing cells are represented by null values.

**Transpose arrays**
```bash
mihomo yq 'pivot' - <<'YAML'
- - foo
  - bar
  - baz
- - sis
  - boom
  - bah
YAML
```

```yaml
- - foo
  - sis
- - bar
  - boom
- - baz
  - bah
```

**Transpose rows of different lengths**
```bash
mihomo yq 'pivot' - <<'YAML'
- - foo
  - bar
  - baz
- - sis
  - boom
  - bah
  - blah
YAML
```

```yaml
- - foo
  - sis
- - bar
  - boom
- - baz
  - bah
- -
  - blah
```

**Turn maps into columns**
```bash
mihomo yq 'pivot' - <<'YAML'
- foo: a
  bar: b
  baz: c
- foo: x
  bar: y
  baz: z
YAML
```

```yaml
foo:
  - a
  - x
bar:
  - b
  - y
baz:
  - c
  - z
```

**Handle missing fields**
```bash
mihomo yq 'pivot' - <<'YAML'
- foo: a
  bar: b
  baz: c
- foo: x
  bar: y
  baz: z
  what: ever
YAML
```

```yaml
foo:
  - a
  - x
bar:
  - b
  - y
baz:
  - c
  - z
what:
  -
  - ever
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Sort {: #sort }

Sort by scalar values or by one or more fields. Equal sort keys keep their relative
order. For maps, sort by value or use `key` in the expression. Pipe the sorted result
into `reverse` for descending order.

**Sort by a string field**
```bash
mihomo yq 'sort_by(.a)' - <<'YAML'
- a: banana
- a: cat
- a: apple
YAML
```

```yaml
- a: apple
- a: banana
- a: cat
```

**Sort by multiple fields**
```bash
mihomo yq 'sort_by(.a, .b)' - <<'YAML'
- a: dog
- a: cat
  b: banana
- a: cat
  b: apple
YAML
```

```yaml
- a: cat
  b: apple
- a: cat
  b: banana
- a: dog
```

**Sort in descending order**
```bash
mihomo yq 'sort_by(.a) | reverse' - <<'YAML'
- a: banana
- a: cat
- a: apple
YAML
```

```yaml
- a: cat
- a: banana
- a: apple
```

**Sort a nested array**
```bash
mihomo yq '.cool |= sort_by(.a)' - <<'YAML'
cool:
  - a: banana
  - a: cat
  - a: apple
YAML
```

```yaml
cool:
  - a: apple
  - a: banana
  - a: cat
```

**Sort maps by their first key**
```bash
mihomo yq '.cool |= sort_by(keys | .[0])' - <<'YAML'
cool:
  - b: banana
  - a: banana
  - c: banana
YAML
```

```yaml
cool:
  - a: banana
  - b: banana
  - c: banana
```

**Sort a map by value**
```bash
mihomo yq 'sort' - <<'YAML'
y: b
z: a
x: c
YAML
```

```yaml
z: a
y: b
x: c
```

**Sort a map by key**
```bash
mihomo yq 'sort_by(key | downcase)' - <<'YAML'
Y: b
z: a
x: c
YAML
```

```yaml
x: c
Y: b
z: a
```

**Preserve the order of equal keys**
```bash
mihomo yq 'sort_by(.a)' - <<'YAML'
- a: banana
  b: 1
- a: banana
  b: 2
- a: banana
  b: 3
- a: banana
  b: 4
YAML
```

```yaml
- a: banana
  b: 1
- a: banana
  b: 2
- a: banana
  b: 3
- a: banana
  b: 4
```

**Sort by a number**
```bash
mihomo yq 'sort_by(.a)' - <<'YAML'
- a: 10
- a: 100
- a: 1
YAML
```

```yaml
- a: 1
- a: 10
- a: 100
```

**Sort by a custom date field**
```bash
mihomo yq 'with_dtf("02-Jan-2006"; sort_by(.a))' - <<'YAML'
- a: 12-Jun-2011
- a: 23-Dec-2010
- a: 10-Aug-2011
YAML
```

```yaml
- a: 23-Dec-2010
- a: 12-Jun-2011
- a: 10-Aug-2011
```

**Sort mixed values with nulls first**
```bash
mihomo yq 'sort' - <<'YAML'
- 8
- 3
- null
- 6
- true
- false
- cat
YAML
```

```yaml
- null
- false
- true
- 3
- 6
- 8
- cat
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Sort keys {: #sort-keys }

Sort map keys by their string values. Use `sort_keys(..)` to visit nested maps without
reordering arrays. Sorting can move aliases before their anchors. Expand aliases
before sorting if the output needs to stand alone.

**Sort the keys of one map**
```bash
mihomo yq 'sort_keys(.)' - <<'YAML'
c: frog
a: blah
b: bing
YAML
```

```yaml
a: blah
b: bing
c: frog
```

**Sort keys recursively**
```bash
mihomo yq 'sort_keys(..)' - <<'YAML'
bParent:
  c: dog
  array:
    - 3
    - 1
    - 2
aParent:
  z: donkey
  x:
    - c: yum
      b: delish
    - b: ew
      a: apple
YAML
```

```yaml
aParent:
  x:
    - b: delish
      c: yum
    - a: apple
      b: ew
  z: donkey
bParent:
  array:
    - 3
    - 1
    - 2
  c: dog
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Reverse {: #reverse }

Return an array in reverse order. Combine with `sort_by` to display the largest or
latest values first.

**Reverse an array**
```bash
mihomo yq 'reverse' - <<'YAML'
- 1
- 2
- 3
YAML
```

```yaml
- 3
- 2
- 1
```

**Sort a string field in descending order**
```bash
mihomo yq 'sort_by(.a) | reverse' - <<'YAML'
- a: banana
- a: cat
- a: apple
YAML
```

```yaml
- a: cat
- a: banana
- a: apple
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)
