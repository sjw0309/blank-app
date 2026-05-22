starting_word = "파이썬"
used_words = [starting_word]
current_word = starting_word

print("끝말잇기 게임을 시작합니다!")
print(f"시작 단어: {current_word}")

while True:
    next_word = input("다음 단어를 입력하세요: ").strip()
    if not next_word:
        print("입력이 비어 있습니다. 게임을 종료합니다.")
        break

    if next_word[0] != current_word[-1]:
        print(f"게임 오버! '{current_word}'의 마지막 글자 '{current_word[-1]}'로 시작하는 단어를 입력해야 합니다.")
        break

    if next_word in used_words:
        print(f"게임 오버! '{next_word}'는 이미 사용된 단어입니다.")
        break

    used_words.append(next_word)
    current_word = next_word
    print(f"정답! 다음 단어는 '{current_word[-1]}'로 시작해야 합니다.")
