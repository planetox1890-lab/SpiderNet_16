def solve_easy(initial_values, targets):
    # Initialize 48 slots with starting values, rest as 0
    slots = list(initial_values) + [0] * (48 - len(initial_values))
    instructions = []

    def do_op(op, a, b, dest):
        if op == '+': slots[dest] = slots[a] + slots[b]
        elif op == '-': slots[dest] = slots[a] - slots[b]
        elif op == '*': slots[dest] = slots[a] * slots[b]
        instructions.append((op, a, b, dest))
        return slots[dest]

    # Step 1: Make sure we have the number 1 in slot 0 (assuming initial_values has 1, or x/x)
    if 1 not in slots:
        slots[0] = slots[0] // slots[0]
        instructions.append(('/', 0, 0, 0))
    else:
        one_idx = slots.index(1)
        if one_idx != 0:
            slots[0], slots[one_idx] = slots[one_idx], slots[0]

    # Step 2: Build powers of 2 (1, 2, 4, 8, 16...) in slots 0 to 35
    # This easily covers numbers up to 68 billion!
    max_target = max(targets)
    power_slots = {1: 0}
    curr_slot = 0
    while slots[curr_slot] * 2 <= max_target and curr_slot < 35:
        next_val = do_op('+', curr_slot, curr_slot, curr_slot + 1)
        curr_slot += 1
        power_slots[next_val] = curr_slot

    # Step 3: Build each target using binary addition in scratch slot 47
    for t in sorted(targets):
        if t in slots:
            continue
        
        scratch = 47
        first_bit = True
        
        # Break target into powers of 2 (e.g., 13 = 8 + 4 + 1)
        for p_val in sorted(power_slots.keys(), reverse=True):
            if t >= p_val:
                t -= p_val
                p_slot = power_slots[p_val]
                if first_bit:
                    # Copy first power into scratch slot (p_val + 0)
                    zero_slot = slots.index(0)
                    do_op('+', p_slot, zero_slot, scratch)
                    first_bit = False
                else:
                    # Add remaining powers to scratch slot
                    do_op('+', scratch, p_slot, scratch)

    return instructions, slots

# --- Run Example ---
initial = [1, 2]
targets = [42, 125, 999]

steps, final_slots = solve_easy(initial, targets)

print(f"Solved in {len(steps)} instructions!")
for i, (op, a, b, dest) in enumerate(steps, 1):
    print(f"Step {i:2d}: slot[{dest}] = slot[{a}] {op} slot[{b}]")
