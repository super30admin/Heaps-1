#Problem 2

# Divide and conquer done iteratively. I found this to be easier to implement.

# We repeatedly merge the lists in pairs:
# In one pass:
    # Merge list 0 and list 1
    # Merge list 2 and list 3
    # Merge list 4 and list 5
    # ... and so on.
# After this pass, we have fewer lists (about half as many).
# Repeat this process on the new list of merged lists until only one list remains.


#T: O(nlogk)
#S: O(k), Where k is the total number of lists and n is the total number of nodes across k lists.

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        if len(lists) == 0 or not lists:
            return None

        while len(lists) > 1:
            mergedList = []
            for i in range(0, len(lists), 2):
                list1 = lists[i]
                list2 = lists[i+1] if i+1 < len(lists) else None
                mergedList.append(self.mergeTwoLists(list1, list2))

            lists = mergedList

        return lists[0]

    def mergeTwoLists(self, list1, list2):
        dummy = ListNode(0)
        curr = dummy

        while list1 and list2:
            if list1.val < list2.val:
                curr.next = list1
                list1 = list1.next

            else:
                curr.next = list2
                list2 = list2.next

            curr = curr.next

        if list1 or list2:
            curr.next = list1 or list2

        return dummy.next
