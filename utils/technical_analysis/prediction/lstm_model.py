import numpy as np

from sklearn.preprocessing import MinMaxScaler

from tensorflow.keras.models import Sequential

from tensorflow.keras.layers import LSTM
from tensorflow.keras.layers import Dense

scaler = MinMaxScaler()

def prepare_data(df):

    data = df['Close'].values.reshape(-1,1)

    scaled = scaler.fit_transform(data)

    X = []
    y = []

    for i in range(60, len(scaled)):

        X.append(scaled[i-60:i])

        y.append(scaled[i])

    X = np.array(X)

    y = np.array(y)

    return X, y

def build_model():

    model = Sequential()

    model.add(
        LSTM(
            units=50,
            return_sequences=True,
            input_shape=(60,1)
        )
    )

    model.add(
        LSTM(units=50)
    )

    model.add(
        Dense(1)
    )

    model.compile(
        optimizer='adam',
        loss='mse'
    )

    return model
