# System and variables

### Environment variables {: #environment-variables }

`env(NAME)` parses the environment value as YAML. `strenv(NAME)` keeps it as a string,
including leading zeroes and boolean-looking text. `envsubst` expands shell-style
references inside a string. Quote the expression to keep the shell from expanding the
references first.

The optional `envsubst` settings can be combined.

| Setting | Behaviour |
| --- | --- |
| `nu` | Report unset variables unless a default is supplied. |
| `ne` | Report variables that are set to the empty string. |
| `ff` | Stop at the first error. By default, collect all errors. |

Use `${NAME-default}` to supply a value when `NAME` is unset. The examples
assume `myenvnonexisting`, `notThere` and `alsoNotThere` are unset.
To substitute variables in all string values of a document, apply a relative
update to the matching nodes.

```bash
mihomo yq '(.. | select(tag == "!!str")) |= envsubst(nu,ne)' config.yml
```

**Read a string**
```bash
myenv="cat meow" mihomo yq --null-input '.a = env(myenv)'
```

```yaml
a: cat meow
```

**Read a boolean**
```bash
myenv="true" mihomo yq --null-input '.a = env(myenv)'
```

```yaml
a: true
```

**Read a number**
```bash
myenv="12" mihomo yq --null-input '.a = env(myenv)'
```

```yaml
a: 12
```

**Read a YAML map**
```bash
myenv="{b: fish}" mihomo yq --null-input '.a = env(myenv)'
```

```yaml
a: {b: fish}
```

**Keep boolean text as a string**
```bash
myenv="true" mihomo yq --null-input '.a = strenv(myenv)'
```

```yaml
a: "true"
```

**Keep numeric text as a string**
```bash
myenv="12" mihomo yq --null-input '.a = strenv(myenv)'
```

```yaml
a: "12"
```

**Update a trusted path from the environment**
```bash
pathEnv=".a.b[0].name" valueEnv="moo" mihomo yq 'eval(strenv(pathEnv)) = strenv(valueEnv)' - <<'YAML'
a:
  b:
    - name: dog
    - name: cat
YAML
```

```yaml
a:
  b:
    - name: moo
    - name: cat
```

**Read a field by name**
```bash
myenv="cat" mihomo yq '.[env(myenv)]' - <<'YAML'
cat: meow
dog: woof
YAML
```

```yaml
meow
```

**Expand a variable in text**
```bash
myenv="cat" mihomo yq --null-input '"the ${myenv} meows" | envsubst'
```

```yaml
the cat meows
```

**Expand an unset variable**
```bash
mihomo yq --null-input '"the ${myenvnonexisting} meows" | envsubst'
```

```yaml
the  meows
```

**Reject an unset variable with `nu`**
```bash
mihomo yq --null-input '"the ${myenvnonexisting} meows" | envsubst(nu)'
```

Expected standard error (exit status 1)

```text
Error: variable ${myenvnonexisting} not set
```

**Allow an unset variable with `ne`**
```bash
mihomo yq --null-input '"the ${myenvnonexisting} meows" | envsubst(ne)'
```

```yaml
the  meows
```

**Reject an empty string with `ne`**
```bash
myenv="" mihomo yq --null-input '"the ${myenv} meows" | envsubst(ne)'
```

Expected standard error (exit status 1)

```text
Error: variable ${myenv} set but empty
```

**Supply a default for an unset variable**
```bash
mihomo yq --null-input '"the ${myenvnonexisting-dog} meows" | envsubst'
```

```yaml
the dog meows
```

**Use a default with `nu`**
```bash
mihomo yq --null-input '"the ${myenvnonexisting-dog} meows" | envsubst(nu)'
```

```yaml
the dog meows
```

**Apply `ne` to a set but empty variable**
```bash
myEmptyEnv="" mihomo yq --null-input '"the ${myEmptyEnv-dog} meows" | envsubst(ne)'
```

Expected standard error (exit status 1)

```text
Error: variable ${myEmptyEnv} set but empty
```

**Substitute inside a document**
```bash
printf '%s\n' 'v: ${myenv}' | myenv="cat meow" mihomo yq '.v |= envsubst' -
```

```yaml
v: cat meow
```

**Collect all substitution errors**
```bash
mihomo yq --null-input '"the ${notThere} ${alsoNotThere}" | envsubst(nu)'
```

Expected standard error (exit status 1)

```text
Error: variable ${notThere} not set
variable ${alsoNotThere} not set
```

**Stop at the first substitution error**
```bash
mihomo yq --null-input '"the ${notThere} ${alsoNotThere}" | envsubst(nu,ff)'
```

Expected standard error (exit status 1)

```text
Error: variable ${notThere} not set
```

**Disable `env`**
```bash
mihomo yq --security-disable-env-ops --null-input 'env(MYENV)'
```

Expected standard error (exit status 1)

```text
Error: env operations have been disabled
```

**Disable `strenv`**
```bash
mihomo yq --security-disable-env-ops --null-input 'strenv(MYENV)'
```

Expected standard error (exit status 1)

```text
Error: env operations have been disabled
```

**Disable `envsubst`**
```bash
mihomo yq --security-disable-env-ops --null-input '"value: ${MYENV}" | envsubst'
```

Expected standard error (exit status 1)

```text
Error: env operations have been disabled
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Variables {: #variables }

Bind a value with `as` while leaving the input available to the next expression. Use
`ref` for a reference to a node that you want to update several times. Shell single
quotes keep `$name` intact.

**Bind one value**
```bash
printf '%s\n' 'a: cat' | mihomo yq '.a as $foo | $foo' -
```

```yaml
cat
```

**Bind multiple values**
```bash
mihomo yq '.[] as $foo | $foo' - <<'YAML'
- cat
- dog
YAML
```

```yaml
cat
dog
```

**Use a variable for lookups**
```bash
mihomo yq '.realnames as $names | .posts[] | {"title":.title, "author": $names[.author]}' - <<'YAML'
"posts":
  - "title": First post
    "author": anon
  - "title": A well-written article
    "author": person1
"realnames":
  "anon": Anonymous Coward
  "person1": Person McPherson
YAML
```

```yaml
title: First post
author: Anonymous Coward
title: A well-written article
author: Person McPherson
```

**Swap two values**
```bash
mihomo yq '.a as $x  | .b as $y | .b = $x | .a = $y' - <<'YAML'
a: a_value
b: b_value
YAML
```

```yaml
a: b_value
b: a_value
```

**Refer to the same path several times**
```bash
mihomo yq '.a.b ref $x | $x = "new" | $x style="double"' - <<'YAML'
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

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Evaluate an expression {: #evaluate-an-expression }

Parse a string as a mihomo yq expression and evaluate it in the current context. This
operator is distinct from the [eval command](commands.md#evaluate). Only evaluate trusted
expressions. For a dynamic field name use `.[strenv(KEY)]`.

**Evaluate a path stored in a field**
```bash
mihomo yq 'eval(.pathExp)' - <<'YAML'
pathExp: .a.b[] | select(.name == "cat")
a:
  b:
    - name: dog
    - name: cat
YAML
```

```yaml
name: cat
```

**Update a path from the environment**
```bash
pathEnv=".a.b[0].name" valueEnv="moo" mihomo yq 'eval(strenv(pathEnv)) = strenv(valueEnv)' - <<'YAML'
a:
  b:
    - name: dog
    - name: cat
YAML
```

```yaml
a:
  b:
    - name: moo
    - name: cat
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Load {: #load }

`load(path)` reads YAML. It returns a sequence for multiple documents. `load_str`
(also `strload`) reads the file as text, including trailing newlines. `load_base64`
decodes Base64 text. Relative paths start in the working directory. Check paths from
input data before allowing file access.

Prepare the two input files in an empty working directory. The first file
has no final newline, which affects the block style in the `load_str` example.

```bash
printf '%s' 'a: apple is included
b: cool.' > thing.yml
printf '%s' 'bXkgc2VjcmV0IGNoaWxsaSByZWNpcGUgaXMuLi4u' > base64.txt
```

**Load a document from a field naming a file**
```bash
printf '%s\n' 'myFile: thing.yml' | mihomo yq 'load(.myFile)' -
```

```yaml
a: apple is included
b: cool.
```

**Replace one reference**
```bash
mihomo yq '.something |= load("./" + .file)' - <<'YAML'
something:
  file: thing.yml
YAML
```

```yaml
something:
  a: apple is included
  b: cool.
```

**Replace references recursively**
```bash
mihomo yq '(.. | select(has("file"))) |= load("./" + .file)' - <<'YAML'
something:
  file: thing.yml
over:
  here:
    - file: thing.yml
YAML
```

```yaml
something:
  a: apple is included
  b: cool.
over:
  here:
    - a: apple is included
      b: cool.
```

**Load the contents as a string**
```bash
mihomo yq '.something |= load_str("./" + .file)' - <<'YAML'
something:
  file: thing.yml
YAML
```

```yaml
something: |-
  a: apple is included
  b: cool.
```

**Decode a Base64 file**
```bash
printf '%s\n' 'cool: things' | mihomo yq '.more_stuff = load_base64("base64.txt")' -
```

```yaml
cool: things
more_stuff: my secret chilli recipe is....
```

**Disable `load`**
```bash
mihomo yq --security-disable-file-ops --null-input 'load("thing.yml")'
```

Expected standard error (exit status 1)

```text
Error: file operations have been disabled
```

**Disable `load_str`**
```bash
mihomo yq --security-disable-file-ops --null-input 'load_str("thing.yml")'
```

Expected standard error (exit status 1)

```text
Error: file operations have been disabled
```

**Disable `load_base64`**
```bash
mihomo yq --security-disable-file-ops --null-input 'load_base64("base64.txt")'
```

Expected standard error (exit status 1)

```text
Error: file operations have been disabled
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### System {: #system }

External commands are disabled by default. With `--security-enable-system-operator`
the executable runs directly, once per node. The node is serialised as YAML on
standard input. Standard output becomes a string with one final newline removed. A
failed command raises an error.

The second argument is optional. Pass a scalar for one argument or an array
of non-null scalars for several arguments. No shell is started automatically.
An enabled program can access files and environment variables independently
of the restrictions on mihomo yq operators.

**Run a trusted executable on a Unix host**

These examples require the named executables on the host’s `PATH`. They print
`hello` and `hello world` respectively.

```bash
mihomo yq -n --security-enable-system-operator 'system("echo"; "hello")'
mihomo yq -n --security-enable-system-operator 'system("echo"; ["hello", "world"])'
```

**Try running a command with the default permissions**
```bash
printf '%s\n' 'country: Australia' | mihomo yq '.country = system("echo"; "test")' -
```

Expected standard error (exit status 1)

```text
Error: system operations are disabled, use --security-enable-system-operator to enable
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### Document index {: #document-index }

Select a zero-based document number within a file. A new file starts at zero. To
update a single document while keeping the others, use
`(select(di == 1) | .field) = "new"`.

**Read the document index**
```bash
mihomo yq '.a | document_index' - <<'YAML'
a: cat
---
a: frog
YAML
```

```yaml
0
---
1
```

**Read the index with `di`**
```bash
mihomo yq '.a | di' - <<'YAML'
a: cat
---
a: frog
YAML
```

```yaml
0
---
1
```

**Filter by document index**
```bash
mihomo yq 'select(document_index == 1)' - <<'YAML'
a: cat
---
a: frog
YAML
```

```yaml
a: frog
```

**Filter with `di`**
```bash
mihomo yq 'select(di == 1)' - <<'YAML'
a: cat
---
a: frog
YAML
```

```yaml
a: frog
```

**Include the document index with each match**
```bash
mihomo yq '.a | ({"match": ., "doc": document_index})' - <<'YAML'
a: cat
---
a: frog
YAML
```

```yaml
match: cat
doc: 0
---
match: frog
doc: 1
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)

### File operators {: #file-operators }

Read the source filename or its zero-based index in the argument list. `fileIndex` and
`fi` are aliases for `file_index`. Use [evaluate all](commands.md#evaluate-all) for operations
spanning multiple files.

**Read the filename**

Save as `sample.yml`.

```yaml
a: cat
```

```bash
mihomo yq 'filename' sample.yml
```

```yaml
sample.yml
```

**Read the file index**

Save as `sample.yml`.

```yaml
a: cat
```

```bash
mihomo yq 'file_index' sample.yml
```

```yaml
0
```

**Distinguish two files**

Save as `sample.yml`.

```yaml
a: cat
```

Save as `another.yml`.

```yaml
a: cat
```

```bash
mihomo yq eval-all 'file_index' sample.yml another.yml
```

```yaml
0
1
```

**Use the short form `fi`**

Save as `sample.yml`.

```yaml
a: cat
```

```bash
mihomo yq 'fi' sample.yml
```

```yaml
0
```

[Operator index](operator-index.md#operator-index) · [Contents](index.md#contents)
