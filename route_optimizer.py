from graph import dijkstra,get_path

def calculate_all_pairs(graph):
    distances={}; paths={}
    for source in graph:
        dist,prev=dijkstra(graph,source)
        distances[source]=dist
        paths[source]={dest:get_path(prev,dest) for dest in graph}
    return distances,paths

def nearest_neighbor(graph,start):
    if start not in graph: raise ValueError(f"Unknown location: {start}")
    all_dist,all_paths=calculate_all_pairs(graph)
    unvisited=set(graph); unvisited.remove(start)
    route=[start]; current=start; total=0.0
    while unvisited:
        reachable=[node for node in unvisited if all_dist[current][node]!=float("inf")]
        if not reachable: raise ValueError("Some locations are unreachable.")
        nxt=min(reachable,key=lambda node:all_dist[current][node])
        total+=all_dist[current][nxt]; route.append(nxt); unvisited.remove(nxt); current=nxt
    if current!=start:
        back=all_dist[current][start]
        if back==float("inf"): raise ValueError("Cannot return to starting location.")
        total+=back; route.append(start)
    return route,total,all_dist,all_paths
