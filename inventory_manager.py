def duplicate_zeros(inventory: list[int]) -> None:
    """
    Modifies inventory in-place. Zeros are duplicated, 
    shifting other elements to the right.
    """
    n = len(inventory)
    zero_count = 0
    last_index = n - 1

    # Pass 1: Find the boundary of elements that will stay in the array
    i = 0
    while i <= last_index - zero_count:
        if inventory[i] == 0:
            # Special case: If a zero is at the very edge, it can't be duplicated
            if i == last_index - zero_count:
                inventory[last_index] = 0
                last_index -= 1
                break
            zero_count += 1
        i += 1

    # Pass 2: Iterate backwards from the 'cutoff' point to shift elements
    read_idx = last_index - zero_count
    
    for j in range(read_idx, -1, -1):
        if inventory[j] == 0:
            # Shift the current zero to its new positions
            inventory[j + zero_count] = 0
            zero_count -= 1
            inventory[j + zero_count] = 0
        else:
            # Shift the non-zero element to its new position
            inventory[j + zero_count] = inventory[j]

if __name__ == "__main__":
    # Test Case 1: Multiple zeros
    inv1 = [4, 0, 1, 3, 0, 2, 5, 0]
    duplicate_zeros(inv1)
    print(f"Inventory 1 (Restocked): {inv1}") 
    # Output: [4, 0, 0, 1, 3, 0, 0, 2]

    # Test Case 2: No zeros
    inv2 = [3, 2, 1]
    duplicate_zeros(inv2)
    print(f"Inventory 2 (No change): {inv2}")
    # Output: [3, 2, 1]