# Recipes {: #recipes }

- [Find matching items](#find-matching-items) · [Update matching items](#update-matching-items)
- [Prune a tree](#prune-a-tree) · [Work inside each item](#work-inside-each-item)
- [Sort by a field](#sort-by-a-field) · [Build a distinct list](#build-a-distinct-list)
- [Format shell arrays](#format-shell-arrays) · [Format nested data](#format-nested-data)
- [Merge arrays by a shared key](operators-aggregate.md#merge-arrays-by-a-shared-key) · [Merge every document](operators-update.md#merge-every-document)

### Find matching items {: #find-matching-items }

Iterate with `.[]`. The condition inside `select` sees one map at a time. Each match
passes through with all of its fields.

```bash
mihomo yq '.[] | select(.name == "Foo")' - <<'YAML'
- name: Foo
  numBuckets: 0
- name: Bar
  numBuckets: 0
YAML
```

```yaml
name: Foo
numBuckets: 0
```

### Update matching items {: #update-matching-items }

Parentheses keep the entire selection on the left of `|=`. Inside the update, `.` is
the old bucket count. The result still contains the unmatched item.

```bash
mihomo yq '(.[] | select(.name == "Foo") | .numBuckets) |= . + 1' - <<'YAML'
- name: Foo
  numBuckets: 0
- name: Bar
  numBuckets: 0
YAML
```

```yaml
- name: Foo
  numBuckets: 1
- name: Bar
  numBuckets: 0
```

### Prune a tree {: #prune-a-tree }

Walk the tree, select parents that have either requested key, then collect the
non-null children. Each child retains its original path. Starting with an empty map,
`ireduce` and `setpath` rebuild only those paths. Testing against null keeps false
values.

```bash
mihomo yq '(
  .. | select(has("child1") or has("child2")) |
  (.child1, .child2) | select(. != null)
) as $child ireduce ({}; setpath($child | path; $child))' - <<'YAML'
parentA:
  - bob
parentB:
  child1: i am child1
  child3: hiya
parentC:
  childX: cool
  child2: me child2
YAML
```

```yaml
parentB:
  child1: i am child1
parentC:
  child2: me child2
```

### Work inside each item {: #work-inside-each-item }

Use `with` to set the context to each array item. Both `.name` and `.type` now refer
to fields on that item. Add more updates inside the block with a pipe.

```bash
mihomo yq 'with(.myArray[]; .name = .name + " - " + .type)' - <<'YAML'
myArray:
  - name: Foo
    type: cat
  - name: Bar
    type: dog
YAML
```

```yaml
myArray:
  - name: Foo - cat
    type: cat
  - name: Bar - dog
    type: dog
```

### Sort by a field {: #sort-by-a-field }

Sort the array relative to its current value so the enclosing map survives. Pipe
`sort_by(.numBuckets)` through `reverse` for descending order.

```bash
mihomo yq '.myArray |= sort_by(.numBuckets)' - <<'YAML'
myArray:
  - name: Foo
    numBuckets: 1
  - name: Bar
    numBuckets: 0
YAML
```

```yaml
myArray:
  - name: Bar
    numBuckets: 0
  - name: Foo
    numBuckets: 1
```

### Build a distinct list {: #build-a-distinct-list }

Collect the names from matching entries, flatten the mixture of lists and scalar
names, sort, then discard duplicates.

```bash
mihomo yq '[.[] | select(.type == "foo") | .names] | flatten | sort | unique' - <<'YAML'
- type: foo
  names:
    - Fred
    - Catherine
- type: bar
  names:
    - Zelda
- type: foo
  names: Fred
- type: foo
  names: Ava
YAML
```

```yaml
- Ava
- Catherine
- Fred
```

### Format shell arrays {: #format-shell-arrays }

For known shell identifiers and non-empty string values, use `@sh` on each string
before joining array elements with spaces. The result shows Bash assignment syntax.
The keys are copied verbatim, so review them before using this output in a script.

```bash
mihomo yq '.[] | (
  (select(kind == "scalar") | key + "=" + (. | @sh)),
  (select(kind == "seq") | key + "=(" + (map(@sh) | join(" ")) + ")")
)' - <<'YAML'
var0: string0
var1: string1
fruit:
  - apple
  - banana
  - peach
YAML
```

```yaml
var0=string0
var1=string1
fruit=(apple banana peach)
```

### Format nested data {: #format-nested-data }

Join each path with underscores. Skip scalar children of arrays because their parent
already emits a complete array assignment. This recipe assumes shell-safe key names
and arrays of non-empty strings. For a general flattened representation, use
[shell variables](formats.md#shell-variables).

```bash
mihomo yq '.. | (
  (select(kind == "scalar" and (parent | kind) != "seq") |
    (path | join("_")) + "=" + (. | @sh)),
  (select(kind == "seq") |
    (path | join("_")) + "=(" + (map(@sh) | join(" ")) + ")")
)' - <<'YAML'
simple: string0
simpleArray:
  - apple
  - banana
  - peach
deep:
  property: value
  array:
    - cat
YAML
```

```yaml
simple=string0
deep_property=value
simpleArray=(apple banana peach)
deep_array=(cat)
```
