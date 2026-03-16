# network_data.py
nodes = {
    'Linao': {'lat': 10.2520, 'lon': 123.8392},
    'Tabunok': {'lat': 10.2644, 'lon': 123.8503},
    'Bulacao': {'lat': 10.2831, 'lon': 123.8617},
    'South_Terminal': {'lat': 10.2928, 'lon': 123.8953},
}

# Define which nodes are connected and the distance between them
adj_list = {
    'Linao': [('Tabunok', 1.5)],
    'Tabunok': [('Linao', 1.5), ('Bulacao', 2.2)],
    'Bulacao': [('Tabunok', 2.2), ('South_Terminal', 3.0)],
    'South_Terminal': [('Bulacao', 3.0)],
}