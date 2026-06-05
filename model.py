import pandas as pd
import mysql.connector
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score
import joblib

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="your_password",
    database="stock_price_tracker"
)

df = pd.read_sql("select * from price_history ORDER BY timestamp ASC",connection)

df["prev_price"] = df["currentPrice"].shift(1) #to track previous price
df["moving_avg"] = df["currentPrice"].rolling(5).mean() #to track the trend
df= df.dropna() # to drop the rows having NaN


# dividing in features and target variable
X = df[["prev_price","moving_avg"]] # features which help to predict the price (related to current price)
y = df[["currentPrice"]] # will be predicted

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42) # spliting the data into 80(train) and 20(test)

model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

r2 = r2_score(y_test, y_pred)
print("R2 = ",r2)

joblib.dump(model, 'stock_price_tracker_model.pkl')
print("Model saved")