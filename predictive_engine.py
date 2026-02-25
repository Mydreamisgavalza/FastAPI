from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib
from src.xxx import *
import psutil
'''
uvicorn으로 서버를 올리고  fastAPI를 통해 유해유무와 정답확률을 반환
'''
app = FastAPI()

pipeline = joblib.load('model/pipeline.joblib')

@app.get("/predict")
def predict(url) :

    url_len = len(url)
    domain = get_domain(url)
    domain_len = len(domain)
    cnt_digit = get_cnt_digit(domain)
    cnt_hyphen = domain.count('-')
    cnt_dot = domain.count('.')
    is_ip = get_is_ip(domain)
    entropy = get_entropy(domain)
    cnt_domain_ext = get_cnt_domain_ext(domain)
    domain_ext = get_domain_ext(domain)

    sample = pd.DataFrame([{
        "url_length": url_len,
        "domain_length": domain_len,
        "count_digit": cnt_digit,
        "count_hyphen": cnt_hyphen,
        "count_dot" : cnt_dot,
        "is_ip" : is_ip,
        "entropy" : entropy,
        "count_domain_extention" : cnt_domain_ext,
        "domain_ext" : domain_ext,
        "domain" : domain,
    }])

    pred = pipeline.predict(sample).tolist()
    collect_probability = pipeline.predict_proba(sample).tolist()

    return {
        "pred" : pred,
        "collect_probability" : collect_probability[0][1] * 100
    }


#cpu와 mem의 상태를 반환하는 함수
@app.get("/runtime")
def runtime():
    cpu = psutil.cpu_percent(interval=0.3)
    mem = psutil.virtual_memory().percent
    return {"cpu": round(cpu, 1), "memory": round(mem, 1)}
