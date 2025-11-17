import math
import heapq
from collections import deque, defaultdict

class Building:
    def __init__(self, bid, name, location):
        self.bid = bid
        self.name = name
        self.location = location
    def __repr__(self):
        return f"{self.bid}-{self.name}"

class BSTNode:
    def __init__(self, b):
        self.b = b
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, b):
        def _insert(n):
            if not n: return BSTNode(b)
            if b.bid < n.b.bid: n.left = _insert(n.left)
            else: n.right = _insert(n.right)
            return n
        self.root = _insert(self.root)

    def inorder(self):
        out = []
        def _in(n):
            if not n: return
            _in(n.left); out.append(n.b); _in(n.right)
        _in(self.root); return out

    def preorder(self):
        out = []
        def _pre(n):
            if not n: return
            out.append(n.b); _pre(n.left); _pre(n.right)
        _pre(self.root); return out

    def postorder(self):
        out=[]
        def _post(n):
            if not n:return
            _post(n.left); _post(n.right); out.append(n.b)
        _post(self.root); return out

    def height(self):
        def h(n):
            return 0 if not n else 1+max(h(n.left), h(n.right))
        return h(self.root)

class AVLNode:
    def __init__(self, b):
        self.b = b
        self.left = None
        self.right = None
        self.h = 1

class AVL:
    def __init__(self):
        self.root = None
        self.log = []

    def insert(self, b):
        def height(n): return n.h if n else 0
        def rotR(y):
            x=y.left; y.left=x.right; x.right=y
            y.h=1+max(height(y.left), height(y.right))
            x.h=1+max(height(x.left), height(x.right))
            return x
        def rotL(x):
            y=x.right; x.right=y.left; y.left=x
            x.h=1+max(height(x.left), height(x.right))
            y.h=1+max(height(y.left), height(y.right))
            return y

        def _insert(n):
            if not n: return AVLNode(b)
            if b.bid < n.b.bid: n.left=_insert(n.left)
            else: n.right=_insert(n.right)

            n.h = 1 + max(height(n.left), height(n.right))
            bf = height(n.left)-height(n.right)

            if bf>1 and b.bid<n.left.b.bid:
                self.log.append("LL at "+str(n.b.bid))
                return rotR(n)
            if bf<-1 and b.bid>n.right.b.bid:
                self.log.append("RR at "+str(n.b.bid))
                return rotL(n)
            if bf>1 and b.bid>n.left.b.bid:
                self.log.append("LR at "+str(n.b.bid))
                n.left = rotL(n.left)
                return rotR(n)
            if bf<-1 and b.bid<n.right.b.bid:
                self.log.append("RL at "+str(n.b.bid))
                n.right = rotR(n.right)
                return rotL(n)
            return n

        self.root = _insert(self.root)

    def inorder(self):
        out=[]
        def _in(n):
            if not n:return
            _in(n.left); out.append(n.b); _in(n.right)
        _in(self.root); return out

    def height(self):
        return self.root.h if self.root else 0

class Graph:
    def __init__(self):
        self.nodes = {}
        self.adj = defaultdict(list)

    def add_building(self, b):
        self.nodes[b.bid]=b

    def add_edge(self, a, b, w):
        self.adj[a].append((b,w))
        self.adj[b].append((a,w))

    def adjacency_matrix(self):
        keys=sorted(self.nodes)
        n=len(keys)
        mat=[[math.inf]*n for _ in range(n)]
        for i in range(n): mat[i][i]=0
        idx={k:i for i,k in enumerate(keys)}
        for u in keys:
            for v,w in self.adj[u]:
                mat[idx[u]][idx[v]]=w
        return keys,mat

    def bfs(self, start):
        vis=set([start]); q=deque([start]); out=[]
        while q:
            u=q.popleft(); out.append(u)
            for v,_ in sorted(self.adj[u]):
                if v not in vis:
                    vis.add(v); q.append(v)
        return out

    def dfs(self, start):
        vis=set(); out=[]
        def _dfs(u):
            vis.add(u); out.append(u)
            for v,_ in sorted(self.adj[u]):
                if v not in vis: _dfs(v)
        _dfs(start); return out

    def dijkstra(self, s):
        dist={i:math.inf for i in self.nodes}; dist[s]=0
        prev={i:None for i in self.nodes}
        pq=[(0,s)]
        while pq:
            d,u=heapq.heappop(pq)
            if d>dist[u]: continue
            for v,w in self.adj[u]:
                if d+w<dist[v]:
                    dist[v]=d+w; prev[v]=u
                    heapq.heappush(pq,(dist[v],v))
        return dist,prev

    def shortest_path(self,s,t):
        dist,prev=self.dijkstra(s)
        if dist[t]==math.inf: return None, math.inf
        path=[]; cur=t
        while cur: path.append(cur); cur=prev[cur]
        return path[::-1], dist[t]

    def kruskal(self):
        edges=[]
        for u in self.adj:
            for v,w in self.adj[u]:
                if u<v: edges.append((w,u,v))
        edges.sort()

        parent={i:i for i in self.nodes}
        def find(x):
            while parent[x]!=x:
                parent[x]=parent[parent[x]]
                x=parent[x]
            return x
        def union(a,b):
            pa,pb=find(a),find(b)
            if pa==pb: return False
            parent[pb]=pa; return True

        mst=[]; cost=0
        for w,u,v in edges:
            if union(u,v):
                mst.append((u,v,w))
                cost+=w
        return mst,cost

class ExprNode:
    def __init__(self,val,left=None,right=None):
        self.val=val; self.left=left; self.right=right
    def eval(self):
        if not self.left: return float(self.val)
        a,b=self.left.eval(), self.right.eval()
        return {"+" : a+b, "-" : a-b, "*" : a*b, "/" : a/b, "^" : a**b}[self.val]
    def __repr__(self):
        return str(self.val)

def infix_to_postfix(exp):
    prec={'+':1,'-':1,'*':2,'/':2,'^':3}
    s=exp.replace(" ","")
    out=[]; st=[]
    i=0
    while i<len(s):
        if s[i].isdigit() or s[i]==".":
            j=i
            while j<len(s) and (s[j].isdigit() or s[j]=="."): j+=1
            out.append(s[i:j]); i=j; continue
        if s[i] in prec:
            while st and st[-1] in prec and prec[st[-1]]>=prec[s[i]]:
                out.append(st.pop())
            st.append(s[i])
        elif s[i]=="(":
            st.append("(")
        elif s[i]==")":
            while st[-1]!="(":
                out.append(st.pop())
            st.pop()
        i+=1
    while st: out.append(st.pop())
    return out

def postfix_to_tree(p):
    st=[]
    for t in p:
        if t.replace(".","",1).isdigit(): st.append(ExprNode(t))
        else:
            r=st.pop(); l=st.pop()
            st.append(ExprNode(t,l,r))
    return st[0]

buildings=[
    Building(201,"A","Science"),
    Building(202,"B","Humanities"),
    Building(203,"Sports","Games"),
    Building(204,"Canteen","Food"),
    Building(205,"Aud","Events"),
    Building(206,"Lab","Computers"),
    Building(207,"Lib","Library"),
    Building(208,"Admin","Office")
]

bst=BST(); avl=AVL()
order=[205,203,201,206,204,202,207,208]
for o in order:
    b=next(x for x in buildings if x.bid==o)
    bst.insert(b); avl.insert(b)

g=Graph()
for b in buildings: g.add_building(b)

edges=[
    (201,202,120),(201,203,200),(202,204,150),
    (203,204,80),(203,205,220),(204,206,100),
    (205,207,300),(206,207,140),(206,208,210),
    (207,208,60),(202,206,250)
]
for a,b,w in edges: g.add_edge(a,b,w)

print("BST inorder:", bst.inorder())
print("AVL inorder:", avl.inorder())
print("AVL rotations:", avl.log)
print("Heights: BST=",bst.height()," AVL=",avl.height())

keys,mat=g.adjacency_matrix()
print("Adj Matrix:",keys)
for r in mat: print(r)

print("BFS:", g.bfs(201))
print("DFS:", g.dfs(201))

path,dist=g.shortest_path(201,208)
print("Shortest 201→208:", path, dist)

mst,cost=g.kruskal()
print("MST:", mst, "Cost:", cost)

expr="50+(350*0.08)+(350*0.05)"
p=infix_to_postfix(expr)
tree=postfix_to_tree(p)
print("Energy Bill =", tree.eval())
