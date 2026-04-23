# The Search Problem we have is looking for a contact in in a list of contacts.
# These contacts are in a phone book, listed in alphabetical order.
# We are looking for a specific contact, and we want to find it as quickly as possible.
# The data represents the name of the contact.
# In this case, the contact list is long. Since it is already sorted in alphabetical order, we can use binary search.
# This will be more efficient as it is already sorted and there is a lot of data.
# Linear search would be inefficient as it would require us to go through each contact one by one until we find the desired contact, which could take a long time if the contact is towards the end of the list.
# In this data set, we are looking for "Sarah Sunderland", which is towards the end of the list, so binary search would be more efficient in this case.

contact_names = [
    "Alice Brown",
    "Beryl White",
    "Charlie Johnson",
    "David Mark",
    "Emily Davis",
    "Frank Smith",
    "Grace Carter",
    "Hannah Brown",
    "Ian Smith",
    "Jack Johnson",
    "Karen Jones",
    "Liam Johnson",
    "Mia Miller",
    "Noah Davis",
    "Olivia Walker",
    "Quinn King",
    "Rachel Scott",
    "Sarah Sunderland",
    "Tina Turner",
]


def binary_search(contacts, target):
    low = 0
    high = len(contacts) - 1
    while low <= high:
        mid = (low + high) // 2
        if contacts[mid] == target:
            return mid
        elif contacts[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


target_contact = "Sarah Sunderland"
result = binary_search(contact_names, target_contact)
if result != -1:
    print(f"{target_contact} found at index {result}.")
else:
    print(f"{target_contact} not found in the contact list.")

# linear search example in this same context.


def linear_search(contacts, target):
    for index in range(len(contacts)):
        if contacts[index] == target:
            return index
    return -1


target_contact = "Sarah Sunderland"
result = linear_search(contact_names, target_contact)
if result != -1:
    print(f"{target_contact} found at index {result}.")
else:
    print(f"{target_contact} not found in the contact list.")

    # REFLECTION.

# 1.WHY I CHOSE BINARY SEARCH

# I Chose binary search because it is more efficient for large sorted lists.
# Knowing the name I am looking for is not among the first few entries of the alphabet, it would take a long time to find it using linear search.
# It is because the contact is listed in alphabetical order that it becomes sorted data.

# 2.WHETHER LINEAR SEARCH WOULD BE MORE APPROPRIATE OR NOT.

# linear search would require us to go through each contact one by one until we find the desired contact.
# This method would be inefficient as it could take a long time if the contact is towards the end of the list.
# Since Sarah Sunderland is towards the end of the list, it would take a long time to find her using linear search.
# Binary search, on the other hand, would allow us to quickly narrow down our search by repeatedly dividing the list in half.
# Theoretically, it would take 4 comparisons to find Sarah Sunderland using binary search, while it takes 18 comparisons using linear search.
# This proves that binary search is more efficient for this particular search problem.

# 3.IF MY DATA WAS VERY LARGE, WHAT HAPPENS:

# If the data was very large, binary search would still be efficient.
# That is in the case of finding Sarah Sunderland, or a name down the alphabet list.
# However if the contact we are looking for is towards the beginning of the list, linear search might be more efficient.
# For example, if we were looking for "Alice Brown", linear search would find it immediately, while binary search would still require multiple comparisons to find it.

# comparison between the two search algorithms:

# Binary search in this problem was more efficient than linear search because it takes advantage of the sorted nature of the contact list.
# Binary took 4 comparisons to find Sarah Sunderland, while linear search took 18 comparisons.
# Thus in this case binary search was more efficient.
