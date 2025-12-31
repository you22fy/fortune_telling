import random

year = 2026

blood_types = ['A', 'B', 'O', 'AB']
zodiacs = ['子', '丑', '寅', '卯', '辰', '巳', '午', '未', '申', '酉', '戌', '亥']
star_signs = ['牡羊座', '牡牛座', '双子座', '蟹座', '獅子座', '乙女座',
              '天秤座', '蠍座', '射手座', '山羊座', '水瓶座', '魚座']

combinations = []
for blood in blood_types:
    for zodiac in zodiacs:
        for star in star_signs:
            combinations.append(f"{blood}型 {zodiac}年 {star}")

random.seed(year)
random.shuffle(combinations)

print(f"\n{year}年の運勢ランキング\n")
for i, combo in enumerate(combinations):
    print(f"第{i + 1}位: {combo}")
