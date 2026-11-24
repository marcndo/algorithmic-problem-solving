def has_cycle(head):
    seen = set()
    curr = head
    while curr:
        if curr in seen:
            return True
        else:
            seen.add(curr)
            curr = curr.next
    return False
        
def optimal(head):
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False
