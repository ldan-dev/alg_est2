class PriorityQueue:
	"""Simple binary-heap based priority queue.

	By default this is a min-heap (smaller items have higher priority).
	If `reverse=True` it acts like a max-heap (larger items have higher priority).
	Items must be comparable with < and > (e.g., numbers or tuples (priority, value)).
	"""

	def __init__(self, items=None, reverse: bool = False):
		self._data = []
		self._reverse = bool(reverse)
		if items:
			for it in items:
				self.push(it)

	def _better(self, a, b):
		return a > b if self._reverse else a < b

	def push(self, item):
		self._data.append(item)
		self._sift_up(len(self._data) - 1)

	def pop(self):
		if not self._data:
			raise IndexError("pop from empty PriorityQueue")
		# swap root with last and remove last
		n = len(self._data)
		if n == 1:
			return self._data.pop()
		self._data[0], self._data[-1] = self._data[-1], self._data[0]
		item = self._data.pop()
		self._sift_down(0)
		return item

	def peek(self):
		if not self._data:
			raise IndexError("peek from empty PriorityQueue")
		return self._data[0]

	def _sift_up(self, idx):
		while idx > 0:
			parent = (idx - 1) // 2
			if self._better(self._data[idx], self._data[parent]):
				self._data[idx], self._data[parent] = self._data[parent], self._data[idx]
				idx = parent
			else:
				break

	def _sift_down(self, idx):
		n = len(self._data)
		while True:
			left = 2 * idx + 1
			right = left + 1
			best = idx
			if left < n and self._better(self._data[left], self._data[best]):
				best = left
			if right < n and self._better(self._data[right], self._data[best]):
				best = right
			if best == idx:
				break
			self._data[idx], self._data[best] = self._data[best], self._data[idx]
			idx = best

	def is_empty(self):
		return len(self._data) == 0

	def __len__(self):
		return len(self._data)

	def clear(self):
		self._data.clear()

	def to_sorted_list(self):
		"""Return a non-destructive sorted list of elements by priority.

		For min-heap (default) returns ascending order; for max-heap returns descending.
		"""
		return sorted(self._data, reverse=self._reverse)

	def __repr__(self):
		return f"PriorityQueue({self._data!r}, reverse={self._reverse})"


if __name__ == "__main__":
	# Demo usage
	print("Demo: PriorityQueue as min-heap (numbers)")
	pq = PriorityQueue()
	for x in [5, 1, 3, 4, 2]:
		pq.push(x)
	print("queue:", pq)
	while not pq.is_empty():
		print("pop ->", pq.pop())

	print("\nDemo: PriorityQueue with (priority, value) tuples")
	items = [(3, 'c'), (1, 'a'), (2, 'b'), (5, 'e'), (4, 'd')]
	pq2 = PriorityQueue(items)
	print("peek:", pq2.peek())
	print("sorted non-destructive:", pq2.to_sorted_list())
	print("pops:")
	while pq2:
		print(pq2.pop())

