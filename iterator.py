# --- 1. Basic Iterator Example ---
print("--- 1. Basic Iterator Example ---")
num = [1, 2, 3, 4, 5]

# Get an iterator object from the iterable (the list)
itr = iter(num)

# Manually calling next() to get elements one by one.
# Note: next(itr) is the standard way to call itr.__next__()
print(next(itr)) 
print(next(itr))
print(next(itr))
print(next(itr))
print(next(itr))
# If we call next(itr) again here, it will raise a StopIteration error!

# --- 2. Handling StopIteration gracefully ---
print("\n--- 2. Handling StopIteration gracefully ---")
# Let's create a new iterator
itr2 = iter([10, 20])

while True:
    try:
        # Keep getting the next element
        item = next(itr2)
        print("Got:", item)
    except StopIteration:
        # Break out of the loop when there are no more items left
        print("The iterator is empty! Reached StopIteration.")
        break

