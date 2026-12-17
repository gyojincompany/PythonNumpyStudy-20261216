import numpy as np

list1 = [1,2,3,4,5]

npArray1 = np.array(list1) # numpy 에서 사용하는 배열

print(npArray1)
print(type(npArray1))
print(list1)

list2 = [
            [1,2,3,4,5],
            [6,7,8,9,10]
        ] # 2행 5열 2차원 리스트

npArray2 = np.array(list2)
print(npArray2)

print(npArray2[0])
print(npArray2[1])

print(npArray2[1][0])
print(npArray2[1, 0])

npZeorArr1 =np.zeros(3) # 원소가 0인 3개 1차원 배열
print(npZeorArr1)
npZeorArr2 =np.zeros((3,4)) # 원소가 모두 0인 2차원 배열
print(npZeorArr2)

npOneArr3 =np.ones((3,4)) # 원소가 모두 1인 2차원 배열
print(npOneArr3)

npArray3 = np.array(range(1, 10)) # 1~9까지 원소를 가진 1차원 배열
print(npArray3)

npArray4 = np.arange(1, 10)
print(npArray4)

npArray5 = np.arange(1, 10, 2)
print(npArray5)

npArray6 = np.linspace(0, 10, 5)
# [ 0.   2.5  5.   7.5 10. ]
# 0부터 10 사이의 수들 중 일정한 간격으로 5개를 만들어 줌
print(npArray6)

npArray7 = np.linspace(0, 20, 5)
# [ 0.  5. 10. 15. 20.]
print(npArray7)

x = [0,10,20,30,40,50,60,70,80,90,100]
print(np.linspace(0,100,11))




