# yq for MetaCubeX
## 操作符索引 {: #operator-index }
从下面选择一个主题。每个条目都会链接到说明和带示例的用法。
### 浏览文档 {: #navigate-a-document }

| 主题 | 语法 |
| --- | --- |
| [Traverse and read](operators-traverse.md#traverse-and-read) | `.key`, `.[]`, `.[index]`, `?` |
| [Recursive descent](operators-traverse.md#recursive-descent) | `..`, `...` |
| [Keys](operators-traverse.md#keys) | `keys`, `key`, `is_key` |
| [Path](operators-traverse.md#path) | `path`, `setpath`, `delpaths` |
| [Parent and root](operators-traverse.md#parent-and-root) | `parent`, `parents`, `root` |
| [Slice arrays and strings](operators-traverse.md#slice-arrays-and-strings) | `.[start:end]` |
| [Length](operators-traverse.md#length) | `length` |
| [Kind](operators-traverse.md#kind) | `kind` |
| [Line](operators-traverse.md#line) | `line` |
| [Column](operators-traverse.md#column) | `column` |

### 选择与测试值 {: #select-and-test-values }

| 主题 | 语法 |
| --- | --- |
| [Select](operators-select.md#select) | `select(test)` |
| [Filter](operators-select.md#filter) | `filter(test)` |
| [First](operators-select.md#first) | `first`, `first(test)` |
| [Has](operators-select.md#has) | `has(key)` |
| [Contains](operators-select.md#contains) | `contains(value)` |
| [Equals](operators-select.md#equals) | `==`, `!=` |
| [Compare](operators-select.md#compare) | `<`, `<=`, `>`, `>=` |
| [Boolean operators](operators-select.md#boolean-operators) | `and`, `or`, `not`, `any`, `all` |
| [Alternative](operators-select.md#alternative) | `//` |
| [Conditionals](operators-select.md#conditionals) | `if … then … elif … else … end` |
| [Error](operators-select.md#error) | `error(message)` |

### 构造与更新数据 {: #construct-and-update-data }

| 主题 | 语法 |
| --- | --- |
| [Pipe](operators-select.md#pipe) | `\|` |
| [Union](operators-select.md#union) | `,` |
| [Collect into an array](operators-update.md#collect-into-an-array) | `[expression]` |
| [Create a map](operators-update.md#create-a-map) | `{"key": expression}` |
| [Assign and update](operators-update.md#assign-and-update) | `=`, `\|=`, `=c` |
| [With](operators-update.md#with) | `with(path; expression)` |
| [Delete](operators-update.md#delete) | `del(path)` |
| [Pick](operators-update.md#pick) | `pick(keys)` |
| [Omit](operators-update.md#omit) | `omit(keys)` |
| [Entries](operators-update.md#entries) | `to_entries`, `from_entries`, `with_entries` |
| [Array to map](operators-update.md#array-to-map) | `array_to_map` |

### 转换集合 {: #transform-collections }

| 主题 | 语法 |
| --- | --- |
| [Map](operators-update.md#map) | `map`, `map_values` |
| [Reduce](operators-update.md#reduce) | `as $item ireduce (initial; update)` |
| [Flatten](operators-update.md#flatten) | `flatten`, `flatten(depth)` |
| [Group by](operators-update.md#group-by) | `group_by(expression)` |
| [Pivot](operators-update.md#pivot) | `pivot` |
| [Sort](operators-update.md#sort) | `sort`, `sort_by(expression)` |
| [Sort keys](operators-update.md#sort-keys) | `sort_keys(path)` |
| [Reverse](operators-update.md#reverse) | `reverse` |
| [Shuffle](operators-aggregate.md#shuffle) | `shuffle` |
| [Unique](operators-aggregate.md#unique) | `unique`, `unique_by(expression)` |
| [Minimum](operators-aggregate.md#minimum) | `min` |
| [Maximum](operators-aggregate.md#maximum) | `max` |

### 计算与合并 {: #calculate-and-merge }

| 主题 | 语法 |
| --- | --- |
| [Add](operators-aggregate.md#add) | `+`, `+=` |
| [Subtract](operators-aggregate.md#subtract) | `-`, `-=` |
| [Multiply and merge](operators-aggregate.md#multiply-and-merge) | `*`, `*=`, `*+`, `*d`, `*?`, `*n`, `*c` |
| [Divide](operators-aggregate.md#divide) | `/` |
| [Modulo](operators-aggregate.md#modulo) | `%` |
| [To number](operators-aggregate.md#to-number) | `to_number` |
| [Dates and times](operators-string.md#dates-and-times) | `now`, `tz`, `with_dtf`, `format_datetime`, `from_unix`, `to_unix` |

### 处理字符串与外部数据 {: #work-with-strings-and-external-data }

| 主题 | 语法 |
| --- | --- |
| [Strings](operators-string.md#strings) | `split`, `join`, `match`, `capture`, `test`, `sub`, `to_string` |
| [Encode and decode](operators-string.md#encode-and-decode) | `to_yaml`, `from_yaml`, `to_json`, `from_json`, `@…` |
| [Environment variables](operators-system.md#environment-variables) | `env`, `strenv`, `envsubst` |
| [Variables](operators-system.md#variables) | `as $name`, `ref $name` |
| [Evaluate an expression](operators-system.md#evaluate-an-expression) | `eval(string)` |
| [Load](operators-system.md#load) | `load`, `load_str`, `load_base64` |
| [System](operators-system.md#system) | `system(command; args)` |

### 处理文档与 YAML 元数据 {: #handle-documents-and-yaml-metadata }

| 主题 | 语法 |
| --- | --- |
| [Document index](operators-system.md#document-index) | `document_index`, `di` |
| [File operators](operators-system.md#file-operators) | `filename`, `file_index`, `fi` |
| [Split into documents](operators-advanced.md#split-into-documents) | `split_doc` |
| [Anchors and aliases](operators-advanced.md#anchors-and-aliases) | `anchor`, `alias`, `explode` |
| [Comments](operators-advanced.md#comments) | `head_comment`, `line_comment`, `foot_comment`, `comments` |
| [Style](operators-advanced.md#style) | `style` |
| [Tag](operators-advanced.md#tag) | `tag`, `type` |