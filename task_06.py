items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}

def greedy_algorithm(items, budget):
    # Сортуємо товари за співвідношенням калорій до вартості
    sorted_items = sorted(items.items(), key=lambda x: x[1]['calories'] / x[1]['cost'], reverse=True)
    
    total_calories = 0
    total_cost = 0
    selected_items = []
    
    for item, details in sorted_items:
        if total_cost + details['cost'] <= budget:
            selected_items.append(item)
            total_calories += details['calories']
            total_cost += details['cost']
    
    return selected_items, total_calories, total_cost

def dynamic_programming(items, budget):
    n = len(items)
    dp = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]
    
    item_list = list(items.items())
    
    for i in range(1, n + 1):
        item_name, details = item_list[i - 1]
        cost = details['cost']
        calories = details['calories']
        
        for w in range(budget + 1):
            if cost <= w:
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - cost] + calories)
            else:
                dp[i][w] = dp[i - 1][w]
    
    # Відновлення вибраних товарів
    selected_items = []
    w = budget
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            item_name, details = item_list[i - 1]
            selected_items.append(item_name)
            w -= details['cost']
    
    total_calories = dp[n][budget]
    total_cost = sum(items[item]['cost'] for item in selected_items)
    
    return selected_items, total_calories, total_cost

if __name__ == "__main__":
    budget = 100
    selected_items, total_calories, total_cost = greedy_algorithm(items, budget)
    
    print(f"Selected items: {selected_items}")
    print(f"Total calories: {total_calories}")
    print(f"Total cost: {total_cost}")

    selected_items, total_calories, total_cost = dynamic_programming(items, budget)

    print(f"Selected items (Dynamic Programming): {selected_items}")
    print(f"Total calories (Dynamic Programming): {total_calories}")
    print(f"Total cost (Dynamic Programming): {total_cost}")
