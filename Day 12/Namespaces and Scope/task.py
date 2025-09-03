enemies = 1


def increase_enemies():
    enemies = 2
    print(f"enemies inside function: {enemies}")

def change_enemies(enemies_variable):
    enemies_variable = 3
    return enemies_variable

increase_enemies()
print(f"enemies outside function: {enemies}")

enemies = change_enemies(enemies)
print(f"enemies outside change_enemies function: {enemies}")


player_health = 10

def game():
    def drink_potion():
        potion_strength = 2
        print(player_health)

    drink_potion()

print(player_health)
