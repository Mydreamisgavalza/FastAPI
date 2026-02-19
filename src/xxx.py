import math
from typing import Counter
''' 공통모듈이 모여있는 파일입니다. '''



'''
문자열 내에 존재하는 숫자의 개수를 반환하는 함수
'''
def get_cnt_digit(chars : str):

    cnt = 0
    for char in chars:
        if char.isdigit() == True:
            cnt += 1
    return cnt



'''
문자열이 ip라면 True, ip가 아니라면 False를 반환
'''        
def get_is_ip(ip : str):
    
    parts = ip.split(".")

    if len(parts) != 4:
        return False

    for part in parts:
        if not part.isdigit():
            return False

        num = int(part)

        if num < 0 or num > 255:
            return False

    return True



'''
문자열이 사람이 읽에 자연스러운 문장이라면 낮은 숫자를, 자연스럽지 않은 문장이라면 높은 숫자를 반환하는 함수
'''
def get_entropy(text):

    counter = Counter(text)
    length = len(text)
    entropy = 0
    
    for count in counter.values():
        p = count / length
        entropy -= p * math.log2(p)

    return round(entropy, 2)



'''
url전체에서 도메인만 반환하는 함수입니다.
'''
def get_domain(url : str):
    domain = url.split('/')[2]
    return domain



'''
도메인 확장자를 제외한 도메인 주소내에서 유명한 도메인확장자이 개수를 반환하는 함수

예시
- naver.com -> 0
- krnavernet.com -> 2
'''
def get_cnt_domain_ext(domain : str):
    
    cnt = 0
    domain_parts = domain.split('.')[0:-1]
    
    for part in domain_parts:
        if 'com' in part: cnt += 1
        if 'kr' in part: cnt += 1
        if 'net' in part: cnt += 1
        if 'org' in part: cnt += 1
    
    return cnt


'''
도메인 주소에서 도메인 확장자만 반환하는 함수
'''
def get_domain_ext(domain : str):
    return domain.split('.')[-1]


