from abc import ABC,abstractmethod
from .schemas import CropContext,CropAnalysis

class CropVisionProvider(ABC):
    @abstractmethod
    async def analyze_crop_image(self, context: CropContext) -> CropAnalysis: ...
class WeatherProvider(ABC):
    @abstractmethod
    async def get_current_weather(self, location: str) -> dict: ...
    @abstractmethod
    async def get_forecast(self, location: str, days: int = 7) -> list[dict]: ...
class TranslationProvider(ABC):
    @abstractmethod
    async def translate(self,text:str,language:str)->str: ...
class SpeechProvider(ABC):
    @abstractmethod
    async def speak(self,text:str,language:str)->bytes: ...

class MockWeatherProvider(WeatherProvider):
    async def get_current_weather(self,location:str)->dict:return {'source':'demo','temperature':29,'humidity':82,'rain_probability':70,'rainfall_mm':2,'wind_kmh':11,'condition':'Mostly cloudy'}
    async def get_forecast(self,location:str,days:int=7)->list[dict]:return [{'day':d,'temperature':t,'rain_probability':r,'humidity':h,'condition':c,'source':'demo'} for d,t,r,h,c in [('Mon',32,25,65,'Sunny'),('Tue',29,70,82,'Rain showers'),('Wed',28,65,84,'Rain'),('Thu',30,35,72,'Cloudy'),('Fri',33,10,57,'Sunny'),('Sat',27,60,86,'Rain'),('Sun',31,20,63,'Partly cloudy')]][:days]
class MockAIProvider(CropVisionProvider):
    async def analyze_crop_image(self,context:CropContext)->CropAnalysis:
        issue={'Tomato':'Possible early blight','Rice':'Possible blast-related stress','Cotton':'Possible leaf spot disease','Groundnut':'Possible leaf spot disease'}.get(context.crop,'Possible crop stress')
        return CropAnalysis(crop=context.crop,likely_problem=issue,problem_type='disease',confidence=.82 if context.has_image else .58,severity='medium',symptoms=['Leaf spots','Yellowing','Leaf damage'],possible_causes=['High humidity','Recent rainfall','Warm conditions'],alternative_possibilities=['Nutrient deficiency','Environmental stress'],weather_risk='high',immediate_actions=['Inspect nearby plants for similar symptoms.','Photograph healthy and affected leaves for comparison.','Avoid unnecessary irrigation while checking drainage.'],treatment_options=['Consult verified local agricultural guidance and product labels before any treatment.'],prevention=['Inspect the crop twice each week.','Keep field sanitation and drainage in good condition.','Monitor rainfall and humidity before field actions.'],expert_required=not context.has_image)
