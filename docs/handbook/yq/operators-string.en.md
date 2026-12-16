# Strings and encoding

### Dates and times {: #dates-and-times }

Use `now` for the current time, `from_unix` and `to_unix` for seconds since the Unix
epoch, and `tz("UTC")` for a specific time zone. Results involving `now` depend on the
clock. Named zones need time zone data on the host.

Time layouts use Go’s [reference time](https://pkg.go.dev/time#Layout).
For example, `2006-01-02` means year, month and day. The default timestamp
layout is RFC 3339, `2006-01-02T15:04:05Z07:00`. To parse another layout, use
`with_dtf(inputLayout; expression)`. To change the displayed form, use
`format_datetime(outputLayout)`. Durations use units such as `h`, `m` and `s`.
Write `"24h"` for a duration of 24 hours.

**Reformat an RFC 3339 timestamp**
```bash
printf '%s\n' 'a: 2001-12-15T02:59:43.1Z' | mihomo yq '.a |= format_datetime("Monday, 02-Jan-06 at 3:04PM")' -
```

```yaml
a: Saturday, 15-Dec-01 at 2:59AM
```

**Parse a custom layout**
```bash
mihomo yq '.a |= with_dtf("Monday, 02-Jan-06 at 3:04PM"; format_datetime("2006-01-02"))' - <<'YAML'
a: Saturday, 15-Dec-01 at 2:59AM
YAML
```

```yaml
a: 2001-12-15
```

**Find the weekday**
```bash
printf '%s\n' 'a: 2001-12-15' | mihomo yq '.a | format_datetime("Monday")' -
```

```yaml
Saturday
```

**Record the current time**
```bash
printf '%s\n' 'a: cool' | mihomo yq '.updated = now' -
```

One possible result

```yaml
a: cool
updated: 2021-05-19T01:02:03Z
```

**Convert Unix seconds to UTC**
```bash
mihomo yq --null-input '1675301929 | from_unix | tz("UTC")'
```

```yaml
2023-02-02T01:38:49Z
```

**Convert the current time to Unix seconds**
```bash
mihomo yq --null-input 'now | to_unix'
```

One possible result

```yaml
1621386123
```

**Display the current time in another zone**
```bash
printf '%s\n' 'a: cool' | mihomo yq '.updated = (now | tz("Australia/Sydney"))' -
```

One possible result

```yaml
a: cool
updated: 2021-05-19T11:02:03+10:00
```

**Change zone with a custom layout**
```bash
mihomo yq '.a |= with_dtf("Monday, 02-Jan-06 at 3:04PM MST"; tz("Australia/Sydney"))' - <<'YAML'
a: Saturday, 15-Dec-01 at 2:59AM GMT
YAML
```

```yaml
a: Saturday, 15-Dec-01 at 1:59PM AEDT
```

**Add two hours and change zone**
```bash
mihomo yq '.a |= with_dtf("Monday, 02-Jan-06 at 3:04PM MST"; . + "2h" | tz("Australia/Sydney"))' - <<'YAML'
a: Saturday, 15-Dec-01 at 2:59AM GMT
YAML
```

```yaml
a: Saturday, 15-Dec-01 at 3:59PM AEDT
```

**Add a duration**
```bash
printf '%s\n' 'a: 2021-01-01T00:00:00Z' | mihomo yq '.a += "3h10m"' -
```

```yaml
a: 2021-01-01T03:10:00Z
```

**Subtract a duration**
```bash
printf '%s\n' 'a: 2021-01-01T03:10:00Z' | mihomo yq '.a -= "3h10m"' -
```

```yaml
a: 2021-01-01T00:00:00Z
```

**Add a duration with a custom layout**
```bash
mihomo yq 'with_dtf("Monday, 02-Jan-06 at 3:04PM MST"; .a += "3h1m")' - <<'YAML'
a: Saturday, 15-Dec-01 at 2:59AM GMT
YAML
```

```yaml
a: Saturday, 15-Dec-01 at 6:00AM GMT
```

**Combine arithmetic and a time zone conversion**
```bash
mihomo yq 'with_dtf("Monday, 02-Jan-06 at 3:04PM MST"; .a = (.a + "3h1m" | tz("Australia/Perth")))' - <<'YAML'
a: Saturday, 15-Dec-01 at 2:59AM GMT
YAML
```

```yaml
a: Saturday, 15-Dec-01 at 2:00PM AWST
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Strings {: #strings }

Inside a double-quoted expression, `\(expression)` inserts the value of an expression.
Use `--string-interpolation=false` to turn this off. `upcase` and `downcase` change
case, `trim` strips surrounding whitespace, and `startswith` and `endswith` test
literal text.

Use `split(separator)` and `join(separator)` to move between strings and arrays.
For matching and substitution, patterns use [Go regular expressions](https://pkg.go.dev/regexp/syntax).
Prefix the pattern with `(?i)` for a case-insensitive search.

| Expression | Result |
| --- | --- |
| `test("cat")` | A boolean indicating whether there is a match. |
| `match("cat")` | Details of the first match, including offsets and capture groups. |
| `match("cat"; "g")` | Details of each match. Collect with brackets if needed. |
| `capture("(?P<name>[a-z]+)")` | A map of named captures. |
| `sub("(cat)"; "${1}s")` | Text with matching substrings replaced using capture group 1. |

See [preserve quotes and trailing newlines](tips.md#preserve-quotes-and-trailing-newlines)
for multi-line shell strings.

**Interpolate values into text**
```bash
mihomo yq '.message = "I like \(.value) and \(.another)"' - <<'YAML'
value: things
another: stuff
YAML
```

```yaml
value: things
another: stuff
message: I like things and stuff
```

**Interpolate a map**
```bash
mihomo yq '.message = "I like \(.value)"' - <<'YAML'
value:
  an: apple
YAML
```

```yaml
value:
  an: apple
message: 'I like an: apple'
```

**Convert to upper case**
```bash
printf '%s\n' 'água' | mihomo yq 'upcase' -
```

```yaml
ÁGUA
```

**Convert to lower case**
```bash
printf '%s\n' 'ÁgUA' | mihomo yq 'downcase' -
```

```yaml
água
```

**Join strings**
```bash
mihomo yq 'join("; ")' - <<'YAML'
- cat
- meow
- 1
- null
- true
YAML
```

```yaml
cat; meow; 1; ; true
```

**Trim whitespace**
```bash
mihomo yq '.[] | trim' - <<'YAML'
- ' cat'
- 'dog '
- ' cow cow '
- horse
YAML
```

```yaml
cat
dog
cow cow
horse
```

**Inspect the first match**
```bash
printf '%s\n' 'foo bar foo' | mihomo yq 'match("foo")' -
```

```yaml
string: foo
offset: 0
length: 3
captures: []
```

**Ignore case**
```bash
printf '%s\n' 'foo bar FOO' | mihomo yq '[match("(?i)foo"; "g")]' -
```

```yaml
- string: foo
  offset: 0
  length: 3
  captures: []
- string: FOO
  offset: 8
  length: 3
  captures: []
```

**Collect capture groups**
```bash
printf '%s\n' 'abc abc' | mihomo yq '[match("(ab)(c)"; "g")]' -
```

```yaml
- string: abc
  offset: 0
  length: 3
  captures:
    - string: ab
      offset: 0
      length: 2
    - string: c
      offset: 2
      length: 1
- string: abc
  offset: 4
  length: 3
  captures:
    - string: ab
      offset: 4
      length: 2
    - string: c
      offset: 6
      length: 1
```

**Match named groups**
```bash
printf '%s\n' 'foo bar foo foo  foo' | mihomo yq '[match("foo (?P<bar123>bar)? foo"; "g")]' -
```

```yaml
- string: foo bar foo
  offset: 0
  length: 11
  captures:
    - string: bar
      offset: 4
      length: 3
      name: bar123
- string: foo  foo
  offset: 12
  length: 8
  captures:
    - string: null
      offset: -1
      length: 0
      name: bar123
```

**Collect named captures in a map**
```bash
printf '%s\n' 'xyzzy-14' | mihomo yq 'capture("(?P<a>[a-z]+)-(?P<n>[0-9]+)")' -
```

```yaml
a: xyzzy
n: "14"
```

**Match once**
```bash
printf '%s\n' 'cat cat' | mihomo yq 'match("cat")' -
```

```yaml
string: cat
offset: 0
length: 3
captures: []
```

**Match all occurrences**
```bash
printf '%s\n' 'cat cat' | mihomo yq '[match("cat"; "g")]' -
```

```yaml
- string: cat
  offset: 0
  length: 3
  captures: []
- string: cat
  offset: 4
  length: 3
  captures: []
```

**Check a prefix**
```bash
mihomo yq '.[] | startswith("cat")' - <<'YAML'
- cat
- dog
- caterpillar
YAML
```

```yaml
true
false
true
```

**Check a suffix**
```bash
mihomo yq '.[] | select(.name | endswith("b"))' - <<'YAML'
- name: bob
- name: deb
- name: alice
YAML
```

```yaml
name: bob
name: deb
```

**Test a regular expression**
```bash
mihomo yq '.[] | test("at")' - <<'YAML'
- cat
- dog
YAML
```

```yaml
true
false
```

**Replace text**
```bash
printf '%s\n' 'a: dogs are great' | mihomo yq '.a |= sub("dogs", "cats")' -
```

```yaml
a: cats are great
```

**Replace with a capture group**
```bash
mihomo yq '.[] |= sub("(a)", "${1}r")' - <<'YAML'
a: cat
b: heat
YAML
```

```yaml
a: cart
b: heart
```

**Transform tagged strings**
```bash
mihomo yq '.[] |= sub("(a)", "${1}r")' - <<'YAML'
a: !horse cat
b: !goat heat
YAML
```

```yaml
a: !horse cart
b: !goat heart
```

**Split a string**
```bash
printf '%s\n' 'cat; meow; 1; ; true' | mihomo yq 'split("; ")' -
```

```yaml
- cat
- meow
- "1"
- ""
- "true"
```

**Split without a matching separator**
```bash
printf '%s\n' 'word' | mihomo yq 'split("; ")' -
```

```yaml
- word
```

**Convert values to strings**
```bash
mihomo yq '.[] |= to_string' - <<'YAML'
- 1
- true
- null
- ~
- cat
- an: object
- - array
  - 2
YAML
```

```yaml
- "1"
- "true"
- "null"
- "~"
- cat
- "an: object"
- "- array\n- 2"
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Encode and decode {: #encode-and-decode }

Convert a node to a string or parse a string into a node within an expression. This
lets you edit a document embedded in a scalar. For whole files use the
[format flags](formats.md#formats).

| Format | Decode a string | Encode a value |
| --- | --- | --- |
| YAML | `from_yaml`, `@yamld` | `to_yaml`, `to_yaml(4)`, `@yaml` |
| JSON | `from_json`, `@jsond` | `to_json`, `to_json(0)`, `@json` |
| Base64 | `@base64d` | `@base64` |
| Base64url | `@base64urld` | `@base64url` |
| URI query component | `@urid` | `@uri` |
| Shell string | — | `@sh` |

`to_yaml` and `to_json` default to an indentation of 2. `@json` uses 0.
The in-expression decoders `from_json` and `from_yaml` share the YAML parser.
Use `-p=json` to parse a JSON input stream with the JSON decoder. Treat the
Base64 operators as conversions of UTF-8 text. The shell string operator
escapes text for a shell word. See [shell variables](formats.md#shell-variables) for
a complete document of assignments.

**Encode a value as a JSON string**
```bash
mihomo yq '.b = (.a | to_json)' - <<'YAML'
a:
  cool: thing
YAML
```

```yaml
a:
  cool: thing
b: |
  {
    "cool": "thing"
  }
```

**Encode compact JSON**
```bash
mihomo yq '.b = (.a | to_json(0))' - <<'YAML'
a:
  cool: thing
YAML
```

```yaml
a:
  cool: thing
b: '{"cool":"thing"}'
```

**Use the compact JSON shorthand**
```bash
mihomo yq '.b = (.a | @json)' - <<'YAML'
a:
  cool: thing
YAML
```

```yaml
a:
  cool: thing
b: '{"cool":"thing"}'
```

**Decode a JSON string**
```bash
mihomo yq '.a | from_json | ... style=""' - <<'YAML'
a: '{"cool":"thing"}'
YAML
```

```yaml
cool: thing
```

**Encode a value as a YAML string**
```bash
mihomo yq '.b = (.a | to_yaml)' - <<'YAML'
a:
  cool:
    bob: dylan
YAML
```

```yaml
a:
  cool:
    bob: dylan
b: |
  cool:
    bob: dylan
```

**Choose the YAML indentation**
```bash
mihomo yq '.b = (.a | to_yaml(8))' - <<'YAML'
a:
  cool:
    bob: dylan
YAML
```

```yaml
a:
  cool:
    bob: dylan
b: |
  cool:
          bob: dylan
```

**Decode a YAML string**
```bash
mihomo yq '.b = (.a | from_yaml)' - <<'YAML'
a: 'foo: bar'
YAML
```

```yaml
a: 'foo: bar'
b:
  foo: bar
```

**Edit a multi-line YAML string**
```bash
mihomo yq '.a |= (from_yaml | .foo = "cat" | to_yaml)' - <<'YAML'
a: |
  foo: bar
  baz: dog

YAML
```

```yaml
a: |
  foo: cat
  baz: dog
```

**Edit a single-line YAML string**
```bash
mihomo yq '.a |= (from_yaml | .foo = "cat" | to_yaml)' - <<'YAML'
a: 'foo: bar'
YAML
```

```yaml
a: 'foo: cat'
```

**Encode text as Base64**
```bash
printf '%s\n' 'coolData: a special string' | mihomo yq '.coolData | @base64' -
```

```yaml
YSBzcGVjaWFsIHN0cmluZw==
```

**Encode a document as Base64**
```bash
printf '%s\n' 'a: apple' | mihomo yq '@yaml | @base64' -
```

```yaml
YTogYXBwbGUK
```

**Escape a URI component**
```bash
printf '%s\n' 'coolData: this has & special () characters *' | mihomo yq '.coolData | @uri' -
```

```yaml
this+has+%26+special+%28%29+characters+%2A
```

**Decode a URI component**
```bash
printf '%s\n' 'this+has+%26+special+%28%29+characters+%2A' | mihomo yq '@urid' -
```

```yaml
this has & special () characters *
```

**Escape a shell string**
```bash
mihomo yq '.coolData | @sh' - <<'YAML'
coolData: strings with spaces and a 'quote'
YAML
```

```yaml
strings' with spaces and a '\'quote\'
```

**Decode Base64 text**
```bash
printf '%s\n' 'coolData: V29ya3Mgd2l0aCBVVEYtMTYg8J+Yig==' | mihomo yq '.coolData | @base64d' -
```

```yaml
Works with UTF-16 😊
```

**Decode a Base64-encoded YAML document**
```bash
printf '%s\n' 'coolData: YTogYXBwbGUK' | mihomo yq '.coolData |= (@base64d | from_yaml)' -
```

```yaml
coolData:
  a: apple
```

**Encode a string as Base64url**
```bash
printf '%s\n' 'coolData: "Works with UTF-16 \U0001F60A"' | mihomo yq '.coolData | @base64url' -
```

```yaml
V29ya3Mgd2l0aCBVVEYtMTYg8J-Yig==
```

**Decode a Base64url string**
```bash
printf '%s\n' 'coolData: V29ya3Mgd2l0aCBVVEYtMTYg8J-Yig==' | mihomo yq '.coolData | @base64urld' -
```

```yaml
Works with UTF-16 😊
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)
