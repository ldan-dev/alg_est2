class _Node:
	def __init__(self, value, parent=None):
		self.value = value
		self.parent = parent
		self.left = None
		self.right = None


class PriorityQueue:
	"""Binary-heap priority queue implemented with explicit nodes.

	The tree is kept complete by using the binary representation of the
	insertion/removal index to navigate to the correct node
	By default it's a min-heap; `reverse=True` makes it a max-heap
	"""

	def __init__(self, items=None, reverse: bool = False):
		self.root = None
		self.size = 0
		self._reverse = bool(reverse)
		if items:
			for it in items:
				self.push(it)

	def _better(self, a, b):
		return a > b if self._reverse else a < b

	def _node_at(self, index):
		"""return node at 1-based index following binary path (MSB omitted)

		Example: index=1 -> root; index=5 (0b101) -> path '01' -> left then right
		"""
		if index < 1 or self.root is None:
			return None
		if index == 1:
			return self.root
		path = bin(index)[3:]
		node = self.root
		for ch in path:
			if node is None:
				return None
			node = node.left if ch == '0' else node.right
		return node

	def push(self, item):
		self.size += 1
		if self.size == 1:
			self.root = _Node(item)
			return
		parent_idx = self.size // 2
		parent = self._node_at(parent_idx)
		new = _Node(item, parent)
		if parent.left is None:
			parent.left = new
		else:
			parent.right = new
		self._sift_up(new)

	def _sift_up(self, node):
		while node.parent is not None and self._better(node.value, node.parent.value):
			node.value, node.parent.value = node.parent.value, node.value
			node = node.parent

	def pop(self):
		if self.size == 0 or self.root is None:
			raise IndexError("pop from empty PriorityQueue")
		root_val = self.root.value
		if self.size == 1:
			self.root = None
			self.size = 0
			return root_val
		last = self._node_at(self.size)
		# Move last value to root, remove last node
		self.root.value = last.value
		parent = last.parent
		if parent.left is last:
			parent.left = None
		else:
			parent.right = None
		self.size -= 1
		self._sift_down(self.root)
		return root_val

	def _sift_down(self, node):
		while True:
			left = node.left
			right = node.right
			if left is None and right is None:
				break
			# choose better child
			best = left if right is None else (right if left is None else (left if self._better(left.value, right.value) else right))
			if self._better(best.value, node.value):
				node.value, best.value = best.value, node.value
				node = best
			else:
				break

	def peek(self):
		if self.root is None:
			raise IndexError("peek from empty PriorityQueue")
		return self.root.value

	def is_empty(self):
		return self.size == 0

	def __len__(self):
		return self.size

	def clear(self):
		self.root = None
		self.size = 0

	def to_sorted_list(self):
		"""Return non-destructive sorted list of values by priority.

		Works by cloning values into a new node-based queue and popping from it.
		"""
		vals = []
		# collect values by level-order
		if self.root is None:
			return vals
		q = [self.root]
		for n in q:
			vals.append(n.value)
			if n.left:
				q.append(n.left)
			if n.right:
				q.append(n.right)
		# build a new queue and pop from it
		clone = PriorityQueue(vals, reverse=self._reverse)
		out = []
		while not clone.is_empty():
			out.append(clone.pop())
		return out

	def __repr__(self):
		# represent as level-order list
		if not self.root:
			return "PriorityQueue([])"
		q = [self.root]
		vals = []
		for n in q:
			vals.append(n.value)
			if n.left:
				q.append(n.left)
			if n.right:
				q.append(n.right)
		return f"PriorityQueue({vals!r}, reverse={self._reverse})"


if __name__ == "__main__":
	print("Demo (nodes): min-heap with numbers")
	pq = PriorityQueue()
	for x in [5, 1, 3, 4, 2, 0]:
		pq.push(x)
	print("level-order:", pq)
	while not pq.is_empty():
		print("pop ->", pq.pop())

	print("\nDemo (nodes): heap with (priority, value) tuples")
	items = [(3, 'c'), (1, 'a'), (2, 'b'), (5, 'e'), (4, 'd')]
	pq2 = PriorityQueue(items)
	print("peek:", pq2.peek())
	print("sorted non-destructive:", pq2.to_sorted_list())
	print("pops:")
	while not pq2.is_empty():
		print(pq2.pop())

