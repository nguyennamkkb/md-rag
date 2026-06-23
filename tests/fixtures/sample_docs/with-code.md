# Code Blocks Test

This file has code blocks for testing our parser and chunker with various programming language syntax highlighting. Each code block contains enough content to be meaningfully tested.

## Python Example

```python
def hello():
    print("Hello, World!")
    return "greeting"

def calculate_sum(a, b):
    result = a + b
    return result
```

## JavaScript Example

```javascript
function greet(name) {
    return `Hello, ${name}!`;
}

const data = {
    name: "test",
    value: 42
};
```

## Mixed Content

This section contains inline code like the `hello()` function and also includes task lists for testing.

- [x] Completed task - parser should detect this as done
- [ ] Incomplete task - parser should detect this as pending
- [ ] Another pending task for further testing

The chunker should preserve code blocks intact without splitting them across chunk boundaries.
