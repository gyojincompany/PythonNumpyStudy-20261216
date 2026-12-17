import numpy as np
import random

scores = np.array([
    [80, 90, 70],
    [60, 70, 80],
    [90, 100, 95]
])
print(scores)

print(np.sum(scores)) # 모든 점수(원소)의 총합->axis 생략->전체 데이터 계산

print(np.sum(scores, axis=0)) # [230 260 245]->열별 합계
print(np.sum(scores, axis=1)) # [240 210 285]->행별 합계

print(np.mean(scores, axis=0)) # 열별 평균
print(np.mean(scores, axis=1)) # 행별 평균



