# CSE-Data-Structures-Final-Project

Overview: 
    In this project I wanted to build a planner that optimizes a visit to the British Museum. Over my previous spring break I was lucky enough to go to the British Museum and while there I was encapsulated by the immense size of the place. I thought to myself I could spend a whole week in there and not see everything. So, through this project I wanted to create a route based off 4 factors to make your visit as efficient as it can be so you can see as much as possible. I take inputs from the user on what day, time of day, time planning on spending there, and prioritized exhibits for them. 

Data Structures and Algorithms: 
    For this project, I decided to use an adjacency list to represent the museum because each room is only connected to a limited number of other rooms. This allowed me to efficiently store the connections and walking times between rooms without wasting memory on nonexistent connections. I also implemented my own MinHeap, which was used as a priority queue in Dijkstra's algorithm. Additionally, I was able to achieve MaxHeap behavior by using negative priorities, allowing me to prioritize exhibits with higher utility values without having to implement a separate MaxHeap. My implementation of Dijkstra's algorithm has an expected time complexity of O((V + E) log V) using a binary heap, where V represents the number of vertices and E represents the number of edges.

Bootstrap:
    I wanted to compare the efficiency of my own Graph and Dijkstra implementations to those of the NetworkX library in Python. I compared their performance by measuring the execution time of Dijkstra's algorithm on weighted graphs with an increasing number of nodes. My implementation utilized an adjacency list to represent the graph and a custom MinHeap as a priority queue to efficiently retrieve the node with the smallest tentative distance. I then used Matplotlib to visualize the execution times of both implementations and observe how their performance changed as the size of the graph increased. 

Outside Research: 
    Had to research and read about NetworkX because it was recommended by the Gemini notebook as a good comparison to use for the bootstrap portion. The website I used to become accustomed to the library was https://networkx.org/documentation/stable/tutorial.html. 

Coding:
    I separated my code into multiple Python files, including graph.py, minHeap.py, dijkstra.py, planner.py, and benchmark.py. This allowed me to work on individual components without having to modify the entire program. It also made debugging and testing significantly easier because I could create individual unit test files for each component and verify that they worked correctly before combining them into the final museum tour planner.
    
Use of AI:
    I used AI throughout this project to help with initial project planning, brainstorming ideas, and determining how the different data structures and algorithms could work together. AI helped me explore the use of NetworkX as a comparison for my bootstrap and develop the structure of the museum tour planner. I also used AI to help generate the simulated museum dataset, work through the nearest-neighbor routing logic, and identify potential issues in my code. Additionally, AI helped me develop and organize my unit tests, configure my testing environment in VS Code, and troubleshoot issues with running Python commands in Windows PowerShell.

