def calculate_crop_risk(analysis,weather):
    score=35
    factors=[]
    if weather['humidity']>=80:score+=20;factors.append('High humidity')
    if weather['rain_probability']>=60:score+=18;factors.append('Rain probability')
    if analysis.weather_risk=='high':score+=18;factors.append('Weather-sensitive crop condition')
    level='high' if score>=70 else 'medium' if score>=45 else 'low'
    return {'risk_level':level,'risk_score':min(score,100),'risk_factors':factors,'monitoring_period':'Inspect again within 24 hours' if level=='high' else 'Inspect regularly'}
