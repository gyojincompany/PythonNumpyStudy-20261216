import math
import numpy as np

print(math.sqrt(2)) # 2의 제곱근 1.4142

print(np.sqrt(2))

print(np.sqrt([2, 3, 4])) # 리스트로 인수를 넣어주면 각각의 값에 대한 제곱근이 반환

a = np.zeros(3)
print(a)

b = np.zeros([3,4])
print(b)

arr1 = np.array([
    [1,2,3],
    [4,5,6]
])

print(arr1.transpose()) # 전치행렬

listA = [1,2,3]
listB = [4,5,6]

listC = listA + listB
print(listC)
# listA * listB -> 에러 발생
listAnp = np.array(listA)
listBnp = np.array(listB)
print(listAnp * listBnp) # [4 10 18]
print(listAnp + listBnp)
print(listAnp - listBnp)
print(listAnp / listBnp)

print(listAnp + 1) # 각 원소에 1을 더함


npArr01 = np.array([10,20,30,40,50,60,70,80])
print(npArr01[[1,3,5]]) # npArr01 의 원소중 인덱스가 1 3 5 인 원소들을 배열로 반환

nparrA = np.array([[1,2,3],[4,5,6],[7,8,9]])
nparrB = np.array([[2,3,4],[5,6,7],[8,9,10]])

print(nparrA[:,1]+nparrB[:, 0])

npArr = np.array([10,20,30,40,50,60,70,80])
npArrResult = npArr > 50 # boolean 타입의 배열로 반환
print(npArrResult)

