import csv, heapq
from pathlib import Path
DATA_FILE=Path(__file__).resolve().parent/"data"/"locations.csv"

def load_graph():
    graph={}
    with DATA_FILE.open("r",newline="",encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            a=row["from"].strip(); b=row["to"].strip(); w=float(row["distance"])
            if w<0: raise ValueError("Dijkstra requires non-negative weights.")
            graph.setdefault(a,[]).append((b,w)); graph.setdefault(b,[]).append((a,w))
    return graph

def dijkstra(graph,start):
    if start not in graph: raise ValueError(f"Unknown location: {start}")
    dist={node:float("inf") for node in graph}; prev={node:None for node in graph}
    dist[start]=0; queue=[(0,start)]
    while queue:
        current,node=heapq.heappop(queue)
        if current>dist[node]: continue
        for neighbor,weight in graph[node]:
            candidate=current+weight
            if candidate<dist[neighbor]:
                dist[neighbor]=candidate; prev[neighbor]=node
                heapq.heappush(queue,(candidate,neighbor))
    return dist,prev

def get_path(previous,destination):
    if destination not in previous: return []
    path=[]; node=destination
    while node is not None:
        path.append(node); node=previous[node]
    path.reverse()
    return path
