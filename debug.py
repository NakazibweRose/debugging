def clean_database(record_ids):
    # Requirement: Remove all odd numbers from the list
    for record_id in record_ids:
        if record_id % 2 != 0:
            record_ids.remove(record_id) 

    return record_ids


# Test Case
data = [1, 3, 4, 6, 7, 9, 10]
cleaned = clean_database(data)

print(f"Final List: {cleaned}")
# EXPECTED: [4, 6, 10]
# ACTUAL:   [3, 4, 6, 9, 10]



#Solution task 1
#refer to screenshot


#task 2
#observation 
##    The first skipped value occurs right after removing the number 1.
#    Starting with the list:
#       [1, 3, 4, 6, 7, 9, 10]
#    The loop removes 1, and the list updates to:
#       [3, 4, 6, 7, 9, 10]
#    However, the loop then moves forward to the next index,
#    causing it to skip over 3.
#    As a result, 3 is the first value that should have been removed but was missed.

#why?
#    The first skipped value occurs right after removing the number 1.
#    Starting with the list:
#       [1, 3, 4, 6, 7, 9, 10]
#    The loop removes 1, and the list updates to:
#       [3, 4, 6, 7, 9, 10]
#    However, the loop then moves forward to the next index,
#    causing it to skip over 3.
#    As a result, 3 is the first value that should have been removed but was missed.


#The fix
#fix 1
def clean_database_inplace(record_ids):
    #i have modified the function for the list to start itarating backwards
    for i in range(len(record_ids) - 1, -1, -1):
        if record_ids[i] % 2 != 0:
            record_ids.pop(i)
    return record_ids


# --- TEST CASE ---
data = [1, 3, 4, 6, 7, 9, 10]
cleaned = clean_database_inplace(data)

print(f"Final List: {cleaned}")
# EXPECTED: [4, 6, 10]
# ACTUAL:   [4, 6, 10]

#fix 2
def clean_database(record_ids):
    # Requirement: Remove all odd numbers from the list
    for record_id in record_ids:
        if record_id % 2 != 0:
            record_ids.remove(record_id) 

#this line creates a new list that includes only even numbers from the original list without modifying the original list during iteration

    return [record_id for record_id in record_ids if record_id % 2 == 0]  


# Test Case
data = [1, 3, 4, 6, 7, 9, 10]
cleaned = clean_database(data)

print(f"Final List: {cleaned}")
# EXPECTED: [4, 6, 10]
# ACTUAL:   [4, 6, 10]







