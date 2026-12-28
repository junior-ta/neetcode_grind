# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        sorted=None
        ptrnew=None

        ptr1=list1
        ptr2=list2

        while True:
            if ptr1 and ptr2: 
                if ptr1.val<=ptr2.val:
                    if not sorted:
                        sorted=ptr1
                        ptrnew=ptr1
                    else:
                        ptrnew.next=ptr1
                        ptrnew=ptrnew.next


                    if ptr1.next:
                        ptr1=ptr1.next
                    else:
                        ptrnew.next= ptr2
                        break
                
                else:
                    if not sorted:
                        sorted=ptr2
                        ptrnew=ptr2
                    else:
                        ptrnew.next=ptr2
                        ptrnew=ptrnew.next

                    if ptr2.next:
                        ptr2=ptr2.next
                    else:
                        ptrnew.next=ptr1
                        break
            
            else:
                if ptr1: 
                    sorted=ptr1
                    break
                else: 
                    sorted=ptr2
                    break

        return sorted
