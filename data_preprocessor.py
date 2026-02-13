import pandas as pd
from sklearn.model_selection import train_test_split
from xxx import *

#url의 피쳐를 csv파일에 저장하는 함수입니다.
def insert_url_csv(url : str):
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

    is_harm = input('이 url은 유해한 url입니까?\n\t1. 유해하다.\n\t0. 유해하지 않다.\n\t입력 : ')
    if(not(is_harm == '1' or is_harm == '0')) :
        print('1 또는 0을 입력하세요.')
        return
    
    is_harm = int(is_harm)
    
    df = pd.read_csv('prepocessed.csv')
    
    new_row = {
    "is_harmful": is_harm,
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
    }
    
    new_row_df = pd.DataFrame([new_row])

    # 기존 df와 완전히 동일한 행이 있는지 확인
    if not ((df == new_row_df.iloc[0]).all(axis=1)).any():
        df = pd.concat([df, new_row_df], ignore_index=True)
        print("행이 추가되었습니다.")
    else:
        print("이미 동일한 행이 존재합니다. 추가하지 않습니다.")
        return
    #csv 파일에 저장
    df.to_csv('prepocessed.csv', index=False, encoding='utf-8')
    

