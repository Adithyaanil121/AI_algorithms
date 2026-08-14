def objective_function(x):
    return -(x - 5) ** 2 + 25


def steepest_ascent():
    current = int(input("Enter initial state: "))

    while True:
        # Step 2: Calculate value of current state
        current_value = objective_function(current)

        print("\nCurrent state:", current)
        print("Current value:", current_value)

        # Step 3: Generate all neighbouring states
        neighbours = [current - 1, current + 1]

        print("Neighbours:", neighbours)

        # Step 4: Calculate value of each neighbour
        values = []

        for neighbour in neighbours:
            value = objective_function(neighbour)
            values.append(value)
            print("Value of", neighbour, "=", value)

        # Step 5: Find the best neighbour
        best_index = values.index(max(values))
        best_neighbour = neighbours[best_index]
        best_value = values[best_index]

        print("Best neighbour:", best_neighbour)
        print("Best value:", best_value)

        # Step 6: Compare best neighbour with current
        if best_value > current_value:
            print("Moving to:", best_neighbour)
            current = best_neighbour

        else:
            # Step 8: Stop
            print("No neighbour is better than the current state.")
            break

    print("\nFinal solution:", current)
    print("Final value:", objective_function(current))


steepest_ascent()