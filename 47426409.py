import networkx as nx
import numpy as np

edgelist = nx.read_edgelist('3. data.txt', nodetype=int)
G = nx.Graph(edgelist)
adj_list = nx.to_dict_of_lists(G)


# using Brandes' algorithm, tutorial code and online references
def betweenness_centrality(adj_list):
    
    # Dictionary for betweenness 
    betweenness = {node: 0 for node in adj_list}  
    
    # Iterate over all nodes, treating each as a source
    for s in adj_list:
        Predecessors = {} # Predecessors
        visited = [] # List of visited nodes in order 
        Distance = {} # Distance from source to v 
        num_shortpaths = {} # Number of shortest paths from source to v 
        for v in adj_list:
            Predecessors[v] = []  
        for v in adj_list: 
            num_shortpaths[v] = 0    
        num_shortpaths[s] = 1.0  # One path to itself but distance of zero
        Distance[s] = 0  
        Queue = [s]   
        
        while Queue:  
            v = Queue.pop(0)  
            visited.append(v)  
            
            # Neighbours of v 
            for w in adj_list[v]:
                if w not in Distance:
                    Distance[w] = Distance[v] + 1
                    Queue.append(w)
                # Shortest path found via v 
                if Distance[w] == Distance[v] + 1:  
                    num_shortpaths[w] = num_shortpaths[w] + num_shortpaths[v]   
                    Predecessors[w].append(v)  
    
        # Backprapogation of dependencies 
        contribution = {} # How many shortest paths go through v
        for v in adj_list:
            contribution[v] = 0
        # Reverse order of visited nodes
        while visited:
            w = visited.pop()
            # Going backwards we can compute how much each node contributes to the betweenness of its predecessors
            # Including +1 as the node itself 
            for v in Predecessors[w]:
                contribution[v] = contribution[v] + (num_shortpaths[v] / num_shortpaths[w]) * (1 + contribution[w])
            # Not including the source node 
            if w != s:
                betweenness[w] = betweenness[w] + contribution[w]

    # Return top 10 nodes with the highest betwenness centrality scores
    top_n_keys = sorted(betweenness, key=betweenness.get, reverse=True)[:10]
    return top_n_keys  



# Using Memgraph's Guide for NetworkX library, lecture slides and tutorial code 
def pagerank_centrality(graph, alpha, beta):
    n = len(graph)
    nodes = list(graph.keys())
    prev_PR = {}
    PR = {}
    # Initialize PageRank values to 1/n for each node
    for node in nodes:
        prev_PR[node] = 1/n

    change = 1
    # Compute PageRank until convergence
    while change > 1e-6:
        for node in nodes:
            PR[node] = beta / n
        # Update PageRank values based on the contributtions from neighboring nodes
        for Q in nodes:
            out_degree = len(graph[Q])

            # Avoid division by zero for nodes with no outgoing edges
            if out_degree == 0:
                for i in nodes:
                    PR[i] += alpha * prev_PR[Q] / n
            else:
                for i in graph[Q]:
                    PR[i] += alpha * prev_PR[Q] / out_degree
        # Calculate the change in PageRank values to check for convergence
        change = sum(abs(PR[v] - prev_PR[v]) for v in nodes)
        # Update previous PageRank values for the next iteration
        prev_PR = PR.copy() 

    # Return top 10 nodes with the highest PageRank centrality scores
    return sorted(prev_PR, key=prev_PR.get, reverse=True)[:10]



if __name__ == "__main__":
    betweenesstop10 = betweenness_centrality(adj_list)
    pageranktop10 = pagerank_centrality(adj_list, 0.85, 0.15)

    betweness = ""
    pagerank = ""
    for node in betweenesstop10:
        betweness = betweness + str(node) + " "
    for node in pageranktop10:
        pagerank = pagerank + str(node) + " "

    with open("47426409.txt", "w") as file:
        file.write(betweness + "\n")
        file.write(pagerank + "\n")