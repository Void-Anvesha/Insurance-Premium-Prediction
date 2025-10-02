import pickle
import pandas as pd



# Load the pre-trained ML model from a pickle file (binary mode)
with open('model/model.pkl', 'rb') as f:
    model = pickle.load(f)

#MLFlow
MODEL_VERSION='1.0.0'



def predict_output(user_input:dict):
    #Convert dict into df
    input_df=pd.DataFrame([user_input])
    output=model.predict(input_df)[0]

    return output


