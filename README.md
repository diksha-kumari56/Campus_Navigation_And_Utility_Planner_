📘 Campus Navigation and Utility Planner
Implementation of Trees and Graph Algorithms in Python

Course: ENCS205 – Data Structures
Assignment 03 – Trees and Graphs
Programme: B.Tech CSE 
Session: 2025–26

📌 Overview

This project implements a Campus Navigation and Utility Planner using core tree and graph data structures.
It models campus buildings, supports fast searching using BST and AVL Trees, builds a graph of paths between buildings, and performs navigation and utility planning using shortest path and minimum spanning tree algorithms.

This assignment demonstrates the practical use of:

* Binary Search Trees (BST)

* AVL Trees (self-balancing)

* Graphs (Adjacency List + Matrix)

* BFS & DFS

* Dijkstra’s Shortest Path

* Kruskal’s Minimum Spanning Tree

* Expression Trees (Energy Bill Calculation)

🏢 Building Dataset

The system uses 8 campus buildings, each with:

* BuildingID

* BuildingName

* LocationDetails

Example buildings:

201 – Block A – Science Dept  
202 – Block B – Humanities Dept  
203 – Sports Complex – Indoor Games  
204 – Canteen – Food Court  
205 – Auditorium – Events Hall  
206 – Lab Block – Computer Labs  
207 – Library – Main Library  
208 – Admin – Admin Office

🧩 Features Implemented
✅ 1. Binary Search Tree (BST)

* Insert building data

* Search building by ID

* Inorder / Preorder / Postorder traversals

* Computes height

✅ 2. AVL Tree

* Balanced version of BST

* Supports all BST operations

* Performs and logs rotations:

* LL

* RR

* LR

* RL

* Height compared with BST

✅ 3. Campus Graph

Graph representations:

* Adjacency List

* Adjacency Matrix

Graph operations:

* Breadth First Search (BFS)

* Depth First Search (DFS)

* Dijkstra Shortest Path

* Kruskal Minimum Spanning Tree (MST)

✅ 4. Expression Tree

* Converts infix → postfix → tree

* Evaluates energy bill expression

📊 Sample Outputs (Shown by Program)

BST Height: e.g., 4

AVL Height: e.g., 3

BFS(201): [201, 202, 203, 204, 206, 205, 207, 208]

Shortest path 201 → 208: with distance

MST Cost: total weight

Energy Bill: e.g., 95.5

(Exact values depend on implementation and input order.)

📁 Project Structure
├── Campus_Navigation_And_Utility_Planner_.py   # Main program
├── README.md                         # Documentation

🎯 Learning Outcomes

Through this project, the following concepts are demonstrated:

* Efficient data searching using BST & AVL

* Real-world navigation using graph algorithms

* Shortest path optimization (Dijkstra)
