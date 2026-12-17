import numpy as np

npArr1 = np.arange(10, 61, 10)
print(npArr1)

print(npArr1[1:4]) # index 1 2 3
print(npArr1[:3]) # 0 1 2
print(npArr1[3:]) # 3 4 5
print(npArr1[::2]) # index를 2씩 step 0 2 4

print("--------------------------------")

npArr2 = np.array([
                [10,20,30,40],
                [50,60,70,80],
                [90,100,120,130],
              ])

print(npArr2[0, :]) # 인덱스 0행의 모든 열을 출력
print(npArr2[:, 0]) # 모든 행의 첫번째 열 index 0인 열
print(npArr2[0:2, 1:3])
print(npArr2[:, 1:3])
print(npArr2[1, 1:3])
