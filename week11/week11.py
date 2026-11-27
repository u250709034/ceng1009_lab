# def fizz_buzz(n):
#    for i in range(1, n+1):
#     if i % 3 == 0 and i % 5 == 0:
#          print("FizzBuzz")
#     elif i % 3 == 0:
#          print("Fizz")
#     elif i % 5 == 0:
#          print("Buzz")
#     else:
#          print(i)
#
# fizz_buzz(16)
#
#
#
#
# def digit_sum(n):
#     total = 0
#     while n > 0:
#         total = total + n % 10
#         n = n // 10
#         return total
#
# print(digit_sum(1234))
#
#
#
# def alternate_case(s):
#     result = ""
#     for i in range(len(s)):
#         if i % 2 == 0:
#             result = result + s[i].upper()
#         elif i % 2 == 1:
#             result = result + s[i].lower()
#     return result
# print(alternate_case("Hello World!"))
#
#
#
#
# import turtle
#
# def draw_polygon(t, sides, length):
#     for i in range(sides):
#         t.fd(length)
#         t.left(360/sides)
# wn = turtle.Screen()
# wn.bgcolor("lightgreen")
# t = turtle.Turtle()
# t.pensize(3)
#
# colors = ["red","blue", "pink"]
#
#
# for i in range(3):
#     t.penup()
#     t.goto(-150+ i*120, -30)
#     t.pendown()
#     t.color(colors[i])
#     draw_polygon(t, i+3 , 60)
#
# wn.exitonclick()
#
#
#
#
#
#
# import turtle
#
#
# def filled_square(t, size, color):
#     t.fillcolor(color)
#     t.begin_fill()
#     for i in range (4):
#         t.forward(size)
#         t.left(90)
#     t.end_fill()
#
# wn = turtle.Screen()
# wn.bgcolor("lightgreen")
# t=turtle.Turtle()
#
# for i in range(5):
#     t.penup()
#     t.goto(-165 + i*70 , -25)
#     t.pendown()
#     if i % 2 == 0:
#         filled_square(t, 50, "red")
#     else:
#         filled_square(t, 50, "blue")
#
# wn.exitonclick()
#
#
#
#
#
#
#
# import turtle
#
#
# def draw_square(t, size):
#     for i in range(4):
#         t.fd(size)
#         t.lt(90)
#
# wn = turtle.Screen()
# wn.bgcolor("pink")
# t = turtle.Turtle()
# t.pensize(2)
# t.pencolor("purple")
# for i in range(12):
#     draw_square(t,80)
#     t.lt(30)
#
# wn.exitonclick()
#
#
#
#
#
#
#
#
# import turtle
# def draw_square(t, size, filled):
#     if  filled:
#         t.begin_fill()
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#
#     if filled:
#         t.end_fill()
#
#
# wn = turtle.Screen()
# wn.bgcolor("pink")
# t = turtle.Turtle()
# t.pensize(2)
# t.color("purple")
# size= 40
#
# for row in range(6):
#     for col in range(6):
#         t.penup()
#         t.goto(-120 + col*size , -120 + row *size)
#         t.pendown()
#         draw_square(t , size, (row+col) % 2 ==0)
# wn.exitonclick()