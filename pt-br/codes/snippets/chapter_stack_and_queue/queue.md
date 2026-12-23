<!-- [snippet]{queue_operations} -->
```python title="queue.py"
from collections import deque

# Inicializar a fila
# Em Python, a classe de fila dupla deque é normalmente usada como fila
# queue.Queue() é uma classe própria de fila, mas pouco prática aqui; por isso, não a recomendamos
que: deque[int] = deque()

# Enfileirar elementos
que.append(1)
que.append(3)
que.append(2)
que.append(5)
que.append(4)

# Consultar o elemento do início
front: int = que[0]

# Desenfileirar um elemento
pop: int = que.popleft()

# Obter o tamanho da fila
size: int = len(que)

# Verificar se a fila está vazia
is_empty: bool = len(que) == 0
```

```cpp title="queue.cpp"
/* Inicializar a fila */
queue<int> queue;

/* Enfileirar elementos */
queue.push(1);
queue.push(3);
queue.push(2);
queue.push(5);
queue.push(4);

/* Consultar o elemento do início */
int front = queue.front();

/* Desenfileirar um elemento */
queue.pop();

/* Obter o tamanho da fila */
int size = queue.size();

/* Verificar se a fila está vazia */
bool empty = queue.empty();
```

```java title="queue.java"
/* Inicializar a fila */
Queue<Integer> queue = new LinkedList<>();

/* Enfileirar elementos */
queue.offer(1);
queue.offer(3);
queue.offer(2);
queue.offer(5);
queue.offer(4);

/* Consultar o elemento do início */
int peek = queue.peek();

/* Desenfileirar um elemento */
int pop = queue.poll();

/* Obter o tamanho da fila */
int size = queue.size();

/* Verificar se a fila está vazia */
boolean isEmpty = queue.isEmpty();
```

```csharp title="queue.cs"
/* Inicializar a fila */
Queue<int> queue = new();

/* Enfileirar elementos */
queue.Enqueue(1);
queue.Enqueue(3);
queue.Enqueue(2);
queue.Enqueue(5);
queue.Enqueue(4);

/* Consultar o elemento do início */
int peek = queue.Peek();

/* Desenfileirar um elemento */
int pop = queue.Dequeue();

/* Obter o tamanho da fila */
int size = queue.Count;

/* Verificar se a fila está vazia */
bool isEmpty = queue.Count == 0;
```

```go title="queue_test.go"
/* Inicializar a fila */
// Em Go, usar list.List como fila
queue := list.New()

/* Enfileirar elementos */
queue.PushBack(1)
queue.PushBack(3)
queue.PushBack(2)
queue.PushBack(5)
queue.PushBack(4)

/* Consultar o elemento do início */
peek := queue.Front()

/* Desenfileirar um elemento */
pop := queue.Front()
queue.Remove(pop)

/* Obter o tamanho da fila */
size := queue.Len()

/* Verificar se a fila está vazia */
isEmpty := queue.Len() == 0
```

```swift title="queue.swift"
/* Inicializar a fila */
// Swift não tem classe de fila nativa; usar Array como fila
var queue: [Int] = []

/* Enfileirar elementos */
queue.append(1)
queue.append(3)
queue.append(2)
queue.append(5)
queue.append(4)

/* Consultar o elemento do início */
let peek = queue.first!

/* Desenfileirar um elemento */
// Com Array, removeFirst tem complexidade de tempo O(n)
let pop = queue.removeFirst()

/* Obter o tamanho da fila */
let size = queue.count

/* Verificar se a fila está vazia */
let isEmpty = queue.isEmpty
```

```javascript title="queue.js"
/* Inicializar a fila */
// JavaScript não tem fila nativa; usar Array como fila
const queue = [];

/* Enfileirar elementos */
queue.push(1);
queue.push(3);
queue.push(2);
queue.push(5);
queue.push(4);

/* Consultar o elemento do início */
const peek = queue[0];

/* Desenfileirar um elemento */
// Como a fila usa um vetor, shift() tem complexidade de tempo O(n)
const pop = queue.shift();

/* Obter o tamanho da fila */
const size = queue.length;

/* Verificar se a fila está vazia */
const isEmpty = queue.length === 0;
```

```typescript title="queue.ts"
/* Inicializar a fila */
// TypeScript não tem fila nativa; usar Array como fila
const queue: number[] = [];

/* Enfileirar elementos */
queue.push(1);
queue.push(3);
queue.push(2);
queue.push(5);
queue.push(4);

/* Consultar o elemento do início */
const peek = queue[0];

/* Desenfileirar um elemento */
// Como a fila usa um vetor, shift() tem complexidade de tempo O(n)
const pop = queue.shift();

/* Obter o tamanho da fila */
const size = queue.length;

/* Verificar se a fila está vazia */
const isEmpty = queue.length === 0;
```

```dart title="queue.dart"
/* Inicializar a fila */
// Em Dart, a classe Queue é uma fila dupla, normalmente usada como fila
final Queue<int> queue = Queue();

/* Enfileirar elementos */
queue.add(1);
queue.add(3);
queue.add(2);
queue.add(5);
queue.add(4);

/* Consultar o elemento do início */
final int peek = queue.first;

/* Desenfileirar um elemento */
final int pop = queue.removeFirst();

/* Obter o tamanho da fila */
final int size = queue.length;

/* Verificar se a fila está vazia */
final bool isEmpty = queue.isEmpty;
```

```rust title="queue.rs"
// Inicializar a fila
// Em Rust, a fila dupla VecDeque é normalmente usada como fila
let mut queue: VecDeque<i32> = VecDeque::new();

// Enfileirar elementos
queue.push_back(1);
queue.push_back(3);
queue.push_back(2);
queue.push_back(5);
queue.push_back(4);

// Consultar o elemento do início
let peek = queue.front().unwrap();

// Desenfileirar um elemento
let pop = queue.pop_front().unwrap();

// Obter o tamanho da fila
let size = queue.len();

// Verificar se a fila está vazia
let is_empty = queue.is_empty();
```

```c title="queue.c"
// C não tem fila nativa
```

```kotlin title="queue.kt"
/* Inicializar a fila */
val queue = LinkedList<Int>()

/* Enfileirar elementos */
queue.offer(1)
queue.offer(3)
queue.offer(2)
queue.offer(5)
queue.offer(4)

/* Consultar o elemento do início */
val peek = queue.peek()

/* Desenfileirar um elemento */
val pop = queue.poll()

/* Obter o tamanho da fila */
val size = queue.size

/* Verificar se a fila está vazia */
val isEmpty = queue.isEmpty()
```

```ruby title="queue.rb"
# Inicializar a fila
# A Thread::Queue nativa do Ruby não permite consultar o início nem percorrer a fila; usar Array como fila
queue = []

# Enfileirar elementos
queue.push(1)
queue.push(3)
queue.push(2)
queue.push(5)
queue.push(4)

# Consultar o elemento do início
peek = queue.first

# Desenfileirar um elemento
# Como a fila usa um vetor, Array#shift tem complexidade de tempo O(n)
pop = queue.shift

# Obter o tamanho da fila
size = queue.length

# Verificar se a fila está vazia
is_empty = queue.empty?
```

<!-- [tutor]{queue_operations_tutor} -->
https://pythontutor.com/render.html#code=from%20collections%20import%20deque%0A%0A%22%22%22C%C3%B3digo%20de%20teste%22%22%22%0Aif%20__name__%20%3D%3D%20%22__main__%22%3A%0A%20%20%20%20%23%20Inicializar%20a%20fila%0A%20%20%20%20%23%20Em%20Python,%20a%20classe%20de%20fila%20dupla%20deque%20%C3%A9%20normalmente%20usada%20como%20fila%0A%20%20%20%20%23%20queue.Queue%28%29%20%C3%A9%20uma%20classe%20pr%C3%B3pria%20de%20fila,%20mas%20pouco%20pr%C3%A1tica%20aqui%0A%20%20%20%20que%20%3D%20deque%28%29%0A%0A%20%20%20%20%23%20Enfileirar%20elementos%0A%20%20%20%20que.append%281%29%0A%20%20%20%20que.append%283%29%0A%20%20%20%20que.append%282%29%0A%20%20%20%20que.append%285%29%0A%20%20%20%20que.append%284%29%0A%20%20%20%20print%28%22Fila%20%28que%29%20%3D%22,%20que%29%0A%0A%20%20%20%20%23%20Consultar%20o%20elemento%20do%20in%C3%ADcio%0A%20%20%20%20front%20%3D%20que%5B0%5D%0A%20%20%20%20print%28%22Elemento%20do%20in%C3%ADcio%20%28front%29%20%3D%22,%20front%29%0A%0A%20%20%20%20%23%20Desenfileirar%20um%20elemento%0A%20%20%20%20pop%20%3D%20que.popleft%28%29%0A%20%20%20%20print%28%22Elemento%20desenfileirado%20%28pop%29%20%3D%22,%20pop%29%0A%20%20%20%20print%28%22que%20ap%C3%B3s%20desenfileirar%20%3D%22,%20que%29%0A%0A%20%20%20%20%23%20Obter%20o%20tamanho%20da%20fila%0A%20%20%20%20size%20%3D%20len%28que%29%0A%20%20%20%20print%28%22Tamanho%20da%20fila%20%28size%29%20%3D%22,%20size%29%0A%0A%20%20%20%20%23%20Verificar%20se%20a%20fila%20est%C3%A1%20vazia%0A%20%20%20%20is_empty%20%3D%20len%28que%29%20%3D%3D%200%0A%20%20%20%20print%28%22A%20fila%20est%C3%A1%20vazia%20%3D%22,%20is_empty%29&cumulative=false&curInstr=3&heapPrimitives=nevernest&mode=display&origin=opt-frontend.js&py=311&rawInputLstJSON=%5B%5D&textReferences=false
