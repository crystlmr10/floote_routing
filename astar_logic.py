import heapq
from geopy.distance import geodesic

def heuristic(node_a, node_b, nodes):
    # Calculates straight-line distance (h-cost)
    coords_a = (nodes[node_a]['lat'], nodes[node_a]['lon'])
    coords_b = (nodes[node_b]['lat'], nodes[node_b]['lon'])
    return geodesic(coords_a, coords_b).kilometers

def a_star(start, goal, nodes, adj_list, blocked_locations):
    open_list = []
    heapq.heappush(open_list, (0, start))
    came_from = {}
    g_score = {node: float('inf') for node in nodes}
    g_score[start] = 0

    while open_list:
        current = heapq.heappop(open_list)[1]

        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            return path[::-1]

        for neighbor, weight in adj_list.get(current, []):
            # FLOOD CHECK: Skip if neighbor is near a blocked location
            neighbor_coords = (nodes[neighbor]['lat'], nodes[neighbor]['lon'])
            is_blocked = any(geodesic(neighbor_coords, b_loc).meters < 50 for b_loc in blocked_locations)
            
            if is_blocked:
                continue 

            tentative_g = g_score[current] + weight
            if tentative_g < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g
                f_score = tentative_g + heuristic(neighbor, goal, nodes)
                heapq.heappush(open_list, (f_score, neighbor))
    return None