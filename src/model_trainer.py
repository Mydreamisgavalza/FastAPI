import pandas as pd
import os
import joblib


from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

'''
preprocessed.csv파일에 존재하는 데이터를 기반으로 AI모델을 생성하는 파일
'''


MODEL_PATH = "../model/pipeline.joblib"

def load_data(path) :
    df = pd.read_csv(path)
    return df

def split_data(df:pd.DataFrame):
    X =  df.drop(columns=['domain'])
    X =  df.drop(columns=['is_harmful'])
    y = df['is_harmful']
    

    X_train, X_test, y_train,y_test = train_test_split(
        X,
        y,
        test_size=0.4,
        stratify = y
    )
    return X_train, X_test, y_train,y_test

def build_pipeline() :
    categorical_features = ['is_ip', 'domain_ext']
    numeric_features = ['url_length','domain_length' , 'count_digit', 'count_hyphen', 'count_dot', 'entropy', 'count_domain_extention']

    preprocess = ColumnTransformer(
        transformers= [
            ('cat', OneHotEncoder(handle_unknown= 'ignore'), categorical_features),
            ('num', StandardScaler(), numeric_features)
        ]
    )

    pipeline = Pipeline( steps = [
        ('preprocess', preprocess),
        ('model', LogisticRegression(max_iter=1000))
    ])
    return pipeline

def train_model(pipeline, X_train, y_train):
    pipeline.fit(X_train, y_train)
    return pipeline

def evaluate_model(pipeline, X_test, y_test):
    y_pred = pipeline.predict(X_test)
    print("Accuracy :", accuracy_score(y_test, y_pred))
    print("Classification Report")
    print(classification_report(y_test, y_pred))

def save_model(model, model_path:str):
    """d
    학습 완료된 모델 저장
    Args:
        model (_type_)
    """
    os.makedirs(os.path.dirname(model_path), exist_ok = True)
    joblib.dump(model, model_path)
    print(f"[OK] Saved model -> {model_path}")

def main() :
    # 1. 데이터 로드
    df = load_data("preprocessed.csv")
    # 2. 데이터 분리
    X_train, X_test, y_train,y_test = split_data(df)  
    # 3. 파이프라인 생성
    pipeline = build_pipeline()
    # 4. 훈련
    pipeline= train_model(pipeline, X_train, y_train)
    # 5. 평가
    evaluate_model(pipeline, X_test, y_test)


    # 6. 저장
    save_model(pipeline, MODEL_PATH)
    

if __name__ == "__main__" :
    main() 


