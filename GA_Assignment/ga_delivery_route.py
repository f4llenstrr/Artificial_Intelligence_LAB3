"""
Genetic Algorithm for Delivery Route Optimisation
Fixed seed: 42
Route starts and ends at depot A; B-G are visited exactly once.
"""

import random

# Distance matrix (kilometres), symmetric
LOCATIONS = ["A", "B", "C", "D", "E", "F", "G"]
DISTANCE = {
    "A": {"A": 0, "B": 4, "C": 8, "D": 6, "E": 7, "F": 9, "G": 5},
    "B": {"A": 4, "B": 0, "C": 5, "D": 7, "E": 3, "F": 8, "G": 6},
    "C": {"A": 8, "B": 5, "C": 0, "D": 4, "E": 6, "F": 3, "G": 7},
    "D": {"A": 6, "B": 7, "C": 4, "D": 0, "E": 5, "F": 6, "G": 8},
    "E": {"A": 7, "B": 3, "C": 6, "D": 5, "E": 0, "F": 4, "G": 6},
    "F": {"A": 9, "B": 8, "C": 3, "D": 6, "E": 4, "F": 0, "G": 5},
    "G": {"A": 5, "B": 6, "C": 7, "D": 8, "E": 6, "F": 5, "G": 0},
}

POPULATION_SIZE = 100
GENERATIONS = 200
MUTATION_RATE = 0.15
ELITE_COUNT = 2
RANDOM_SEED = 42


def route_distance(chromosome):
    """Calculate full route distance, including return to depot A."""
    route = ["A"] + chromosome + ["A"]
    return sum(DISTANCE[route[i]][route[i + 1]] for i in range(len(route) - 1))


def create_chromosome():
    """Create a random permutation of the six delivery locations."""
    route = ["B", "C", "D", "E", "F", "G"]
    random.shuffle(route)
    return route


def tournament_selection(population, tournament_size=4):
    """Choose the shortest route from a random tournament."""
    candidates = random.sample(population, tournament_size)
    return min(candidates, key=route_distance)


def ordered_crossover(parent1, parent2):
    """Order crossover (OX) preserves each location exactly once."""
    size = len(parent1)
    start, end = sorted(random.sample(range(size), 2))
    child = [None] * size
    child[start:end + 1] = parent1[start:end + 1]

    remaining = [gene for gene in parent2 if gene not in child]
    fill_positions = [i for i in range(size) if child[i] is None]
    for position, gene in zip(fill_positions, remaining):
        child[position] = gene
    return child


def swap_mutation(chromosome):
    """Swap two delivery locations; the route remains a valid permutation."""
    mutated = chromosome[:]
    i, j = random.sample(range(len(mutated)), 2)
    mutated[i], mutated[j] = mutated[j], mutated[i]
    return mutated


def run_genetic_algorithm():
    random.seed(RANDOM_SEED)
    population = [create_chromosome() for _ in range(POPULATION_SIZE)]

    for generation in range(GENERATIONS):
        population.sort(key=route_distance)
        next_generation = [route[:] for route in population[:ELITE_COUNT]]

        while len(next_generation) < POPULATION_SIZE:
            parent1 = tournament_selection(population)
            parent2 = tournament_selection(population)
            child = ordered_crossover(parent1, parent2)

            if random.random() < MUTATION_RATE:
                child = swap_mutation(child)

            next_generation.append(child)

        population = next_generation

    population.sort(key=route_distance)
    best = population[0]
    best_route = ["A"] + best + ["A"]
    best_distance = route_distance(best)

    print("GENETIC ALGORITHM — DELIVERY ROUTE OPTIMISATION")
    print(f"Random seed: {RANDOM_SEED}")
    print(f"Population size: {POPULATION_SIZE}")
    print(f"Generations: {GENERATIONS}")
    print(f"Best route: {' -> '.join(best_route)}")
    print(f"Total distance: {best_distance} km")
    print(f"Valid route: {len(best) == 6 and set(best) == set('BCDEFG')}")
    return best_route, best_distance


if __name__ == "__main__":
    run_genetic_algorithm()
