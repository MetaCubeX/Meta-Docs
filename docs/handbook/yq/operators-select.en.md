# Select and test

### Select {: #select }

Keep the current node when the test is truthy. Apply `.[]` first to select individual
children. Brackets collect the surviving nodes into a new array. To keep their
surrounding document in an update, parenthesise the complete selection.

**Match the end of a string**
```bash
mihomo yq '.[] | select(. == "*at")' - <<'YAML'
- cat
- goat
- dog
YAML
```

```yaml
cat
goat
```

**Match the beginning of a string**
```bash
mihomo yq '.[] | select(. == "go*")' - <<'YAML'
- go-kart
- goat
- dog
YAML
```

```yaml
go-kart
goat
```

**Match a substring with wildcards**
```bash
mihomo yq '.[] | select(. == "*go*")' - <<'YAML'
- ago
- go
- meow
- going
YAML
```

```yaml
ago
go
going
```

**Match a regular expression**
```bash
mihomo yq '.[] | select(test("[a-zA-Z]+_[0-9]$"))' - <<'YAML'
- this_0
- not_this
- nor_0_this
- thisTo_4
YAML
```

```yaml
this_0
thisTo_4
```

**Select map values**
```bash
mihomo yq '.[] | select(. == "cat" or test("og$"))' - <<'YAML'
things: cat
bob: goat
horse: dog
YAML
```

```yaml
cat
dog
```

**Filter map keys**
```bash
mihomo yq 'with_entries(select(.key | test("ame$")))' - <<'YAML'
name: bob
legs: 2
game: poker
YAML
```

```yaml
name: bob
game: poker
```

**Update several matching values**
```bash
mihomo yq '(.a.[] | select(. == "cat" or . == "goat")) |= "rabbit"' - <<'YAML'
a:
  things: cat
  bob: goat
  horse: dog
YAML
```

```yaml
a:
  things: rabbit
  bob: rabbit
  horse: dog
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Filter {: #filter }

Return an array of matching children, equivalent to `map(select(test))`. Filtering a
map this way returns its matching values. Use `with_entries(select(.value …))` to keep
the keys.

**Filter array elements**
```bash
mihomo yq 'filter(. < 3)' - <<'YAML'
- 1
- 2
- 3
YAML
```

```yaml
- 1
- 2
```

**Filter the values of a map**
```bash
mihomo yq 'filter(.things == "cool")' - <<'YAML'
c:
  things: cool
  frog: yes
d:
  things: hot
  frog: false
YAML
```

```yaml
- things: cool
  frog: yes
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### First {: #first }

Return the first child in iteration order, optionally restricting it to those passing
a test. For a map, the result is a value. No match, an empty collection or a scalar
input produces no output.

**Find the first matching element**
```bash
mihomo yq 'first(.a == "cat")' - <<'YAML'
- a: banana
- a: cat
- a: apple
YAML
```

```yaml
a: cat
```

**Keep only the first of several matches**
```bash
mihomo yq 'first(.a == "cat")' - <<'YAML'
- a: banana
- a: cat
  b: firstCat
- a: apple
- a: cat
  b: secondCat
YAML
```

```yaml
a: cat
b: firstCat
```

**Test a numeric field**
```bash
mihomo yq 'first(.a > 50)' - <<'YAML'
- a: 10
- a: 100
- a: 1
- a: 101
YAML
```

```yaml
a: 100
```

**Test a boolean field**
```bash
mihomo yq 'first(.a == true)' - <<'YAML'
- a: false
- a: true
  b: firstTrue
- a: false
- a: true
  b: secondTrue
YAML
```

```yaml
a: true
b: firstTrue
```

**Skip null values**
```bash
mihomo yq 'first(.a != null)' - <<'YAML'
- a: null
- a: cat
- a: apple
YAML
```

```yaml
a: cat
```

**Combine conditions**
```bash
mihomo yq 'first(.b > 4 and .b < 6)' - <<'YAML'
- a: dog
  b: 7
- a: cat
  b: 3
- a: apple
  b: 5
YAML
```

```yaml
a: apple
b: 5
```

**Search map values**
```bash
mihomo yq 'first(.a == "cat")' - <<'YAML'
x:
  a: banana
y:
  a: cat
z:
  a: apple
YAML
```

```yaml
a: cat
```

**Test a number in a map value**
```bash
mihomo yq 'first(.a > 50)' - <<'YAML'
x:
  a: 10
y:
  a: 100
z:
  a: 101
YAML
```

```yaml
a: 100
```

**Search a nested array**
```bash
mihomo yq '.items | first(.a == "cat")' - <<'YAML'
items:
  - a: banana
  - a: cat
  - a: apple
YAML
```

```yaml
a: cat
```

**Search with no matches**
```bash
mihomo yq 'first(.a == "dog")' - <<'YAML'
- a: banana
- a: cat
- a: apple
YAML
```

No output.

**Search an empty array**
```bash
printf '%s\n' '[]' | mihomo yq 'first(.a == "cat")' -
```

No output.

**Search a scalar**
```bash
printf '%s\n' 'hello' | mihomo yq 'first(. == "hello")' -
```

No output.

**Search null**
```bash
printf '%s\n' 'null' | mihomo yq 'first(. == "hello")' -
```

No output.

**Match a string pattern**
```bash
mihomo yq 'first(.a | test("^c"))' - <<'YAML'
- a: banana
- a: cat
- a: apple
YAML
```

```yaml
a: cat
```

**Test a string’s length**
```bash
mihomo yq 'first(.a | length > 4)' - <<'YAML'
- a: hi
- a: hello
- a: world
YAML
```

```yaml
a: hello
```

**Search an array of strings**
```bash
mihomo yq 'first(. == "cat")' - <<'YAML'
- banana
- cat
- apple
YAML
```

```yaml
cat
```

**Search an array of numbers**
```bash
mihomo yq 'first(. > 50)' - <<'YAML'
- 10
- 100
- 1
YAML
```

```yaml
100
```

**Take the first value without a test**
```bash
mihomo yq 'first' - <<'YAML'
- 10
- 100
- 1
YAML
```

```yaml
10
```

**Take the first map without a test**
```bash
mihomo yq 'first' - <<'YAML'
- a: 10
- a: 100
YAML
```

```yaml
a: 10
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Has {: #has }

Check whether a map contains a key or an array contains an index. An existing key with
a null value still exists. Apply `has` to the parent of the field in question.

**Check for a map key**
```bash
mihomo yq '.[] | has("a")' - <<'YAML'
- a: yes
- a: ~
- a:
- b: nope
YAML
```

```yaml
true
true
true
false
```

**Check for a nested key**
```bash
mihomo yq '.[] | select(.a.b | has("c"))' - <<'YAML'
- a:
    b:
      c: cat
- a:
    b:
      d: dog
YAML
```

```yaml
a:
  b:
    c: cat
```

**Check for an array index**
```bash
mihomo yq '.[] | has(1)' - <<'YAML'
- []
- [1]
- [1, 2]
- [1, null]
- [1, 2, 3]

YAML
```

```yaml
false
false
true
true
true
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Contains {: #contains }

Strings use substring matching. For maps, each requested key and value must be
contained. For arrays, each requested item must be contained in some element.
Containment is recursive, so `["cats"] | contains(["cat"])` is true.

**Match each requested substring in an array**
```bash
mihomo yq 'contains(["baz", "bar"])' - <<'YAML'
- foobar
- foobaz
- blarp
YAML
```

```yaml
true
```

**Check for exact array elements by subtraction**

Subtract the input from the requested list. If any whole strings remain, the input lacks at least one requested element.

```bash
mihomo yq '["baz", "bar"] - . | length == 0' - <<'YAML'
- foobar
- foobaz
- blarp
YAML
```

```yaml
false
```

**Match a map inside a nested array**
```bash
mihomo yq 'contains({"bar": [{"barp": 12}]})' - <<'YAML'
"foo": 12
"bar":
  - 1
  - 2
  - "barp": 12
    "blip": 13
YAML
```

```yaml
true
```

**Check for a missing nested value**
```bash
mihomo yq 'contains({"foo": 12, "bar": [{"barp": 15}]})' - <<'YAML'
"foo": 12
"bar":
  - 1
  - 2
  - "barp": 12
    "blip": 13
YAML
```

```yaml
false
```

**Find a substring**
```bash
printf '%s\n' 'foobar' | mihomo yq 'contains("bar")' -
```

```yaml
true
```

**Match the entire string**
```bash
printf '%s\n' 'meow' | mihomo yq 'contains("meow")' -
```

```yaml
true
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Equals {: #equals }

Test equality or inequality. In string comparisons, `*` on the right matches a run of
characters. Two missing fields compare equal because both resolve to null. For regular
expressions, see [strings](operators-string.md#strings).

**Match a string pattern**
```bash
mihomo yq '.[] | (. == "*at")' - <<'YAML'
- cat
- goat
- dog
YAML
```

```yaml
true
true
false
```

**Reject a string pattern**
```bash
mihomo yq '.[] | (. != "*at")' - <<'YAML'
- cat
- goat
- dog
YAML
```

```yaml
false
false
true
```

**Test numeric equality**
```bash
mihomo yq '.[] | (. == 4)' - <<'YAML'
- 3
- 4
- 5
YAML
```

```yaml
false
true
false
```

**Test numeric inequality**
```bash
mihomo yq '.[] | (. != 4)' - <<'YAML'
- 3
- 4
- 5
YAML
```

```yaml
true
false
true
```

**Compare two spellings of null**
```bash
mihomo yq --null-input 'null == ~'
```

```yaml
true
```

**Compare a missing field with a string**
```bash
printf '%s\n' 'a: frog' | mihomo yq 'select(.b != "thing")' -
```

```yaml
a: frog
```

**Compare two missing fields**
```bash
printf '%s\n' 'a: frog' | mihomo yq 'select(.b == .c)' -
```

```yaml
a: frog
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Compare {: #compare }

Compare numbers, strings or date and time values. Keep the operands comparable. Use
`to_number` for numeric strings and `with_dtf` for a custom date layout.

**Compare numbers with `>`**
```bash
mihomo yq '.a > .b' - <<'YAML'
a: 5
b: 4
YAML
```

```yaml
true
```

**Compare equal numbers with `>=`**
```bash
mihomo yq '.a >= .b' - <<'YAML'
a: 5
b: 5
YAML
```

```yaml
true
```

**Compare strings**
```bash
mihomo yq '.a > .b' - <<'YAML'
a: zoo
b: apple
YAML
```

```yaml
true
```

**Compare timestamps**
```bash
mihomo yq '.a > .b' - <<'YAML'
a: 2021-01-01T03:10:00Z
b: 2020-01-01T03:10:00Z
YAML
```

```yaml
true
```

**Test two nulls with `>`**
```bash
mihomo yq --null-input '.a > .b'
```

```yaml
false
```

**Test two nulls with `>=`**
```bash
mihomo yq --null-input '.a >= .b'
```

```yaml
true
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Boolean operators {: #boolean-operators }

Only false and null are falsy. Zero, the empty string and the strings `yes` and `no`
are truthy. Use `any` or `all` on an array of booleans, and `any_c(test)` or
`all_c(test)` to evaluate each element. On an empty array `any` is false and `all` is
true.

**Combine alternatives with `or`**
```bash
mihomo yq --null-input 'true or false'
```

```yaml
true
```

**Check the tags of `yes` and `no`**
```bash
mihomo yq '.[] | tag' - <<'YAML'
- yes
- no
YAML
```

```yaml
!!str
!!str
```

**Require both conditions with `and`**
```bash
mihomo yq --null-input 'true and false'
```

```yaml
false
```

**Select either match**
```bash
mihomo yq '[.[] | select(.a == "cat" or .b == "dog")]' - <<'YAML'
- a: bird
  b: dog
- a: frog
  b: bird
- a: cat
  b: fly
YAML
```

```yaml
- a: bird
  b: dog
- a: cat
  b: fly
```

**Test whether any value is true**
```bash
mihomo yq 'any' - <<'YAML'
- false
- true
YAML
```

```yaml
true
```

**Apply `any` to an empty array**
```bash
printf '%s\n' '[]' | mihomo yq 'any' -
```

```yaml
false
```

**Test each item with `any_c`**
```bash
mihomo yq '.[] |= any_c(. == "awesome")' - <<'YAML'
a:
  - rad
  - awesome
b:
  - meh
  - whatever
YAML
```

```yaml
a: true
b: false
```

**Test whether every value is true**
```bash
mihomo yq 'all' - <<'YAML'
- true
- true
YAML
```

```yaml
true
```

**Apply `all` to an empty array**
```bash
printf '%s\n' '[]' | mihomo yq 'all' -
```

```yaml
true
```

**Test each item with `all_c`**
```bash
mihomo yq '.[] |= all_c(tag == "!!str")' - <<'YAML'
a:
  - rad
  - awesome
b:
  - meh
  - 12
YAML
```

```yaml
a: true
b: false
```

**Negate true**
```bash
mihomo yq --null-input 'true | not'
```

```yaml
false
```

**Negate false**
```bash
mihomo yq --null-input 'false | not'
```

```yaml
true
```

**Negate a string**
```bash
mihomo yq --null-input '"cat" | not'
```

```yaml
false
```

**Negate an empty string**
```bash
mihomo yq --null-input '"" | not'
```

```yaml
false
```

**Negate a number**
```bash
mihomo yq --null-input '1 | not'
```

```yaml
false
```

**Negate zero**
```bash
mihomo yq --null-input '0 | not'
```

```yaml
false
```

**Negate null**
```bash
mihomo yq --null-input '~ | not'
```

```yaml
true
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Alternative {: #alternative }

Use the right side as a fallback for a missing, null or false value. It can be another
expression, including an assignment. To preserve a deliberate false, check existence
with `has` or test for null explicitly.

**Keep a defined value**
```bash
printf '%s\n' 'a: bridge' | mihomo yq '.a // "hello"' -
```

```yaml
bridge
```

**Supply a missing value**
```bash
printf '%s\n' '{}' | mihomo yq '.a // "hello"' -
```

```yaml
hello
```

**Replace null**
```bash
printf '%s\n' 'a: ~' | mihomo yq '.a // "hello"' -
```

```yaml
hello
```

**Replace false**
```bash
printf '%s\n' 'a: false' | mihomo yq '.a // "hello"' -
```

```yaml
hello
```

**Compute the fallback**
```bash
mihomo yq '.a // .b' - <<'YAML'
a: false
b: cat
YAML
```

```yaml
cat
```

**Increment an existing field**
```bash
printf '%s\n' 'a: 1' | mihomo yq '(.a // (.a = 0)) += 1' -
```

```yaml
a: 2
```

**Initialise and increment a missing field**
```bash
printf '%s\n' 'b: camel' | mihomo yq '(.a // (.a = 0)) += 1' -
```

```yaml
b: camel
a: 1
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Conditionals {: #conditionals }

Choose a branch for each result of the condition. Both `elif` and `else` are optional.
With no matching branch and no `else`, the original input passes through. A branch can
also select the target of an assignment.

**Choose between two values**
```bash
mihomo yq '.[] |= if . > 1 then "big" else "small" end' - <<'YAML'
- 1
- 2
- 3
YAML
```

```yaml
- small
- big
- big
```

**Add an `elif` branch**
```bash
mihomo yq '.[] | if . == 1 then "one" elif . == 2 then "two" else "many" end' - <<'YAML'
- 1
- 2
- 3
YAML
```

```yaml
one
two
many
```

**Omit the fallback branch**
```bash
mihomo yq '.[] |= if . == 2 then "two" end' - <<'YAML'
- 1
- 2
- 3
YAML
```

```yaml
- 1
- two
- 3
```

**Assign to a selected branch**
```bash
mihomo yq '(if .enabled then .a else .b end) = 10' - <<'YAML'
enabled: true
a: 1
b: 2
YAML
```

```yaml
enabled: true
a: 10
b: 2
```

**Evaluate a condition with multiple results**
```bash
mihomo yq --null-input 'if true, false then "yes" else "no" end'
```

```yaml
yes
no
```

**Use keywords as field names**
```bash
mihomo yq 'if .if.then.else.end == 1 then "OK" else "OOPS" end' - <<'YAML'
if:
  then:
    else:
      end: 1
YAML
```

```yaml
OK
```

**Test a missing field**
```bash
printf '%s\n' 'a: 1' | mihomo yq 'if .b then "has b" else "no b" end' -
```

```yaml
no b
```

**Test null values**
```bash
mihomo yq '.[] |= if . then "truthy" else "falsy" end' - <<'YAML'
a:
b: ~
c: null
d: Null
YAML
```

```yaml
a: falsy
b: falsy
c: falsy
d: falsy
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Error {: #error }

Stop evaluation with a message and a failing exit status. Use
`select(condition) or error("message")` to reject an unexpected value. Include the
offending path or value in the message when appropriate.

**Validate a specific value**
```bash
printf '%s\n' 'a: hello' | mihomo yq 'select(.a == "howdy") or error(".a [" + .a + "] is not howdy!")' -
```

Expected standard error (exit status 1)

```text
Error: .a [hello] is not howdy!
```

**Reject a non-numeric environment value**
```bash
numberOfCats="please" mihomo yq --null-input 'env(numberOfCats) | select(tag == "!!int") or error("numberOfCats is not a number :(")'
```

Expected standard error (exit status 1)

```text
Error: numberOfCats is not a number :(
```

**Use a validated integer**
```bash
numberOfCats="3" mihomo yq '
  with(env(numberOfCats); select(tag == "!!int") or error("numberOfCats is not a number :(")) |
  .numPets = env(numberOfCats)
' - <<'YAML'
name: Bob
favouriteAnimal: cat
YAML
```

```yaml
name: Bob
favouriteAnimal: cat
numPets: 3
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Pipe {: #pipe }

Send the results on the left to the expression on the right. A pipeline can narrow the
selection or chain changes to the same document.

**Read a value through a pipe**
```bash
mihomo yq '.a | .b' - <<'YAML'
a:
  b: cat
YAML
```

```yaml
cat
```

**Chain updates**
```bash
mihomo yq '.a = "cat" | .b = "dog"' - <<'YAML'
a: cow
b: sheep
c: same
YAML
```

```yaml
a: cat
b: dog
c: same
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Union {: #union }

Evaluate multiple expressions against the same input and return their results
together. Use `(.a, .b)` for multiple update targets or `[.a, .b]` to build one array.

**Combine scalars**
```bash
mihomo yq --null-input '1, true, "cat"'
```

```yaml
1
true
cat
```

**Combine paths**
```bash
mihomo yq '.a, .c' - <<'YAML'
a: fieldA
b: fieldB
c: fieldC
YAML
```

```yaml
fieldA
fieldC
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)
