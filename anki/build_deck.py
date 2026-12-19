"""생활스포츠지도사 필기 - 스포츠윤리 Anki 덱 생성 스크립트.

실행: pip install genanki && python build_deck.py
출력: 스포츠윤리.apkg (Anki에서 바로 가져오기), 스포츠윤리.txt (텍스트 가져오기용)
"""
import genanki

# (앞면, 뒷면, 태그)
CARDS = [
    ('스포츠맨십 vs 페어플레이<br>더 넓은 것은?', '스포츠맨십<br><small>페어플레이가 더 구체적</small>', '스포츠맨십'),
    ('스포츠윤리규범 순서<br>(정신 → 승부 → 규칙)', '스포츠맨십 → 페어플레이 → 규칙준수', '스포츠맨십'),
    ('스포츠맨십은 어디서 왔나?', '영국 신사(gentleman)', '스포츠맨십'),
    ('테크네 뜻', '기술', '스포츠맨십'),
    ('카이요와: 경쟁', '아곤<br><small>운 = 알레아 / 모방 = 미미크리 / 현기증 = 일링크스</small>', '카이요와'),
    ("'자연스럽게', '구속 없이'<br>노자? 맹자?", '노자', '동양윤리 오답'),
    ('도가의 반론<br>제도·교육으로 돕게 하자 vs 내면이 중요하다', '내면이 중요하다<br><small>제도·교육은 인위적 → 도가 ✕</small>', '동양윤리 오답'),
    ('상선약수<br>유교? 도가?', '도가', '동양윤리'),
    ('서(恕)', '내가 싫은 건 남에게도 안 함', '동양윤리'),
    ('정명(正名)', '이름·역할에 맞게 행동', '동양윤리'),
    ('측은지심 / 수오지심', '남을 불쌍히 여김 / 내 잘못을 부끄러워함', '동양윤리'),
    ('의무론의 약점', '결과(사회 전체 이익)를 못 봄', '서양윤리 오답'),
    ('칸트: 도덕성의 기준', '선의지', '서양윤리'),
    ('무조건 해야 하는 명령', '정언명령 (칸트)<br><small>조건 붙으면 가언명령</small>', '서양윤리'),
    ('의무론이 아닌 것<br>정언적? 가언적?', '가언적', '서양윤리'),
    ('결과가 좋으면 옳다', '공리주의', '서양윤리'),
    ('행동 하나하나의 결과를 따짐', '행위 공리주의', '서양윤리'),
    ('위인을 본보기로 삼음', '매킨타이어 (덕 윤리)', '서양윤리 오답'),
    ('착한 개인도 집단에선 나빠짐', '니부어', '서양윤리'),
    ('인정', '호네트', '서양윤리'),
    ('도덕은 사회마다 다르다', '상대주의<br><small>진리 자체를 의심 = 회의주의</small>', '서양윤리'),
]

MODEL = genanki.Model(
    1607392319,
    "스포츠윤리 Basic",
    fields=[{"name": "Front"}, {"name": "Back"}],
    templates=[{
        "name": "Card 1",
        "qfmt": "{{Front}}",
        "afmt": "{{FrontSide}}<hr id=answer>{{Back}}",
    }],
    css=".card{font-family:'Noto Sans KR',sans-serif;font-size:26px;text-align:center;"
        "color:#222;background:#fff;line-height:1.6}small{color:#888;font-size:15px}"
        ".nightMode small{color:#aaa}",
)


def main():
    deck = genanki.Deck(2059400110, "생활스포츠지도사 필기::스포츠윤리")
    lines = ["#separator:tab", "#html:true", "#tags column:3"]
    for front, back, tags in CARDS:
        tag_list = tags.split()
        deck.add_note(genanki.Note(model=MODEL, fields=[front, back], tags=tag_list,
                                   guid=genanki.guid_for(front)))
        lines.append(f"{front}\t{back}\t{tags}")
    genanki.Package(deck).write_to_file("스포츠윤리.apkg")
    with open("스포츠윤리.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"{len(CARDS)} cards written")


if __name__ == "__main__":
    main()
