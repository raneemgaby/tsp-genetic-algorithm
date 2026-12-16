import math
import random
import matplotlib.pyplot as plt

#Read city data from file
def readFile():
    cities={}
    reading=False
    with open("berlin52.tsp", "r") as file:
        for line in file:
            line=line.strip()
            if line == "NODE_COORD_SECTION":
                reading=True
                continue
            if line == "EOF":
                break
            if reading and line:
                name,x,y=line.split()
                cities[int(name)]=(float(x),float(y))
    return cities

#Generate initial population(100 random routes)
def initialize_population(cities_dict):
    cities_names=list(cities_dict.keys())
    population=[]
    for i in range(100):
        solutionSet=random.sample(cities_names,len(cities_names))
        population.append(solutionSet)
    return population

#Calculate total distance of a route & find best solution
def bestSolution(solutions_sets,cities_dict):
    best_solution=None
    min_distance=float('inf')
    for solution in solutions_sets:
        total_distance=0.0
        for i in range(len(solution)):
            city1=solution[i]
            city2=solution[(i+1)%len(solution)]
            sol1=cities_dict[city1]
            sol2=cities_dict[city2]
            dist=math.sqrt((sol2[0]-sol1[0])**2+(sol2[1]-sol1[1])**2)
            total_distance+=dist
        if total_distance<min_distance:
            min_distance=total_distance
            best_solution=solution
    return best_solution,min_distance

#Rank-based selection 50%
def rank_selection(scored_population):
    values=len(scored_population)
    ranks=list(range(values,0,-1))
    total_rank=sum(ranks)
    pick=random.uniform(0,total_rank)
    current=0
    for i in range(values):
        current+=ranks[i]
        if current>=pick:
            return scored_population[i][0]
    return scored_population[0][0]

#Roulette wheel selection 50%
def rouletteWheel_selection(scored_population):
    total_fitness=sum(1.0/dist for _,dist in scored_population)
    pick=random.uniform(0,total_fitness)
    current=0
    for solution,dist in scored_population:
        fitness=1.0/dist
        current+=fitness
        if current>=pick:
            return solution
    return scored_population[0][0]

#crossover
def crossOver(parent1, parent2):
    length = len(parent1)
    chromosome = [None] * length
    visited_indices = []
    curr = 0
    start_item = parent1[0]
    while True:
        visited_indices.append(curr)
        val_in_p2 = parent1[curr]
        curr = parent2.index(val_in_p2)
        if parent1[curr] == start_item:
            break
    for index in visited_indices:
        chromosome[index] = parent1[index]
    for i in range(length):
        if chromosome[i] is None:
            chromosome[i] = parent2[i]
    return chromosome

#Insert mutation
def insertMutation(solution):
    new_solution=list(solution)
    idx1=random.randint(0, len(new_solution) - 1)
    idx2=random.randint(0, len(new_solution) - 1)
    city=new_solution.pop(idx1)
    new_solution.insert(idx2, city)
    return new_solution

#Random slide mutation
def randomMutation(solution):
    new_solution=list(solution)
    idx1=random.randint(0, len(new_solution) - 1)
    slide_offset=random.choice([-2, -1, 1, 2])
    idx2=(idx1 + slide_offset) % len(new_solution)
    city=new_solution.pop(idx1)
    new_solution.insert(idx2, city)
    return new_solution

#2-opt optimization
def twoOpt(solution,cities):
    best=solution.copy()
    improved=True
    while improved :
        improved=False
        for i in range(len(best)-1):
            for j in range(i+2,len(best)):
                if i==0 and j==len(best)-1:
                    continue
                a=cities[best[i-1]]
                b=cities[best[i]]
                c=cities[best[j]]
                d=cities[best[(j+1)%len(best)]]
                old_dist=math.dist(a,b)+math.dist(c,d)
                new_dist=math.dist(a,c)+math.dist(b,d)
                if new_dist<old_dist-0.000001:
                    best[i:j+1]=best[i:j+1][::-1]
                    improved=True
    return best

#Visualize the route improvement across generations
def plot_progress(route,c_dict,generation,distance):
    fig=plt.figure(1)
    ax=fig.gca()
    xs=[c_dict[c][0] for c in route]
    ys=[c_dict[c][1] for c in route]
    xs.append(xs[0])
    ys.append(ys[0])
    if not ax.lines:
        ax.plot(xs,ys,marker='o',color='blue')
        ax.set_xlabel("X")
        ax.set_ylabel("Y")
        ax.grid(True)
        ax.invert_yaxis()
    else:
        ax.lines[0].set_data(xs,ys)
    ax.set_title(f"Iteration {generation} - Distance: {distance:.2f}")
    fig.canvas.draw()
    fig.canvas.flush_events()
    plt.pause(1)

#Display the convergence of the genetic algorithm
def plot_results(distances):
    plt.figure(figsize=(8,5))
    plt.plot(range(1, len(distances)+1), distances, color='red',marker="o", linewidth=2 )
    plt.plot([len(distances), len(distances)+1], [distances[-1], distances[-1]], color='red', linewidth=2)
    plt.title("Convergence Graph")
    plt.xlabel("Iteration")
    plt.ylabel("Best Distance")
    plt.grid(True)
    plt.show()


#generatioanl loop & and terminational criteria
if __name__=="__main__":
    cities=readFile()
    population=initialize_population(cities)
    best_solution=None
    best_distance=float('inf')
    count=0

    max_generations=100

    #keep track of distances for the matplotlib graph
    distances=[]
    plt.ion()
    plt.figure(1, figsize=(8, 5))
    plt.show(block=False)

    #Main generation loop
    for generation in range(1,max_generations+1):
        current_solution,current_dist=bestSolution(population, cities)
        if current_dist<best_distance:
            best_distance=current_dist
            best_solution=current_solution
            count=0
        else:
            count+=1
        print(f"\nIteration {generation}:")

        #Score and display every solution
        scoredPop=[]
        for i, sol in enumerate(population, start=1):
            dist=bestSolution([sol],cities)[1]
            fitness=1.0/dist
            scoredPop.append((sol,dist))
            print(f"sol{i}: {sol} fitness: {fitness:.10f}")
        print(f"Best Distance = {best_distance:.2f}")

        unique=len(set(tuple(sol) for sol in population))
        repeated=len(population)-unique
        print(f"Unique chromosomes: {unique}")
        print(f"Repeated chromosomes: {repeated}")

        #Score and sort population for selection
        scoredPop.sort(key=lambda x: x[1])

        #Separate the best from the remaining 99 solutions
        remainingPop=scoredPop[1:]

        #Save distance for plotting
        distances.append(best_distance)

        #Update animated graph
        display_route,display_distance=bestSolution(population[1:],cities)
        plot_progress(display_route,cities,generation,display_distance)

        #Termination if no change for 5 consecutive iterations
        if count>=5:
            print("\nTermination reached: Best solution hasn't changed for 5 consecutive iterations.")
            break
        if generation == max_generations:
            break

        #Parent Selection -> 50% Rank & 50% Roulette
        mating=[]
        for _ in range(50):
            mating.append(rank_selection(remainingPop))
        for _ in range(49):
            mating.append(rouletteWheel_selection(remainingPop))
        random.shuffle(mating)

        #Build the next generation via crossover & mutation
        next_population=[best_solution] #Carry over the elite solution
        for i in range(0, len(mating) - 1, 2):
            p1=mating[i]
            p2=mating[i+1]
            chromosome=crossOver(p1,p2)
            if random.random()<0.5:
                chromosome=insertMutation(chromosome)
            else:
                chromosome=randomMutation(chromosome)
            next_population.append(chromosome)

        #Complete the population with 100 solutions
        while len(next_population)<100:
            p1=random.choice(mating)
            p2=random.choice(mating)
            chromosome=crossOver(p1,p2)
            if random.random()<0.5:
                chromosome=insertMutation(chromosome)
            else:
                chromosome=randomMutation(chromosome)
            next_population.append(chromosome)

        #Applying the 2-Opt to only %10 of each generation
        twoOpt_pop=random.sample( range(1,len(next_population)), int(len(next_population)*0.10))
        for i in twoOpt_pop:
            next_population[i]=twoOpt(next_population[i],cities)
        population=next_population

    print(f"Best Distance = {best_distance:.2f}")
    print("\n---FINAL OPTIMIZED RESULT---")
    print(f"Best Route: {best_solution}")
    print(f"Final shortest Distance: {best_distance:.2f}")
    plot_progress(best_solution,cities,generation,best_distance)
    plt.ioff()
    plot_results(distances)
