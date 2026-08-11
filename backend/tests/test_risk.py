import unittest
from app.risk import calculate_crop_risk
from app.schemas import CropAnalysis
class RiskTests(unittest.TestCase):
 def test_humid_rainy_condition_is_high_risk(self):
  a=CropAnalysis(crop='Tomato',likely_problem='Possible disease',problem_type='disease',confidence=.8,severity='medium',symptoms=[],possible_causes=[],alternative_possibilities=[],weather_risk='high',immediate_actions=[],treatment_options=[],prevention=[],expert_required=False)
  self.assertEqual(calculate_crop_risk(a,{'humidity':82,'rain_probability':70})['risk_level'],'high')
if __name__=='__main__':unittest.main()
