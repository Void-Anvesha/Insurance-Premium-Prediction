from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema.user_input import UserInput
from schema.prediction_score import PredictionResponse
from model.predict import predict_output,model,MODEL_VERSION




# Create FastAPI app instance
app = FastAPI()





#human readable
#Home endpoint
@app.get('/')
def home():
    return{'message':'Insurance Premium Prediction API'} 


#To build industry grade applications
#Services of AWS checks that the site is working & then deploy it on their platforms
#Machine Readable
#Health check endpoint
#Helps AWS to tell that your site is working properly
@app.get('/health')
def health_check():
    return{
        'status':'OK',
        'version':MODEL_VERSION,
        #Model is present
        'model_loaded':model is not None
    }




# Define the FastAPI POST endpoint /predict to accept user inputs and return prediction
#output is validated through PredictionResponse
@app.post('/predict',response_model=PredictionResponse)
def predict_premium(data: UserInput):
    # Convert validated input data to a pandas DataFrame matching expected model input
    user_input = {
        'bmi': data.bmi,
        'age_group': data.age_group,
        'lifestyle_risk': data.lifestyle_risk,
        'city_tier': data.city_tier,
        'income_lpa': data.income_lpa,
        'occupation': data.occupation
    }

    try:
       prediction=predict_output(user_input)

    # Return prediction as JSON response with HTTP 200 OK status
       return JSONResponse(status_code=200, content={'predicted_category': prediction})
     
    except  Exception as e:
        return JSONResponse(status_code=500,content=str(e))