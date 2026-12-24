# Aggregate and merge

### Shuffle {: #shuffle }

Randomise the order of an array. Results vary between runs. The random generator is
unsuitable for cryptographic purposes.

**Shuffle an array**
```bash
mihomo yq 'shuffle' - <<'YAML'
- 1
- 2
- 3
- 4
- 5
YAML
```

One possible result

```yaml
- 5
- 2
- 4
- 1
- 3
```

**Shuffle a nested array**
```bash
mihomo yq '.cool |= shuffle' - <<'YAML'
cool:
  - 1
  - 2
  - 3
  - 4
  - 5
YAML
```

One possible result

```yaml
cool:
  - 5
  - 2
  - 4
  - 1
  - 3
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Unique {: #unique }

Keep the first occurrence of each distinct value in input order. Use
`unique_by(.name)` to compare just one field. Different spellings of null can survive
`unique`. To treat them alike in an array of nulls, compare their tags.

**Remove duplicate scalars**
```bash
mihomo yq 'unique' - <<'YAML'
- 2
- 1
- 3
- 2
YAML
```

```yaml
- 2
- 1
- 3
```

**Compare different spellings of null**
```bash
mihomo yq 'unique' - <<'YAML'
- ~
- null
- ~
- null
YAML
```

```yaml
- ~
- null
```

**Group nulls by tag**
```bash
mihomo yq 'unique_by(tag)' - <<'YAML'
- ~
- null
- ~
- null
YAML
```

```yaml
- ~
```

**Remove duplicate maps**
```bash
mihomo yq 'unique' - <<'YAML'
- name: harry
  pet: cat
- name: billy
  pet: dog
- name: harry
  pet: cat
YAML
```

```yaml
- name: harry
  pet: cat
- name: billy
  pet: dog
```

**Keep the first map for each field value**
```bash
mihomo yq 'unique_by(.name)' - <<'YAML'
- name: harry
  pet: cat
- name: billy
  pet: dog
- name: harry
  pet: dog
YAML
```

```yaml
- name: harry
  pet: cat
- name: billy
  pet: dog
```

**Remove duplicate arrays**
```bash
mihomo yq 'unique' - <<'YAML'
- - cat
  - dog
- - cat
  - sheep
- - cat
  - dog
YAML
```

```yaml
- - cat
  - dog
- - cat
  - sheep
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Minimum {: #minimum }

Return the smallest value of an array. An empty array produces no result.

**Find the smallest integer**
```bash
mihomo yq 'min' - <<'YAML'
- 99
- 16
- 12
- 6
- 66
YAML
```

```yaml
6
```

**Find the smallest string**
```bash
mihomo yq 'min' - <<'YAML'
- foo
- bar
- baz
YAML
```

```yaml
bar
```

**Find the minimum of an empty array**
```bash
printf '%s\n' '[]' | mihomo yq 'min' -
```

No output.

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Maximum {: #maximum }

Return the largest value of an array. An empty array produces no result.

**Find the largest integer**
```bash
mihomo yq 'max' - <<'YAML'
- 99
- 16
- 12
- 6
- 66
YAML
```

```yaml
99
```

**Find the largest string**
```bash
mihomo yq 'max' - <<'YAML'
- foo
- bar
- baz
YAML
```

```yaml
foo
```

**Find the maximum of an empty array**
```bash
printf '%s\n' '[]' | mihomo yq 'max' -
```

No output.

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Add {: #add }

Add numbers, concatenate strings or arrays, append an item to an array, add a duration
to a timestamp, or merge maps one level deep. For nested maps see
[multiply and merge](#multiply-and-merge). Use `+=` to assign the result back to a
path.

**Concatenate two arrays**
```bash
mihomo yq '.a + .b' - <<'YAML'
a:
  - 1
  - 2
b:
  - 3
  - 4
YAML
```

```yaml
- 1
- 2
- 3
- 4
```

**Extend an existing array**
```bash
mihomo yq '.a += .b' - <<'YAML'
a: [1,2]
b:
  - 3
  - 4
YAML
```

```yaml
a: [1, 2, 3, 4]
b:
  - 3
  - 4
```

**Add null to an array**
```bash
mihomo yq '.a + null' - <<'YAML'
a:
  - 1
  - 2
YAML
```

```yaml
- 1
- 2
```

**Append one element**
```bash
mihomo yq '.a += "cat"' - <<'YAML'
a: ['dog']
YAML
```

```yaml
a: ['dog', 'cat']
```

**Prepend one element**
```bash
mihomo yq '.a = ["cat"] + .a' - <<'YAML'
a:
  - dog
YAML
```

```yaml
a:
  - cat
  - dog
```

**Append a map**
```bash
mihomo yq '.a + {"cat": "meow"}' - <<'YAML'
a:
  - dog: woof
YAML
```

```yaml
- dog: woof
- cat: meow
```

**Append to several nested arrays**
```bash
mihomo yq '.a[].b += ["mouse"]' - <<'YAML'
a:
  a1:
    b:
      - cat
  a2:
    b:
      - dog
  a3: {}
YAML
```

```yaml
a:
  a1:
    b:
      - cat
      - mouse
  a2:
    b:
      - dog
      - mouse
  a3:
    b:
      - mouse
```

**Concatenate strings**
```bash
mihomo yq '.a += .b' - <<'YAML'
a: cat
b: meow
YAML
```

```yaml
a: catmeow
b: meow
```

**Add a floating-point value**
```bash
mihomo yq '.a = .a + .b' - <<'YAML'
a: 3
b: 4.9
YAML
```

```yaml
a: 7.9
b: 4.9
```

**Add integers**
```bash
mihomo yq '.a = .a + .b' - <<'YAML'
a: 3
b: 4
YAML
```

```yaml
a: 7
b: 4
```

**Increment each value**
```bash
mihomo yq '.[] += 1' - <<'YAML'
a: 3
b: 5
YAML
```

```yaml
a: 4
b: 6
```

**Add a duration**
```bash
printf '%s\n' 'a: 2021-01-01T00:00:00Z' | mihomo yq '.a += "3h10m"' -
```

```yaml
a: 2021-01-01T03:10:00Z
```

**Add a duration with a custom time layout**
```bash
mihomo yq 'with_dtf("Monday, 02-Jan-06 at 3:04PM MST", .a += "3h1m")' - <<'YAML'
a: Saturday, 15-Dec-01 at 2:59AM GMT
YAML
```

```yaml
a: Saturday, 15-Dec-01 at 6:00AM GMT
```

**Add a value to null**
```bash
mihomo yq --null-input 'null + "cat"'
```

```yaml
cat
```

**Merge maps one level deep**
```bash
mihomo yq '.a += .b' - <<'YAML'
a:
  thing:
    name: Astuff
    value: x
  a1: cool
b:
  thing:
    name: Bstuff
    legs: 3
  b1: neat
YAML
```

```yaml
a:
  thing:
    name: Bstuff
    legs: 3
  a1: cool
  b1: neat
b:
  thing:
    name: Bstuff
    legs: 3
  b1: neat
```

**Concatenate tagged strings**
```bash
mihomo yq '.a += .b' - <<'YAML'
a: !horse cat
b: !goat _meow
YAML
```

```yaml
a: !horse cat_meow
b: !goat _meow
```

**Add tagged numbers**
```bash
mihomo yq '.a += .b' - <<'YAML'
a: !horse 1.2
b: !goat 2.3
YAML
```

```yaml
a: !horse 3.5
b: !goat 2.3
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Subtract {: #subtract }

Subtract numbers or durations. With two arrays, remove items on the left that occur on
the right. The comparison also handles nested arrays and maps.

**Subtract arrays**
```bash
mihomo yq --null-input '[1,2] - [2,3]'
```

```yaml
- 1
```

**Remove a nested array**
```bash
mihomo yq --null-input '[[1], 1, 2] - [[1], 3]'
```

```yaml
- 1
- 2
```

**Remove a nested map**
```bash
mihomo yq '. - [{"c": "d", "a": "b"}]' - <<'YAML'
- a: b
  c: d
- a: b
YAML
```

```yaml
- a: b
```

**Subtract floating-point values**
```bash
mihomo yq '.a = .a - .b' - <<'YAML'
a: 3
b: 4.5
YAML
```

```yaml
a: -1.5
b: 4.5
```

**Subtract integers**
```bash
mihomo yq '.a = .a - .b' - <<'YAML'
a: 3
b: 4
YAML
```

```yaml
a: -1
b: 4
```

**Decrement numbers**
```bash
mihomo yq '.[] -= 1' - <<'YAML'
a: 3
b: 5
YAML
```

```yaml
a: 2
b: 4
```

**Subtract a duration**
```bash
printf '%s\n' 'a: 2021-01-01T03:10:00Z' | mihomo yq '.a -= "3h10m"' -
```

```yaml
a: 2021-01-01T00:00:00Z
```

**Subtract a duration with a custom layout**
```bash
mihomo yq 'with_dtf("Monday, 02-Jan-06 at 3:04PM MST", .a -= "3h1m")' - <<'YAML'
a: Saturday, 15-Dec-01 at 6:00AM GMT
YAML
```

```yaml
a: Saturday, 15-Dec-01 at 2:59AM GMT
```

**Subtract tagged numbers**
```bash
mihomo yq '.a -= .b' - <<'YAML'
a: !horse 2
b: !goat 1
YAML
```

```yaml
a: !horse 1
b: !goat 1
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Multiply and merge {: #multiply-and-merge }

Multiply numbers or repeat a string an integer number of times. For maps, recursively
merge matching keys. By default the right array replaces the left. `.a * .b` returns
the merged value. Use `.a *= .b` to return the full document with `.a` updated.

Combine suffixes directly after `*`. For example, `*?+` appends array values only
at existing fields.

| Suffix | Effect |
| --- | --- |
| `+` | Append arrays. |
| `d` | Merge array elements by position. |
| `?` | Only update fields already present on the left. |
| `n` | Only add fields absent from the left. |
| `c` | Replace custom tags with the incoming tags. |

For two files you can also use `mihomo yq '. *= load("local.yml")' base.yml`.
For arrays where the same item can appear at different positions, see
[merge arrays by a shared key](#merge-arrays-by-a-shared-key).

**Multiply integers**
```bash
mihomo yq '.a *= .b' - <<'YAML'
a: 3
b: 4
YAML
```

```yaml
a: 12
b: 4
```

**Repeat a string field**
```bash
printf '%s\n' 'b: banana' | mihomo yq '.b * 4' -
```

```yaml
bananabananabananabanana
```

**Repeat a string with the multiplier first**
```bash
printf '%s\n' 'b: banana' | mihomo yq '4 * .b' -
```

```yaml
bananabananabananabanana
```

**Repeat a literal string by a field value**
```bash
printf '%s\n' 'n: 4' | mihomo yq '"banana" * .n' -
```

```yaml
bananabananabananabanana
```

**Use a field as the multiplier**
```bash
printf '%s\n' 'n: 4' | mihomo yq '.n * "banana"' -
```

```yaml
bananabananabananabanana
```

**Return only the merged map**
```bash
mihomo yq '.a * .b' - <<'YAML'
a:
  field: me
  fieldA: cat
b:
  field:
    g: wizz
  fieldB: dog
YAML
```

```yaml
field:
  g: wizz
fieldA: cat
fieldB: dog
```

**Keep the parent map**
```bash
mihomo yq '. * {"a":.b}' - <<'YAML'
a:
  field: me
  fieldA: cat
b:
  field:
    g: wizz
  fieldB: dog
YAML
```

```yaml
a:
  field:
    g: wizz
  fieldA: cat
  fieldB: dog
b:
  field:
    g: wizz
  fieldB: dog
```

**Keep the style of the left map**
```bash
mihomo yq '. * {"a":.b}' - <<'YAML'
a: {things: great}
b:
  also: "me"
YAML
```

```yaml
a: {things: great, also: "me"}
b:
  also: "me"
```

**Replace an array**
```bash
mihomo yq '. * {"a":.b}' - <<'YAML'
a:
  - 1
  - 2
  - 3
b:
  - 3
  - 4
  - 5
YAML
```

```yaml
a:
  - 3
  - 4
  - 5
b:
  - 3
  - 4
  - 5
```

**Update existing fields only**
```bash
mihomo yq '.a *? .b' - <<'YAML'
a:
  thing: one
  cat: frog
b:
  missing: two
  thing: two
YAML
```

```yaml
thing: two
cat: frog
```

**Add new fields only**
```bash
mihomo yq '.a *n .b' - <<'YAML'
a:
  thing: one
  cat: frog
b:
  missing: two
  thing: two
YAML
```

```yaml
thing: one
cat: frog
missing: two
```

**Append arrays**
```bash
mihomo yq '.a *+ .b' - <<'YAML'
a:
  array:
    - 1
    - 2
    - animal: dog
  value: coconut
b:
  array:
    - 3
    - 4
    - animal: cat
  value: banana
YAML
```

```yaml
array:
  - 1
  - 2
  - animal: dog
  - 3
  - 4
  - animal: cat
value: banana
```

**Append arrays at existing fields only**
```bash
mihomo yq '.a *?+ .b' - <<'YAML'
a:
  thing:
    - 1
    - 2
b:
  thing:
    - 3
    - 4
  another:
    - 1
YAML
```

```yaml
thing:
  - 1
  - 2
  - 3
  - 4
```

**Merge arrays by position**
```bash
mihomo yq '.a *d .b' - <<'YAML'
a:
  - name: fred
    age: 12
  - name: bob
    age: 32
b:
  - name: fred
    age: 34
YAML
```

```yaml
- name: fred
  age: 34
- name: bob
  age: 32
```

#### Merge arrays by a shared key {: #merge-arrays-by-a-shared-key }

The two arrays use `.a` as an identifier. First, combine them and turn each
item into a one-entry map keyed by its identifier. Fold those maps with `*` so
that an incoming item only changes the fields it supplies. Collect the values
back into an array and write it to the original path in the first document.

The three environment values are expressions. Use trusted paths for `idPath`,
`originalPath` and `otherPath`. This technique is adapted from
[Kev’s merge example](https://stackoverflow.com/a/70109529/1168223).

Save as `sample.yml`.

```yaml
myArray:
  - a: apple
    b: appleB
  - a: kiwi
    b: kiwiB
  - a: banana
    b: bananaB
something: else
```

Save as `another.yml`.

```yaml
newArray:
  - a: banana
    c: bananaC
  - a: apple
    b: appleB2
  - a: dingo
    c: dingoC
```

```bash
idPath=".a" originalPath=".myArray" otherPath=".newArray" mihomo yq ea '
  (
    (
      (eval(strenv(originalPath)) + eval(strenv(otherPath))) |
      .[] | {(eval(strenv(idPath))): .}
    ) as $item ireduce ({}; . * $item)
    | [.[]]
  ) as $mergedArray
  | select(fi == 0) | (eval(strenv(originalPath))) = $mergedArray
' sample.yml another.yml
```

```yaml
myArray:
  - a: apple
    b: appleB2
  - a: kiwi
    b: kiwiB
  - a: banana
    b: bananaB
    c: bananaC
  - a: dingo
    c: dingoC
something: else
```

**Wrap a value under a new key**
```bash
mihomo yq '. * {"a": {"c": .a}}' - <<'YAML'
a: cat
b: dog
YAML
```

```yaml
a:
  c: cat
b: dog
```

**Merge values containing aliases**

An extracted fragment can contain an alias whose anchor is elsewhere in the input. Apply `explode(.)` to the source before extracting it if the result will be used alone.

```bash
mihomo yq '.c * .b' - <<'YAML'
a: &cat
  c: frog
b:
  f: *cat
c:
  g: thongs
YAML
```

```yaml
g: thongs
f: *cat
```

**Copy an anchor name**
```bash
mihomo yq '.c * .a' - <<'YAML'
a:
  c: &cat frog
b:
  f: *cat
c:
  g: thongs
YAML
```

```yaml
g: thongs
c: &cat frog
```

**Merge maps containing merge keys**
```bash
mihomo yq '.foobar * .foobarList' - <<'YAML'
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
c: foobarList_c
<<:
  - *foo
  - *bar
thing: foobar_thing
b: foobarList_b
```

**Multiply tagged numbers**
```bash
mihomo yq '.a = .a * .b' - <<'YAML'
a: !horse 2
b: !goat 3
YAML
```

```yaml
a: !horse 6
b: !goat 3
```

**Merge tagged maps**
```bash
mihomo yq '.a = .a * .b' - <<'YAML'
a: !horse
  cat: meow
b: !goat
  dog: woof
YAML
```

```yaml
a: !horse
  cat: meow
  dog: woof
b: !goat
  dog: woof
```

**Replace custom tags**
```bash
mihomo yq '.a *=c .b' - <<'YAML'
a: !horse
  cat: meow
b: !goat
  dog: woof
YAML
```

```yaml
a: !goat
  cat: meow
  dog: woof
b: !goat
  dog: woof
```

**Merge null with a map**
```bash
mihomo yq --null-input 'null * {"some": "thing"}'
```

```yaml
some: thing
```

**Merge a map with null**
```bash
mihomo yq --null-input '{"some": "thing"} * null'
```

```yaml
some: thing
```

**Merge null with an array**
```bash
mihomo yq --null-input 'null * ["some"]'
```

```yaml
- some
```

**Merge an array with null**
```bash
mihomo yq --null-input '["some"] * null'
```

```yaml
- some
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Divide {: #divide }

Divide numbers or split a string on a string delimiter. A division by zero can produce
an infinity. Check the divisor before emitting a result for JSON.

**Split a string**
```bash
mihomo yq '.c = .a / .b' - <<'YAML'
a: cat_meow
b: _
YAML
```

```yaml
a: cat_meow
b: _
c:
  - cat
  - meow
```

**Divide numbers**
```bash
mihomo yq '.a = .a / .b' - <<'YAML'
a: 12
b: 2.5
YAML
```

```yaml
a: 4.8
b: 2.5
```

**Divide by zero**
```bash
mihomo yq '.a = .a / 0 | .b = .b / 0' - <<'YAML'
a: 1
b: -1
YAML
```

```yaml
a: +Inf
b: -Inf
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Modulo {: #modulo }

Compute a numeric remainder. An integer divisor of zero with integer operands causes
an error. Floating-point remainder by zero can yield `NaN`.

**Compute an integer remainder**
```bash
mihomo yq '.a = .a % .b' - <<'YAML'
a: 13
b: 2
YAML
```

```yaml
a: 1
b: 2
```

**Compute a floating-point remainder**
```bash
mihomo yq '.a = .a % .b' - <<'YAML'
a: 12
b: 2.5
YAML
```

```yaml
a: 2
b: 2.5
```

**Use a zero divisor with integers**
```bash
mihomo yq '.a = .a % .b' - <<'YAML'
a: 1
b: 0
YAML
```

Expected standard error (exit status 1)

```text
Error: cannot modulo by 0
```

**Use a zero divisor with floating-point arithmetic**
```bash
mihomo yq '.a = .a % .b' - <<'YAML'
a: 1.1
b: 0
YAML
```

```yaml
a: NaN
b: 0
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### To number {: #to-number }

Convert numeric strings into numbers. Existing numbers pass through. A value that
cannot be converted, such as null, raises an error with its path.

**Parse numeric strings**
```bash
mihomo yq '.[] | to_number' - <<'YAML'
- "3"
- "3.1"
- "-1e3"
YAML
```

```yaml
3
3.1
-1e3
```

**Keep existing numbers**
```bash
mihomo yq '.[] | to_number' - <<'YAML'
- 3
- 3.1
- -1e3
YAML
```

```yaml
3
3.1
-1e3
```

**Try to convert null**
```bash
mihomo yq --null-input '.a.b | to_number'
```

Expected standard error (exit status 1)

```text
Error: cannot convert node value [null] at path a.b of tag !!null to number
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)
