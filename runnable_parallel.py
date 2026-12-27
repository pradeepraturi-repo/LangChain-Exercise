from langchain_core.runnables import RunnableLambda, RunnableParallel

def add_ten(number):
    return number + 10

def multiply_by_two(number):
    return number * 2

def subtract_five(number):
    return number - 5

runnable_1 = RunnableLambda(add_ten)
runnable_2 = RunnableLambda(multiply_by_two)
runnable_3 = RunnableLambda(subtract_five)

chain = RunnableParallel(
    add=runnable_1,
    multiply=runnable_2,
    subtract=runnable_3
)

user_input = int(input("Enter a number: "))
result = chain.invoke(user_input)

print(result)