import heapq

class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        pq = []
        for i, node in enumerate(lists):
            if node is not None:
                heapq.heappush(pq, (node.val, i, node))

        dummy = ListNode(-1)
        curr = dummy
        counter = len(lists)

        while pq:
            _, _, min_node = heapq.heappop(pq)
            curr.next = min_node
            curr = curr.next
            if min_node.next is not None:
                heapq.heappush(pq, (min_node.next.val, counter, min_node.next))
                counter += 1

        return dummy.next