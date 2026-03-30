while True:
    text = input("문장을 입력하세요 (종료: 0): ")

    if text == "0":
        print("프로그램 종료")
        break

    positive_words = ["좋다", "행복", "최고", "재밌다", "사랑"]
    negative_words = ["싫다", "별로", "최악", "짜증", "슬프다"]

    score = 0

    for word in positive_words:
        if word in text:
            score += 1

    for word in negative_words:
        if word in text:
            score -= 1

    if score > 0:
        print("긍정적인 문장입니다.")
    elif score < 0:
        print("부정적인 문장입니다.")
    else:
        print("중립적인 문장입니다.")
