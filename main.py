from flask import Flask, request, jsonify
from flask_cors import CORS
import osmnx as ox
import networkx as nx

app = Flask(__name__)
CORS(app)

# Load the Cebu City graph once when the server starts
G = ox.graph_from_place("Cebu City, Philippines", network_type='drive')

@app.route('/astar_safe_route', methods=['POST'])
def astar_safe_route():
    data = request.json
    start_coords = data['start'] # [lat, lng]
    end_coords = data['end']
    blocked_coords = data['blocked_nodes'] # from Supabase admin decisions

    orig_node = ox.distance.nearest_nodes(G, start_coords[1], start_coords[0])
    dest_node = ox.distance.nearest_nodes(G, end_coords[1], end_coords[0])

    # Temporary graph to apply flood blocks
    temp_G = G.copy()
    for flood in blocked_coords:
        near_node = ox.distance.nearest_nodes(temp_G, flood['lng'], flood['lat'])
        try:
            temp_G.remove_node(near_node) # Block the flooded area
        except: pass

    try:
        # Run your A* Logic
        route = nx.astar_path(temp_G, orig_node, dest_node, weight='length')
        route_coords = [[temp_G.nodes[node]['y'], temp_G.nodes[node]['x']] for node in route]
        return jsonify({"status": "success", "points": route_coords})
    except:
        return jsonify({"status": "error", "message": "No safe path found!"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000) # 0.0.0.0 allows your phone to connect