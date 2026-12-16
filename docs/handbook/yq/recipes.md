# 实用配方 {: #recipes }
- [查找匹配项](#find-matching-items) · [更新匹配项](#update-matching-items)
- [修剪树](#prune-a-tree) · [在每一项内部操作](#work-inside-each-item)
- [按字段排序](#sort-by-a-field) · [构建去重列表](#build-a-distinct-list)
- [格式化 shell 数组](#format-shell-arrays) · [格式化嵌套数据](#format-nested-data)
- [按共享键合并数组](operators-aggregate.md#merge-arrays-by-a-shared-key) · [合并每个文档](operators-update.md#merge-every-document)
### 查找匹配项 {: #find-matching-items }
用 `.[]` 迭代。`select` 内的条件一次只看到一个映射。每个匹配项连同它的所有字段一起通过。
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
### 更新匹配项 {: #update-matching-items }
括号让整个选择结果位于 `|=` 的左侧。在更新内部，`.` 是旧的桶计数。结果中仍包含未匹配的项。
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
### 修剪树 {: #prune-a-tree }
遍历树，选出含有任一所需键的父节点，然后收集非空的子节点。每个子节点保留其原始路径。从一个空映射开始，`ireduce` 和 `setpath` 只重建这些路径。针对 null 做测试可保留 false 值。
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
### 在每一项内部操作 {: #work-inside-each-item }
用 `with` 把上下文设为每个数组项。此时 `.name` 和 `.type` 都指向该项的字段。在块内用管道添加更多更新。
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
### 按字段排序 {: #sort-by-a-field }
相对数组的当前值进行排序，使外层映射得以保留。将 `sort_by(.numBuckets)` 通过管道传给 `reverse` 可得降序。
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
### 构建去重列表 {: #build-a-distinct-list }
从匹配的条目中收集名称，把列表与标量名称的混合体展平，排序，然后丢弃重复项。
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
### 格式化 shell 数组 {: #format-shell-arrays }
对于已知的 shell 标识符和非空字符串值，先对每个字符串使用 `@sh`，再用空格连接数组元素。结果展示 Bash 赋值语法。键会被逐字复制，因此在脚本中使用此输出前请先检查它们。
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
### 格式化嵌套数据 {: #format-nested-data }
用下划线连接每条路径。跳过数组的标量子节点，因为其父节点已输出完整的数组赋值。本配方假定键名对 shell 安全且数组由非空字符串组成。对于通用的扁平化表示，请使用[Shell 变量](formats.md#shell-variables)。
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