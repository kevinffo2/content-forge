#!/usr/bin/env python3
"""
Content Forge - 오픈소스 콘텐츠 생성 CLI
YouTube Shorts / X 포스트 패키지를 주제로부터 생성합니다.
"""

import argparse
import random
from typing import List

def generate_titles(topic: str, lang: str = "ko") -> List[str]:
    if lang == "ko":
        templates = [
            f"{topic} 완벽 정리! 이것만 알면 됩니다",
            f"{topic}로 이렇게 해보세요 (초보도 가능)",
            f"솔직후기: {topic} 직접 해보니 결과가...",
            f"{topic} 추천 TOP 3 | 2026 최신 버전",
            f"놓치면 후회하는 {topic} 핵심 포인트",
            f"{topic} 이렇게 하면 성공합니다",
        ]
    else:
        templates = [
            f"How to Master {topic} in 2026",
            f"{topic}: Complete Guide for Beginners",
            f"I Tried {topic} and Here's What Happened",
            f"Best {topic} Tips You Need Right Now",
            f"The Ultimate {topic} Strategy",
            f"{topic} Explained in 60 Seconds",
        ]
    return random.sample(templates, min(4, len(templates)))

def generate_description(topic: str, lang: str = "ko") -> str:
    if lang == "ko":
        return (
            f"{topic}에 대한 핵심 정보를 정리했습니다.\n"
            "좋아요와 구독, 알림 설정 부탁드립니다!\n\n"
            "#콘텐츠 #추천"
        )
    else:
        return (
            f"Everything you need to know about {topic}.\n"
            "Like and subscribe for more content!\n\n"
            "#content #tips"
        )

def generate_hashtags(topic: str, lang: str = "ko") -> str:
    clean = topic.replace(" ", "").replace(",", "")
    if lang == "ko":
        return f"#{clean} #유튜브 #쇼츠 #추천 #꿀팁"
    else:
        return f"#{clean} #YouTube #Shorts #Tips #ContentCreator"

def generate_script_outline(topic: str, lang: str = "ko") -> str:
    if lang == "ko":
        return (
            f"1. 훅: {topic}에 대해 궁금하셨죠?\n"
            f"2. 문제 제기: 많은 분들이 이걸 놓치고 있어요\n"
            f"3. 해결책: 핵심 3가지 포인트 설명\n"
            f"4. CTA: 좋아요 + 구독 부탁드려요"
        )
    else:
        return (
            f"1. Hook: Curious about {topic}?\n"
            f"2. Problem: Most people get this wrong\n"
            f"3. Solution: 3 key points explained\n"
            f"4. CTA: Like and subscribe!"
        )

def main():
    parser = argparse.ArgumentParser(
        description="Content Forge - Generate YouTube Shorts & X content packages"
    )
    parser.add_argument("topic", help="주제 또는 키워드")
    parser.add_argument(
        "--lang", 
        default="ko", 
        choices=["ko", "en"], 
        help="언어 (ko/en)"
    )
    args = parser.parse_args()

    print(f"\n{'='*50}")
    print(f"  Content Package: {args.topic}")
    print(f"{'='*50}\n")

    print("📌 제목 옵션:")
    for title in generate_titles(args.topic, args.lang):
        print(f"  • {title}")

    print(f"\n📝 설명문:\n{generate_description(args.topic, args.lang)}")

    print(f"\n🏷️  해시태그:\n{generate_hashtags(args.topic, args.lang)}")

    print(f"\n🎬 스크립트 아웃라인:\n{generate_script_outline(args.topic, args.lang)}")

    print(f"\n{'='*50}")
    print("완료! 바로 사용하세요 🚀")
    print(f"{'='*50}\n")

if __name__ == "__main__":
    main()
