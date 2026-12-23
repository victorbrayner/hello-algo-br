<!-- [snippet]{deque_operations} -->
```python title="deque.py"
from collections import deque

# Inicializar a fila dupla
deq: deque[int] = deque()

# Enfileirar elementos
deq.append(2)  # Enfileirar no fim
deq.append(5)
deq.append(4)
deq.appendleft(3)  # Enfileirar no início
deq.appendleft(1)

# Consultar os elementos do início e do fim
front: int = deq[0]  # Elemento do início
rear: int = deq[-1]  # Elemento do fim

# Desenfileirar elementos das duas extremidades
pop_front: int = deq.popleft()  # Desenfileirar do início
pop_rear: int = deq.pop()  # Desenfileirar do fim

# Obter o tamanho da fila dupla
size: int = len(deq)

# Verificar se a fila dupla está vazia
is_empty: bool = len(deq) == 0
```

```cpp title="deque.cpp"
/* Inicializar a fila dupla */
deque<int> deque;

/* Enfileirar elementos */
deque.push_back(2); // Enfileirar no fim
deque.push_back(5);
deque.push_back(4);
deque.push_front(3); // Enfileirar no início
deque.push_front(1);

/* Consultar os elementos do início e do fim */
int front = deque.front(); // Elemento do início
int back = deque.back(); // Elemento do fim

/* Desenfileirar elementos das duas extremidades */
deque.pop_front(); // Remover o elemento do início
deque.pop_back(); // Remover o elemento do fim

/* Obter o tamanho da fila dupla */
int size = deque.size();

/* Verificar se a fila dupla está vazia */
bool empty = deque.empty();
```

```java title="deque.java"
/* Inicializar a fila dupla */
Deque<Integer> deque = new LinkedList<>();

/* Enfileirar elementos */
deque.offerLast(2); // Enfileirar no fim
deque.offerLast(5);
deque.offerLast(4);
deque.offerFirst(3); // Enfileirar no início
deque.offerFirst(1);

/* Consultar os elementos do início e do fim */
int peekFirst = deque.peekFirst(); // Elemento do início
int peekLast = deque.peekLast(); // Elemento do fim

/* Desenfileirar elementos das duas extremidades */
int popFirst = deque.pollFirst(); // Desenfileirar do início
int popLast = deque.pollLast(); // Desenfileirar do fim

/* Obter o tamanho da fila dupla */
int size = deque.size();

/* Verificar se a fila dupla está vazia */
boolean isEmpty = deque.isEmpty();
```

```csharp title="deque.cs"
/* Inicializar a fila dupla */
// Em C#, usar LinkedList como fila dupla
LinkedList<int> deque = new();

/* Enfileirar elementos */
deque.AddLast(2);   // Enfileirar no fim
deque.AddLast(5);
deque.AddLast(4);
deque.AddFirst(3);  // Enfileirar no início
deque.AddFirst(1);

/* Consultar os elementos do início e do fim */
int? peekFirst = deque.First?.Value;  // Elemento do início
int? peekLast = deque.Last?.Value;    // Elemento do fim

/* Desenfileirar elementos das duas extremidades */
deque.RemoveFirst();  // Remover o elemento do início
deque.RemoveLast();   // Remover o elemento do fim

/* Obter o tamanho da fila dupla */
int size = deque.Count;

/* Verificar se a fila dupla está vazia */
bool isEmpty = deque.Count == 0;
```

```go title="deque_test.go"
/* Inicializar a fila dupla */
// Em Go, usar list.List como fila dupla
deque := list.New()

/* Enfileirar elementos */
deque.PushBack(2) // Enfileirar no fim
deque.PushBack(5)
deque.PushBack(4)
deque.PushFront(3) // Enfileirar no início
deque.PushFront(1)

/* Consultar os elementos do início e do fim */
front := deque.Front() // Elemento do início
rear := deque.Back() // Elemento do fim

/* Desenfileirar elementos das duas extremidades */
deque.Remove(front) // Remover o elemento do início
deque.Remove(rear) // Remover o elemento do fim

/* Obter o tamanho da fila dupla */
size := deque.Len()

/* Verificar se a fila dupla está vazia */
isEmpty := deque.Len() == 0
```

```swift title="deque.swift"
/* Inicializar a fila dupla */
// Swift não tem classe de fila dupla nativa; usar Array como fila dupla
var deque: [Int] = []

/* Enfileirar elementos */
deque.append(2) // Enfileirar no fim
deque.append(5)
deque.append(4)
deque.insert(3, at: 0) // Enfileirar no início
deque.insert(1, at: 0)

/* Consultar os elementos do início e do fim */
let peekFirst = deque.first! // Elemento do início
let peekLast = deque.last! // Elemento do fim

/* Desenfileirar elementos das duas extremidades */
// Com Array, removeFirst tem complexidade de tempo O(n)
let popFirst = deque.removeFirst() // Desenfileirar do início
let popLast = deque.removeLast() // Desenfileirar do fim

/* Obter o tamanho da fila dupla */
let size = deque.count

/* Verificar se a fila dupla está vazia */
let isEmpty = deque.isEmpty
```

```javascript title="deque.js"
/* Inicializar a fila dupla */
// JavaScript não tem fila dupla nativa; usar Array como fila dupla
const deque = [];

/* Enfileirar elementos */
deque.push(2);
deque.push(5);
deque.push(4);
// Como a fila dupla usa um vetor, unshift() tem complexidade de tempo O(n)
deque.unshift(3);
deque.unshift(1);

/* Consultar os elementos do início e do fim */
const peekFirst = deque[0];
const peekLast = deque[deque.length - 1];

/* Desenfileirar elementos das duas extremidades */
// Como a fila dupla usa um vetor, shift() tem complexidade de tempo O(n)
const popFront = deque.shift();
const popBack = deque.pop();

/* Obter o tamanho da fila dupla */
const size = deque.length;

/* Verificar se a fila dupla está vazia */
const isEmpty = size === 0;
```

```typescript title="deque.ts"
/* Inicializar a fila dupla */
// TypeScript não tem fila dupla nativa; usar Array como fila dupla
const deque: number[] = [];

/* Enfileirar elementos */
deque.push(2);
deque.push(5);
deque.push(4);
// Como a fila dupla usa um vetor, unshift() tem complexidade de tempo O(n)
deque.unshift(3);
deque.unshift(1);

/* Consultar os elementos do início e do fim */
const peekFirst: number = deque[0];
const peekLast: number = deque[deque.length - 1];

/* Desenfileirar elementos das duas extremidades */
// Como a fila dupla usa um vetor, shift() tem complexidade de tempo O(n)
const popFront: number = deque.shift() as number;
const popBack: number = deque.pop() as number;

/* Obter o tamanho da fila dupla */
const size: number = deque.length;

/* Verificar se a fila dupla está vazia */
const isEmpty: boolean = size === 0;
```

```dart title="deque.dart"
/* Inicializar a fila dupla */
// Em Dart, Queue é definida como uma fila dupla
final Queue<int> deque = Queue();

/* Enfileirar elementos */
deque.addLast(2); // Enfileirar no fim
deque.addLast(5);
deque.addLast(4);
deque.addFirst(3); // Enfileirar no início
deque.addFirst(1);

/* Consultar os elementos do início e do fim */
final int peekFirst = deque.first; // Elemento do início
final int peekLast = deque.last; // Elemento do fim

/* Desenfileirar elementos das duas extremidades */
final int popFirst = deque.removeFirst(); // Desenfileirar do início
final int popLast = deque.removeLast(); // Desenfileirar do fim

/* Obter o tamanho da fila dupla */
final int size = deque.length;

/* Verificar se a fila dupla está vazia */
final bool isEmpty = deque.isEmpty;
```

```rust title="deque.rs"
// Inicializar a fila dupla
let mut deque: VecDeque<i32> = VecDeque::new();

/* Enfileirar elementos */
deque.push_back(2); // Enfileirar no fim
deque.push_back(5);
deque.push_back(4);
deque.push_front(3); // Enfileirar no início
deque.push_front(1);

// Consultar os elementos do início e do fim
let peek_first = deque.front().unwrap(); // Elemento do início
let peek_last = deque.back().unwrap(); // Elemento do fim

// Desenfileirar elementos das duas extremidades
let pop_first = deque.pop_front().unwrap(); // Desenfileirar do início
let pop_last = deque.pop_back().unwrap(); // Desenfileirar do fim

// Obter o tamanho da fila dupla
let size = deque.len();

// Verificar se a fila dupla está vazia
let is_empty = deque.is_empty();
```

```c title="deque.c"
// C não tem fila dupla nativa
```

```kotlin title="deque.kt"
/* Inicializar a fila dupla */
val deque = LinkedList<Int>()

/* Enfileirar elementos */
deque.offerLast(2) // Enfileirar no fim
deque.offerLast(5)
deque.offerLast(4)
deque.offerFirst(3) // Enfileirar no início
deque.offerFirst(1)

/* Consultar os elementos do início e do fim */
val peekFirst = deque.peekFirst() // Elemento do início
val peekLast = deque.peekLast() // Elemento do fim

/* Desenfileirar elementos das duas extremidades */
val popFirst = deque.pollFirst() // Desenfileirar do início
val popLast = deque.pollLast() // Desenfileirar do fim

/* Obter o tamanho da fila dupla */
val size = deque.size

/* Verificar se a fila dupla está vazia */
val isEmpty = deque.isEmpty()
```

```ruby title="deque.rb"
# Inicializar a fila dupla
# Ruby não tem fila dupla nativa; usar Array como fila dupla
deque = []

# Enfileirar elementos
deque << 2
deque << 5
deque << 4
# Como a fila dupla usa um vetor, Array#unshift tem complexidade de tempo O(n)
deque.unshift(3)
deque.unshift(1)

# Consultar os elementos do início e do fim
peek_first = deque.first
peek_last = deque.last

# Desenfileirar elementos das duas extremidades
# Como a fila dupla usa um vetor, Array#shift tem complexidade de tempo O(n)
pop_front = deque.shift
pop_back = deque.pop

# Obter o tamanho da fila dupla
size = deque.length

# Verificar se a fila dupla está vazia
is_empty = size.zero?
```

<!-- [tutor]{deque_operations_tutor} -->
https://pythontutor.com/render.html#code=from%20collections%20import%20deque%0A%0A%22%22%22C%C3%B3digo%20de%20teste%22%22%22%0Aif%20__name__%20%3D%3D%20%22__main__%22%3A%0A%20%20%20%20%23%20Inicializar%20a%20fila%20dupla%0A%20%20%20%20deq%20%3D%20deque%28%29%0A%0A%20%20%20%20%23%20Enfileirar%20elementos%0A%20%20%20%20deq.append%282%29%20%20%23%20Adicionar%20ao%20fim%20da%20fila%0A%20%20%20%20deq.append%285%29%0A%20%20%20%20deq.append%284%29%0A%20%20%20%20deq.appendleft%283%29%20%20%23%20Adicionar%20ao%20in%C3%ADcio%20da%20fila%0A%20%20%20%20deq.appendleft%281%29%0A%20%20%20%20print%28%22deque%20%3D%22,%20deq%29%0A%0A%20%20%20%20%23%20Consultar%20elementos%0A%20%20%20%20front%20%3D%20deq%5B0%5D%20%20%23%20Elemento%20do%20in%C3%ADcio%0A%20%20%20%20print%28%22Elemento%20do%20in%C3%ADcio%20%28front%29%20%3D%22,%20front%29%0A%20%20%20%20rear%20%3D%20deq%5B-1%5D%20%20%23%20Elemento%20do%20fim%0A%20%20%20%20print%28%22Elemento%20do%20fim%20%28rear%29%20%3D%22,%20rear%29%0A%0A%20%20%20%20%23%20Desenfileirar%20elementos%0A%20%20%20%20pop_front%20%3D%20deq.popleft%28%29%20%20%23%20Remover%20o%20elemento%20do%20in%C3%ADcio%0A%20%20%20%20print%28%22Desenfileirado%20do%20in%C3%ADcio%20%28pop_front%29%20%3D%22,%20pop_front%29%0A%20%20%20%20print%28%22deque%20ap%C3%B3s%20desenfileirar%20do%20in%C3%ADcio%20%3D%22,%20deq%29%0A%20%20%20%20pop_rear%20%3D%20deq.pop%28%29%20%20%23%20Remover%20o%20elemento%20do%20fim%0A%20%20%20%20print%28%22Desenfileirado%20do%20fim%20%28pop_rear%29%20%3D%22,%20pop_rear%29%0A%20%20%20%20print%28%22deque%20ap%C3%B3s%20desenfileirar%20do%20fim%20%3D%22,%20deq%29%0A%0A%20%20%20%20%23%20Obter%20o%20tamanho%20da%20fila%20dupla%0A%20%20%20%20size%20%3D%20len%28deq%29%0A%20%20%20%20print%28%22Tamanho%20da%20fila%20dupla%20%28size%29%20%3D%22,%20size%29%0A%0A%20%20%20%20%23%20Verificar%20se%20a%20fila%20dupla%20est%C3%A1%20vazia%0A%20%20%20%20is_empty%20%3D%20len%28deq%29%20%3D%3D%200%0A%20%20%20%20print%28%22A%20fila%20dupla%20est%C3%A1%20vazia%20%3D%22,%20is_empty%29&cumulative=false&curInstr=3&heapPrimitives=nevernest&mode=display&origin=opt-frontend.js&py=311&rawInputLstJSON=%5B%5D&textReferences=false
