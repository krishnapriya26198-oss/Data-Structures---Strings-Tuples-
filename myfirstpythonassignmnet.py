
string1 = "Hello "
string2 = input("Enter your Name: ")
result = string1 + string2
print(result)
string3 = ", welcome to Python programming"
result = result + string3
print(result)
print("First character:", result[0])
print("Last character:", result[-1])
print("First 5 characters:", result[:5])
print("Last 11 characters:", result[-11:])
print("Reverse string:", result[::-1])
print("Word Python:", result[23:29])
strM = "Python beginner tutorial"
print(strM.upper())
print(strM.lower())
print(strM.capitalize())
print(strM.count('t'))
print(strM.replace("Python", "Machine Learning"))
tuple1 = (10, 20, 30)
tuple2 = (40, 50, 60)
t_combine = tuple1 + tuple2
print(t_combine)
print(t_combine * 3)
print(t_combine[2])
print(t_combine[:3])
print(t_combine[-3:])