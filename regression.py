import pandas as pd
import sql
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error,r2_score
import matplotlib.pyplot as plt
df1=pd.read_csv("Employee.csv")
df1=pd.DataFrame(df1)
X=df1[["Experience"]]
y=df1[["Employee Salary"]]
model=LinearRegression()
model.fit(X,y)
y_pred=model.predict(X)
print(model.coef_[0])
print(model.intercept_)
print("R2_score:",r2_score(y,y_pred))
print("MSE:",mean_squared_error(y,y_pred))
plt.scatter(X,y)
plt.plot(X,y_pred,color='blue',label='Regression Line')
plt.xlabel("Experience")
plt.ylabel("Salary")
plt.title("Salary vs Experience")
plt.legend()
plt.show()