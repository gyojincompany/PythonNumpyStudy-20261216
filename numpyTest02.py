import numpy as np

score = [
            [80,90,70,85],
            [75,85,95,90],
            [90,80,85,95],
            [70,75,80,85]
        ]

npScore = np.array(score)

print(npScore[0]) # 1번 홍길동의 점수
print(npScore[2]) # 2번 김유신의 점수
print(npScore[:, 1]) # 3번 모든 학생의 수학 점수
print(npScore[:, -1]) # 4번 모든 학생의 마지막 과목 점수
print(npScore[0], npScore[2]) # 5번 홍길동과 김유신의 모든 과목 점수
print(npScore[2][1]) # 6번 김유신의 영어 점수
print(npScore[2:]) # 마지막 2학생의 모든 과목 점수

