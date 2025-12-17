import turtle

def draw_tree(branch_len, level):
    if level == 0:
        return
    # Малюємо основну гілку
    turtle.forward(branch_len)
    # Зберігаємо стан для створення розгалуження
    turtle.right(30)
    draw_tree(branch_len * 0.7, level - 1)
    turtle.left(60)
    draw_tree(branch_len * 0.7, level - 1)
    # Повертаємося назад до основи
    turtle.right(30)
    turtle.backward(branch_len)

if __name__ == "__main__":
    lvl = int(input("Введіть рівень рекурсії (рекомендовано 5-7): "))
    turtle.speed("fastest")
    turtle.left(90) # Поворот вгору
    turtle.up()
    turtle.goto(0, -200)
    turtle.down()
    draw_tree(100, lvl)
    turtle.done()