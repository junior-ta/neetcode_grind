# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        sortedl=ptrnew=None

        ptr1=list1
        ptr2=list2

        while ptr1 and ptr2: 
            if ptr1.val<=ptr2.val:
                if not sortedl:
                    sortedl=ptr1
                    ptrnew=ptr1
                else:
                    ptrnew.next=ptr1
                    ptrnew=ptrnew.next

                if not ptr1.next:
                    ptrnew.next=ptr2
                    break
                ptr1=ptr1.next

            
            else:
                if not sortedl:
                    sortedl=ptr2
                    ptrnew=ptr2
                else:
                    ptrnew.next=ptr2
                    ptrnew=ptrnew.next

                if not ptr2.next:
                    ptrnew.next=ptr1
                    break
                ptr2=ptr2.next        
            
        return sortedl or ptr1 or ptr2
