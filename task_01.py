from typing import Optional

class Node:
    def __init__(self, data) -> None:
        self.data = data
        self.next: Optional["Node"] = None
        
class LinkedList:
    def __init__(self) -> None:
        self.head: Optional["Node"] = None

    def insert_at_beginning(self, data) -> None:
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data) -> None:
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            cur = self.head
            
            while cur.next is not None:
                cur = cur.next
            cur.next = new_node

    def insert_after(self, prev_node: Optional["Node"], data) -> None:
        if prev_node is None:
            print("Попереднього вузла не існує.")
            return
        new_node = Node(data)
        new_node.next = prev_node.next
        prev_node.next = new_node

    def delete_node(self, key: int) -> None:
        cur = self.head
        if cur and cur.data == key:
            self.head = cur.next
            cur = None
            return
        prev: Optional["Node"] = None
        while cur and cur.data != key:
            prev = cur
            cur = cur.next
        if cur is None:
            return
        # prev is guaranteed not None here
        assert prev is not None
        prev.next = cur.next
        cur = None

    def search_element(self, data: int) -> Optional["Node"]:
        cur = self.head
        while cur:
            if cur.data == data:
                return cur
            cur = cur.next
        return None

    def print_list(self):
        current = self.head
        while current:
            print(current.data)
            current = current.next
            
    def reverse(self) -> None:
        prev: Optional["Node"] = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev
        
    def merge_lists(self, a: Optional["Node"], b: Optional["Node"]) -> None:
        dummy = Node(0)
        tail = dummy
        while a and b:
            if a.data < b.data:
                tail.next = a
                a = a.next
            else:
                tail.next = b
                b = b.next
            tail = tail.next
        tail.next = a if a else b
        self.head = dummy.next
        
    def find_middle(self) -> Optional["Node"]:
        slow = self.head
        fast = self.head
        while fast and fast.next:
            assert slow is not None
            slow = slow.next
            fast = fast.next.next
        return slow
    
    def merge_sort(self) -> None:
        if self.head is None or self.head.next is None:
            return

        slow = self.head
        fast = self.head
        prev_slow: Optional["Node"] = None

        while fast and fast.next:
            prev_slow = slow
            assert slow is not None
            slow = slow.next
            fast = fast.next.next

        assert prev_slow is not None
        next_to_middle = prev_slow.next
        prev_slow.next = None

        left_half = LinkedList()
        left_half.head = self.head
        left_half.merge_sort()
        right_half = LinkedList()
        right_half.head = next_to_middle
        right_half.merge_sort()
        
        sorted_list = LinkedList()
        sorted_list.merge_lists(left_half.head, right_half.head)
        self.head = sorted_list.head
        
        
if __name__ == "__main__":
    linked_list = LinkedList()
    linked_list.insert_at_end(38)
    linked_list.insert_at_end(27)
    linked_list.insert_at_end(43)
    linked_list.insert_at_end(3)
    linked_list.insert_at_end(9)
    linked_list.insert_at_end(82)
    linked_list.insert_at_end(10)

    print("Невідсортований список:")
    linked_list.print_list()

    linked_list.reverse()
    print("\nСписок після реверсу:")
    linked_list.print_list()

    linked_list.merge_sort()

    print("\nВідсортований список:")
    linked_list.print_list()

    print("\nОбєднання двох відсортованих списків:")

    list2 = LinkedList()
    list2.insert_at_end(2)
    list2.insert_at_end(4)
    list2.insert_at_end(6)
    list2.insert_at_end(8)

    merged_list = LinkedList()
    merged_list.merge_lists(linked_list.head, list2.head)
    merged_list.print_list()