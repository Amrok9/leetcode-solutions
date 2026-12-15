class Solution(object):
    def mergeTwoLists(self, list1, list2):
        newlist = []

        while list1:                     # h7ot awl list fe list gdeda
            newlist.append(list1.val)
            list1 = list1.next

        while list2:                     # h7ot tany list fe list gdeda
            newlist.append(list2.val)
            list2 = list2.next

        newlist.sort()                   #hrtbthom increasing order

        head = None                      #hrg3ha tany linked list
        for num in reversed(newlist):
            head = ListNode(num, head)
        return head