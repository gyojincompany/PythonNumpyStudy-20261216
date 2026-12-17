import numpy as np

a = np.array([10,20,30])
b = np.array([1,2,3])

print(a + b)
print(a - b)
print(a * b)
print(a / b)

print(a + 10) # 20 30 40
print(a - 10) # 0 10 20
print(a * 10) # 100 200 300
print(a / 10) # 1 2 3

# Numpy에서 제공하는 통계함수
# a = [10 20 30]
print(np.sum(a))
print(np.mean(a)) # 평균
print(np.std(a)) # 표준편차
print(np.var(a)) # 분산
print(np.max(a)) # 최대값
print(np.min(a)) # 최소값
print(np.median(a)) # 중앙값

scores = np.array([50,80,70,60,100])

print(scores[scores >= 70]) # 70점 이상인 배열 원소만 출력
print(scores[(scores >= 70) & (scores <= 90) ]) # 70점 이상이고 90점 이하인 배열 원소만 출력
# & and, | or, ~ not

npArr7 = np.arange(1,13)
print(npArr7) # 1~12 총 12개
print(npArr7.reshape(3,4)) # 모든 행의 원소 갯수가 같아야 가능


