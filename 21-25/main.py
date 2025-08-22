import pandas as pd 

df = pd.read_excel("data.xlsx")

def min_value(array_x, array_y):
    soma_cima = 0
    soma_baixo = 0
    result = 0
    for value in range(len(array_x)):    
        expression_x = array_x[value] - average(array_x)
        expression_y = array_y[value] - average(array_y) 
        soma_cima += expression_x*expression_y
        soma_baixo += (array_x[value] - average(array_x))**2
    result = soma_cima / soma_baixo

    return result 



def average(array):
    sum = 0
    for x in array:
        sum = sum + x
    return sum/len(array);


array_x = df['x'].to_list()
array_y = df['y'].to_list()

m = min_value(array_x,array_y)
b = average(array_y) - m * average(array_x)

print(f"M: {m}, B: {b}")



