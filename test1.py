from collections import deque

def solve_8_puzzle(start_state, goal_state):
    # The queue stores tuples of: (current_board_state, path_taken)
    queue = deque([(start_state, [])])
    
    # A set to keep track of visited boards to prevent infinite loops
    visited = set()
    visited.add(tuple(start_state))

    # Directions: Up, Down, Left, Right (represented by index changes in a 1D array)
    moves = {
        'Up': -3, 'Down': 3, 'Left': -1, 'Right': 1
    }

    while queue:
        current_state, path = queue.popleft()

        # If sorted, return the sequence of moves
        if current_state == goal_state:
            return path 

        zero_index = current_state.index(0) # Find the empty tile

        for move_name, move_value in moves.items():
            new_index = zero_index + move_value

            # Check boundaries to prevent invalid moves (e.g., moving Left from the left edge)
            if 0 <= new_index < 9:
                if move_name == 'Left' and zero_index % 3 == 0: continue
                if move_name == 'Right' and zero_index % 3 == 2: continue

                # Swap to create the new board state
                new_state = list(current_state)
                new_state[zero_index], new_state[new_index] = new_state[new_index], new_state[zero_index]

                # Only explore if we haven't seen this exact board before
                if tuple(new_state) not in visited:
                    visited.add(tuple(new_state))
                    queue.append((new_state, path + [move_name]))

    return "No solution found"