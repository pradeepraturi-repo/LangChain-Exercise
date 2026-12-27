from langchain_core.runnables import RunnableSequence, RunnableLambda

def multiply_by_two(x):
    return x * 2

def add_three(x):
    return x + 3

def subtract_five(x):
    return x - 5

runnable_1 = RunnableLambda(multiply_by_two)
runnable_2 = RunnableLambda(add_three)
runnable_3 = RunnableLambda(subtract_five)

chain = RunnableSequence(runnable_1, runnable_2, runnable_3)
 
query = int(input("Enter a number: "))
response = chain.invoke(query)
print(response) 

