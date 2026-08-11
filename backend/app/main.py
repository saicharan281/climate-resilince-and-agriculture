import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .schemas import CropContext
from .providers import MockAIProvider,MockWeatherProvider
from .risk import calculate_crop_risk
app=FastAPI(title=os.getenv('APP_NAME','KrishiMitra AI'))
app.add_middleware(CORSMiddleware,allow_origins=['http://localhost:5173'],allow_methods=['*'],allow_headers=['*'])
ai,weather=MockAIProvider(),MockWeatherProvider()
@app.get('/health')
async def health():return {'status':'ok','mode':'demo'}
@app.get('/weather')
async def get_weather(location:str='Nagpur, Maharashtra'):
    return {'current':await weather.get_current_weather(location),'forecast':await weather.get_forecast(location)}
@app.post('/analysis')
async def analyze(context:CropContext):
    result=await ai.analyze_crop_image(context); current=await weather.get_current_weather('demo');return {**result.model_dump(),'risk':calculate_crop_risk(result,current),'mode':'demo'}
