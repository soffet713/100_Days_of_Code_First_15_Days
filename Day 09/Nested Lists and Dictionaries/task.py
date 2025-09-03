capitals = {
    "France": "Paris",
    "Germany": "Germany",
}

# Nested List in Dictionary

travel_log = {
    "France": ["Paris", "Lille", "Dijon"],
    "Germany": ["Stuttgart", "Berlin"],
}

# Print Lille
print(travel_log["France"][1])

# Nested List
nested_list = ["A", "B", ["C", "D"]]
print(nested_list[2][1])

travel_log = {
    "Greece": {
        "cities_visited": ["Athens","Santorini"],
        "total_visits": 1,
    },
    "Italy": {
        "cities_visited": ["Venice","Florence","Rome","Naples","Sorrento"],
        "total_visits": 1,
    },
    "Japan": {
        "cities_visited": ["Chiba", "Funabashi", "Kanazawa", "Kobe", "Kyoto", "Matsumoto", "Nagoya", "Nishinomiya", "Osaka", "Shirakawa", "Tokyo", "Toyama", "Yokohama"],
        "total_visits": 9,
    },
}

print(travel_log["Japan"]["cities_visited"][4])
