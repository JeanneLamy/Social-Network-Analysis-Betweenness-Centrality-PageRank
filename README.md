Social Network Analysis: Centrality Algorithms
Overview

This project analyses a large social network graph to identify the most important and influential nodes using two centrality measures:

Betweenness Centrality – identifies nodes that frequently lie on shortest paths between other nodes.
PageRank – identifies nodes that are influential based on incoming connections from other important nodes.

The project involved implementing both algorithms from scratch and comparing the results with NetworkX implementations.

Algorithms
Betweenness Centrality

Betweenness Centrality was implemented using Brandes' algorithm. For each source node, the algorithm:

Performs a breadth-first search to find shortest paths.
Tracks distances and the number of shortest paths.
Records predecessor nodes.
Back-propagates dependencies through the graph.
Calculates the centrality score for each node.
PageRank

PageRank was implemented using an iterative approach. Each node initially receives an equal score, which is then repeatedly updated based on:

Incoming connections
The PageRank of neighbouring nodes
The number of outgoing edges
The damping factor
Random teleportation

Special consideration was given to nodes with no outgoing edges.

Results

The top 10 nodes identified by Betweenness Centrality were:

107, 1684, 3437, 1912, 1085, 0, 698, 567, 58, 428

The top 10 nodes identified by PageRank were:

3437, 107, 1684, 0, 1912, 348, 686, 3980, 414, 483

The different rankings demonstrate that the two measures capture different aspects of node importance. Betweenness focuses on a node's role in connecting different parts of a network, while PageRank focuses on influence through incoming connections.

Technologies
Python
NetworkX
Graph Algorithms
Breadth-First Search
PageRank
Betweenness Centrality
Network Analysis
Validation

The custom implementations were compared against NetworkX's centrality functions to verify the results and identify implementation issues. This helped validate the algorithms and improve the handling of edge cases such as nodes with no outgoing edges.
