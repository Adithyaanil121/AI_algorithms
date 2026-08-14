def objective_function(x):
    return -(x - 5) ** 2 + 25


def hill_climbing():
    current = int(input("Enter initial state: "))
    step = int(input("Enter step size: "))

    iteration = 1

    while True:
        current_value = objective_function(current)

        print("\n-----------------------------")
        print("Iteration:", iteration)
        print("Current state:", current)
        print("Current value:", current_value)

        # Generate neighbouring states
        neighbours = [current - step, current + step]

        print("Neighbours:", neighbours)

        # Find the best neighbour
        best_neighbour = neighbours[0]

        for neighbour in neighbours:
            if objective_function(neighbour) > objective_function(best_neighbour):
                best_neighbour = neighbour

        best_value = objective_function(best_neighbour)

        print("Best neighbour:", best_neighbour)
        print("Neighbour value:", best_value)

        # Compare neighbour with current state
        if best_value > current_value:
            print("Better neighbour found.")
            print("Moving to:", best_neighbour)

            current = best_neighbour
            iteration += 1

        else:
            print("No better neighbour found.")
            print("Stopping...")

            break

    print("\n=============================")
    print("Solution found:", current)
    print("Objective value:", objective_function(current))


hill_climbing()