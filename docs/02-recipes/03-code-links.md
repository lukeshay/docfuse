---
title: Code Links
section: Recipes
description: Link names inside code blocks.
---

# Code Links

You can link names in a code block, such as a type to its documentation.

Start the block with a `//$` line for each link, then put `$$` before the name wherever it should be one:

````markdown
```go
//$Reader=https://pkg.go.dev/io#Reader
//$Writer=https://pkg.go.dev/io#Writer
func Copy(dst $$Writer, src $$Reader) (int64, error)
```
````

That gives you:

```go
//$Reader=https://pkg.go.dev/io#Reader
//$Writer=https://pkg.go.dev/io#Writer
func Copy(dst $$Writer, src $$Reader) (int64, error)
```

The `//$` lines have to come first, and aren't shown. They work in any language. If you also [highlight lines](../01-basics/02-pages.md#markdown), don't count them.
