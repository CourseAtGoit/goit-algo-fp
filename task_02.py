import turtle

def draw_tree(t, length, level):
    if level == 0:
        return
    
    # Малюємо стовбур дерева
    t.forward(length)
    
    # Поворот вліво і малювання лівої гілки
    t.left(45)
    draw_tree(t, length * 0.7, level - 1)
    
    # Поворот вправо і малювання правої гілки
    t.right(90)
    draw_tree(t, length * 0.7, level - 1)
    
    # Повертаємося до початкового положення
    t.left(45)
    t.backward(length)
    
def main():
    # Ініціалізація черепашки
    t = turtle.Turtle()
    t.speed(0)  # Максимальна швидкість малювання
    t.left(90)  # Поворот вгору
    
    # Запит рівня рекурсії у користувача
    level = int(input("Введіть рівень рекурсії (наприклад, 5): "))
    
    # Малюємо дерево Піфагора
    draw_tree(t, 100, level)
    
    # Завершуємо малювання
    turtle.done()
    
if __name__ == "__main__":    main()