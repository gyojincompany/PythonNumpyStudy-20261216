import numpy as np

a = [1,2,3,4]

npArr1 = np.array(a) # 일반 타입 리스트 -> 넘파이 타입 배열

mean1 = npArr1.mean() # 평균
print(mean1)

print(npArr1)
print(a)

print(npArr1.shape)
# (4,) -> npArr1의 원소의 갯수

npArr2 = np.array([
                    [1,2,3],
                    [4,5,6]
                  ])
print(npArr2)
print(npArr2.shape) # (2,3)->2행3열 2차원 배열

npArr3 = np.array([
                    [
                        [1,2,3],
                        [4,5,6]
                    ],
                    [
                        [7,8,9],
                        [10,11,12]
                    ]
        ]) # 3차원 배열
print(npArr3)
print(npArr3.shape)

list2 = [1,2,3,4,5,6,7,8,9,10,11,12]
npArr4 = np.array(list2)
print(npArr4.reshape(4,3)) # 4행 3열짜리 2차원 배열로 변환

# 1~12까지 range로 만들어서 3행 4열짜리 2차원 배열로 변환
npArr5 = np.array(range(1,13)).reshape(3,4)
print(npArr5)

# 모든 원소값이 0인 3행 4열 2차원 배열
npZero = np.zeros([3,4])
print(npZero)

# 모든 원소값이 1인 3행 4열 2차원 배열
npOne = np.ones([3,4])
print(npOne)

print(npArr5[1].mean()) # npArr5의 2번째 행의 원소들의 평균
print(npArr5.mean()) # npArr5의 전체 원소들의 평균

list3 = [10,20,30,40,50]
print(list3[2:4]) # 리스트 슬라이싱


npArr6 = np.array(list3)
print(npArr6[2:4])


print(npArr5) # 2차원 배열
print(npArr5[0][1:3]) # 행단위로 슬라이스 가능! - > [2,3]
print(npArr5[1][1:3])
print(npArr5[2][1:3])

print(npArr5[0:2]) # 인덱스 0, 인덱스 1인 행 2개를 슬라이스
print(npArr5[1:3])

# 특정 열 1개씩 가져오기
print(npArr5[0:3, 0]) # 1, 5, 9 첫번째열 슬라이스
print(npArr5[0:3, 1])
print(npArr5[0:3, 2])
print(npArr5[0:3, 3])

print(npArr5[:, 0]) # 모든 행의 첫번째 열 가져오기
print(npArr5[:, 0:2]) # 모든 행의 첫번째, 두번째 열 가져오기
print(npArr5[0:2, 1:3])

print(npArr5[-1]) # 마지막 행 슬라이스

# 마지막 열 가져오기
print(npArr5[:,-1])



