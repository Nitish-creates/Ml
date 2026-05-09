import pandas as pd
import  numpy as np
from sklearn.linear_model import LinearRegression
import math

def predict():
    df = pd.read_csv('test_scores.csv')
    reg = LinearRegression()
    reg.fit(df[['math']],df['cs'])
    return reg.coef_,reg.intercept_ # means m or b
def gradient_descent(x,y):
    m_curr = b_curr = 0
    iterations = 10
    n = len(x)
    learning_rate = 0.001
    cost_previous = 0
    for i in range(iterations):
        y_predicted = m_curr*x +b_curr
        cost = (1/n)*sum([value**2 for value in (y-y_predicted)])
        md = -(2/n)*sum(x*(y-y_predicted))
        bd = -(2/n)*sum(y-y_predicted)
        m_curr = m_curr - learning_rate * md
        b_curr = b_curr - learning_rate * bd
        if math.isclose(cost, cost_previous, rel_tol=1e-20):
            break
        cost_previous = cost
        print ("m {}, b {}, cost {}, iteration {}".format(m_curr,b_curr,cost, i))
    return m_curr, b_curr     

if __name__ == "__main__":
    df = pd.read_csv('test_scores.csv')
    x = np.array(df.math)
    y = np.array(df.cs)

    m,b = gradient_descent(x,y)
    print("Using gradient descent function: Coef {} Intercept {}".format(m, b))

    m_sklearn,b_sklearn = predict()
    print("Using sklearn: Coef {} Intercept {}".format(m_sklearn,b_sklearn))


