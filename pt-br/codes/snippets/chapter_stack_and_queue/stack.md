<!-- [snippet]{stack_operations} -->
```python title="stack.py"
# Inicializar a pilha
# Python não tem classe de pilha nativa; usar list como pilha
stack: list[int] = []

# Empilhar elementos
stack.append(1)
stack.append(3)
stack.append(2)
stack.append(5)
stack.append(4)

# Consultar o elemento do topo
peek: int = stack[-1]

# Desempilhar um elemento
pop: int = stack.pop()

# Obter o tamanho da pilha
size: int = len(stack)

# Verificar se a pilha está vazia
is_empty: bool = len(stack) == 0
```

```cpp title="stack.cpp"
/* Inicializar a pilha */
stack<int> stack;

/* Empilhar elementos */
stack.push(1);
stack.push(3);
stack.push(2);
stack.push(5);
stack.push(4);

/* Consultar o elemento do topo */
int top = stack.top();

/* Desempilhar um elemento */
stack.pop(); // Não retorna valor

/* Obter o tamanho da pilha */
int size = stack.size();

/* Verificar se a pilha está vazia */
bool empty = stack.empty();
```

```java title="stack.java"
/* Inicializar a pilha */
Stack<Integer> stack = new Stack<>();

/* Empilhar elementos */
stack.push(1);
stack.push(3);
stack.push(2);
stack.push(5);
stack.push(4);

/* Consultar o elemento do topo */
int peek = stack.peek();

/* Desempilhar um elemento */
int pop = stack.pop();

/* Obter o tamanho da pilha */
int size = stack.size();

/* Verificar se a pilha está vazia */
boolean isEmpty = stack.isEmpty();
```

```csharp title="stack.cs"
/* Inicializar a pilha */
Stack<int> stack = new();

/* Empilhar elementos */
stack.Push(1);
stack.Push(3);
stack.Push(2);
stack.Push(5);
stack.Push(4);

/* Consultar o elemento do topo */
int peek = stack.Peek();

/* Desempilhar um elemento */
int pop = stack.Pop();

/* Obter o tamanho da pilha */
int size = stack.Count;

/* Verificar se a pilha está vazia */
bool isEmpty = stack.Count == 0;
```

```go title="stack_test.go"
/* Inicializar a pilha */
// Em Go, recomenda-se usar um slice como pilha
var stack []int

/* Empilhar elementos */
stack = append(stack, 1)
stack = append(stack, 3)
stack = append(stack, 2)
stack = append(stack, 5)
stack = append(stack, 4)

/* Consultar o elemento do topo */
peek := stack[len(stack)-1]

/* Desempilhar um elemento */
pop := stack[len(stack)-1]
stack = stack[:len(stack)-1]

/* Obter o tamanho da pilha */
size := len(stack)

/* Verificar se a pilha está vazia */
isEmpty := len(stack) == 0
```

```swift title="stack.swift"
/* Inicializar a pilha */
// Swift não tem classe de pilha nativa; usar Array como pilha
var stack: [Int] = []

/* Empilhar elementos */
stack.append(1)
stack.append(3)
stack.append(2)
stack.append(5)
stack.append(4)

/* Consultar o elemento do topo */
let peek = stack.last!

/* Desempilhar um elemento */
let pop = stack.removeLast()

/* Obter o tamanho da pilha */
let size = stack.count

/* Verificar se a pilha está vazia */
let isEmpty = stack.isEmpty
```

```javascript title="stack.js"
/* Inicializar a pilha */
// JavaScript não tem classe de pilha nativa; usar Array como pilha
const stack = [];

/* Empilhar elementos */
stack.push(1);
stack.push(3);
stack.push(2);
stack.push(5);
stack.push(4);

/* Consultar o elemento do topo */
const peek = stack[stack.length - 1];

/* Desempilhar um elemento */
const pop = stack.pop();

/* Obter o tamanho da pilha */
const size = stack.length;

/* Verificar se a pilha está vazia */
const isEmpty = stack.length === 0;
```

```typescript title="stack.ts"
/* Inicializar a pilha */
// TypeScript não tem classe de pilha nativa; usar Array como pilha
const stack: number[] = [];

/* Empilhar elementos */
stack.push(1);
stack.push(3);
stack.push(2);
stack.push(5);
stack.push(4);

/* Consultar o elemento do topo */
const peek = stack[stack.length - 1];

/* Desempilhar um elemento */
const pop = stack.pop();

/* Obter o tamanho da pilha */
const size = stack.length;

/* Verificar se a pilha está vazia */
const isEmpty = stack.length === 0;
```

```dart title="stack.dart"
/* Inicializar a pilha */
// Dart não tem classe de pilha nativa; usar List como pilha
final List<int> stack = [];

/* Empilhar elementos */
stack.add(1);
stack.add(3);
stack.add(2);
stack.add(5);
stack.add(4);

/* Consultar o elemento do topo */
final int peek = stack.last;

/* Desempilhar um elemento */
final int pop = stack.removeLast();

/* Obter o tamanho da pilha */
final int size = stack.length;

/* Verificar se a pilha está vazia */
final bool isEmpty = stack.isEmpty;
```

```rust title="stack.rs"
// Inicializar a pilha
// Em Rust, recomenda-se usar Vec como pilha
let mut stack: Vec<i32> = Vec::new();

// Empilhar elementos
stack.push(1);
stack.push(3);
stack.push(2);
stack.push(5);
stack.push(4);

// Consultar o elemento do topo
let peek = stack.last().unwrap();

// Desempilhar um elemento
let pop = stack.pop().unwrap();

// Obter o tamanho da pilha
let size = stack.len();

// Verificar se a pilha está vazia
let is_empty = stack.is_empty();
```

```c title="stack.c"
// C não tem pilha nativa
```

```kotlin title="stack.kt"
/* Inicializar a pilha */
val stack = Stack<Int>()

/* Empilhar elementos */
stack.push(1)
stack.push(3)
stack.push(2)
stack.push(5)
stack.push(4)

/* Consultar o elemento do topo */
val peek = stack.peek()

/* Desempilhar um elemento */
val pop = stack.pop()

/* Obter o tamanho da pilha */
val size = stack.size

/* Verificar se a pilha está vazia */
val isEmpty = stack.isEmpty()
```

```ruby title="stack.rb"
# Inicializar a pilha
# Ruby não tem classe de pilha nativa; usar Array como pilha
stack = []

# Empilhar elementos
stack << 1
stack << 3
stack << 2
stack << 5
stack << 4

# Consultar o elemento do topo
peek = stack.last

# Desempilhar um elemento
pop = stack.pop

# Obter o tamanho da pilha
size = stack.length

# Verificar se a pilha está vazia
is_empty = stack.empty?
```

<!-- [tutor]{stack_operations_tutor} -->
https://pythontutor.com/render.html#code=%22%22%22C%C3%B3digo%20de%20teste%22%22%22%0Aif%20__name__%20%3D%3D%20%22__main__%22%3A%0A%20%20%20%20%23%20Inicializar%20a%20pilha%0A%20%20%20%20%23%20Python%20n%C3%A3o%20tem%20classe%20de%20pilha%20nativa%3B%20usar%20list%20como%20pilha%0A%20%20%20%20stack%20%3D%20%5B%5D%0A%0A%20%20%20%20%23%20Empilhar%20elementos%0A%20%20%20%20stack.append%281%29%0A%20%20%20%20stack.append%283%29%0A%20%20%20%20stack.append%282%29%0A%20%20%20%20stack.append%285%29%0A%20%20%20%20stack.append%284%29%0A%20%20%20%20print%28%22stack%20%3D%22,%20stack%29%0A%0A%20%20%20%20%23%20Consultar%20o%20elemento%20do%20topo%0A%20%20%20%20peek%20%3D%20stack%5B-1%5D%0A%20%20%20%20print%28%22Elemento%20do%20topo%20%28peek%29%20%3D%22,%20peek%29%0A%0A%20%20%20%20%23%20Desempilhar%20um%20elemento%0A%20%20%20%20pop%20%3D%20stack.pop%28%29%0A%20%20%20%20print%28%22Elemento%20desempilhado%20%28pop%29%20%3D%22,%20pop%29%0A%20%20%20%20print%28%22stack%20ap%C3%B3s%20desempilhar%20%3D%22,%20stack%29%0A%0A%20%20%20%20%23%20Obter%20o%20tamanho%20da%20pilha%0A%20%20%20%20size%20%3D%20len%28stack%29%0A%20%20%20%20print%28%22Tamanho%20da%20pilha%20%28size%29%20%3D%22,%20size%29%0A%0A%20%20%20%20%23%20Verificar%20se%20a%20pilha%20est%C3%A1%20vazia%0A%20%20%20%20is_empty%20%3D%20len%28stack%29%20%3D%3D%200%0A%20%20%20%20print%28%22A%20pilha%20est%C3%A1%20vazia%20%3D%22,%20is_empty%29&cumulative=false&curInstr=2&heapPrimitives=nevernest&mode=display&origin=opt-frontend.js&py=311&rawInputLstJSON=%5B%5D&textReferences=false
