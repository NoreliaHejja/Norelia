#!/usr/bin/env python3
"""KDP: Self-Compassion Journal for Women – 90 napos vezetett napló (OSSZEFUZES.md #2, T3 trend, a Gentle Life Guides mellé).
Fekete-fehér, 8.5x11, fehér háttér. 6 hét-blokk × 15 nap (Neff három eleme: kedvesség, közös emberi tapasztalat, tudatos jelenlét
+ belső kritikus, szükségletek/határok, remény), blokkonként visszatekintő oldal. Nem terápia: ezt a könyv elején kimondjuk.
  python3 scripts/build_kdp_self_compassion.py → kdp/self-compassion-journal/interior.pdf + meta.json
  borító: python3 scripts/make_sc_cover_art.py + kdp_cover.py (lásd KDP_FELTOLTES.md)"""
import json
import kdp_books as K

SLUG = "self-compassion-journal"
TITLE = "Self-Compassion Journal for Women"
SUB = "90 Days of Gentle Prompts to Quiet Your Inner Critic, Ease Stress and Treat Yourself Like Someone You Love"

BLOCKS = [
    ("Noticing", "Days 1–15: slow down and notice what is really going on inside you, without judging it.", [
        "Where in your body do you feel today's stress? Describe it as if you were a curious friend, not a critic.",
        "What is one feeling you have been too busy to notice this week? Give it a name.",
        "Write about a moment today when you were hard on yourself. What exactly did the voice say?",
        "What are you carrying right now that nobody else can see?",
        "Finish this sentence five different ways: \"Right now I need…\"",
        "Which part of your day felt heavy, and which part felt even a little lighter?",
        "Think of the last time you cried or wanted to. What was underneath the tears?",
        "What do you usually do when you feel overwhelmed? Does it help, or does it just numb?",
        "Describe your energy today on a scale from empty to full. What drained it? What filled it?",
        "Write down three thoughts that came up most often today. Which of them are facts, and which are fears?",
        "What did your body ask for today (rest, food, water, movement, quiet)? Did you listen?",
        "Notice one small, good thing you would usually walk past. Describe it in detail.",
        "What feeling are you most afraid to feel? What do you think would happen if you let it in for one minute?",
        "When did you last feel truly at ease? Where were you, and who was with you?",
        "Look back at these fifteen days. What have you learned about yourself just by noticing?",
    ]),
    ("Kindness", "Days 16–30: practice speaking to yourself the way you would speak to a dear friend.", [
        "A friend tells you she had the exact day you had. What would you say to her? Now write it to yourself.",
        "Write a short note of thanks to your body for something it did for you today.",
        "What is one kind thing you can do for yourself in the next hour? Do it, then write how it felt.",
        "List five things you did today that took effort, even if nobody noticed.",
        "What would change if you allowed yourself to rest without earning it first?",
        "Write the words you wish someone had said to you when you were a little girl.",
        "Which mistake from this week can you forgive yourself for today? Write the forgiveness down.",
        "What does \"being gentle with myself\" look like on a busy day? Describe it in practical steps.",
        "Write about a time you were kind to someone who was struggling. Can you offer that same kindness inward?",
        "What do you need to hear today? Write it in your own words, then read it out loud.",
        "Name one way you have been a good friend to yourself lately, however small.",
        "Describe your ideal slow morning. Which one piece of it could you have this week?",
        "What would you stop doing if you truly believed you were enough?",
        "Write a kind response to the thought \"I should be further along by now.\"",
        "Look back at these fifteen days. Which kind words to yourself felt strange at first, and which felt true?",
    ]),
    ("You Are Not Alone", "Days 31–45: remember that struggle is part of being human, not proof that something is wrong with you.", [
        "What struggle are you facing that many other women face too? How does it feel to know you are not the only one?",
        "Think of a woman you admire. What do you imagine she finds hard?",
        "Write about a time someone shared a struggle with you and you felt closer to her because of it.",
        "Which feeling do you hide because you think nobody else has it?",
        "If your struggle could speak, what would it want other people to understand?",
        "Who in your life would understand what you are going through right now? What stops you from telling her?",
        "Write about a time when asking for help turned out better than you expected.",
        "What is one thing you are ashamed of that, if a friend said it, you would not judge her for?",
        "Describe a moment of connection you had recently, even a small one with a stranger.",
        "Finish the sentence: \"Like many women, I sometimes feel…\"",
        "What would you want a woman going through your situation next year to know?",
        "Who has quietly supported you over the years? Write her or him a thank-you note (you do not have to send it).",
        "Where could you find people who understand, such as a friend, a group, a class or a counselor?",
        "Write about a hard season you got through. Who and what helped you survive it?",
        "Look back at these fifteen days. How has remembering that you are not alone changed the way you see your struggles?",
    ]),
    ("The Inner Critic", "Days 46–60: get to know the critical voice, understand what it is trying to protect, and answer it.", [
        "Write down, word for word, what your inner critic said most often this week.",
        "Whose voice does your inner critic sound like? When did you first hear those words?",
        "What do you think your inner critic is trying to protect you from?",
        "Give your inner critic a name and describe it like a character. Does it feel less powerful now?",
        "Write a calm, firm reply to your inner critic's harshest sentence.",
        "Which \"should\" ran your day today? Rewrite it as \"I would like to…\" or \"I choose to…\".",
        "What standard do you hold yourself to that you would never expect from a friend?",
        "Think of a recent mistake. Write two versions: what the critic says, and what a wise, kind mentor would say.",
        "What is something you are good at that your inner critic never mentions?",
        "When does the critic get loudest: when you are tired, hungry, lonely or comparing? What helps in that moment?",
        "Write about a time the critic was wrong about you.",
        "What would you try if you were not afraid of doing it badly?",
        "Describe a \"good enough\" version of a task you have been putting off because it has to be perfect.",
        "Write a short permission slip to yourself: \"I give myself permission to…\"",
        "Look back at these fifteen days. How has your relationship with your inner critic changed?",
    ]),
    ("Needs and Boundaries", "Days 61–75: learn what you need, say it clearly, and protect your time and energy.", [
        "What drains you every week that you have never questioned? Could any part of it change?",
        "List your top five needs right now (for example sleep, quiet, help, fun, touch). Which is most neglected?",
        "Write about a time you said yes when you wanted to say no. What did it cost you?",
        "Draft one kind, clear sentence you could use to say no next time.",
        "Who do you feel most like yourself around? Who do you feel smaller around?",
        "What is one task you could hand over, drop or do less perfectly this week?",
        "What does your ideal evening look like? What stands between you and that evening?",
        "Write about a boundary someone set with you that you respected. Why was it okay?",
        "Which guilt shows up when you take care of yourself? Answer it in writing.",
        "What is one thing you want to ask for from someone close to you? Write the request as simply as you can.",
        "How much time this week was truly yours? How much would you like?",
        "What small daily ritual could tell your nervous system that you are safe (for example tea, a walk, music)?",
        "Write a list of things you are allowed to say no to.",
        "What did you protect this week: your sleep, your time, your peace? Celebrate it.",
        "Look back at these fifteen days. Which need or boundary are you proudest of honoring?",
    ]),
    ("Hope and Growth", "Days 76–90: look at how far you have come and choose how you want to treat yourself from here on.", [
        "Read your entry from Day 1. What would you like to tell the woman who wrote it?",
        "What is one way you have grown gentler with yourself during this journal?",
        "Describe the woman you are becoming. What does she do differently on a hard day?",
        "What are three small things that reliably make you feel better? Keep this list somewhere you can see it.",
        "Write about a dream you put aside. Is there a tiny version of it you could start?",
        "What are you proud of this month that has nothing to do with productivity?",
        "Which kind sentence from these pages do you want to remember? Copy it here.",
        "What do you want to stop apologizing for?",
        "Write a letter to yourself for the next hard day. Start with \"Dear me, I know this is hard…\"",
        "Who do you want to share this softer way of living with? What would you tell her?",
        "What does a self-compassionate week look like for you now? Plan the basics.",
        "Name one fear about the future and write the most loving response you can.",
        "List ten things you appreciate about yourself. Take your time.",
        "What will you do when the inner critic comes back (because it will)? Write your plan.",
        "Read through these 90 days. What is the most important thing you learned about yourself?",
    ]),
]

FEEL = "calm · tired · anxious · sad · hopeful · overwhelmed · grateful · lonely · content"

CSS = """
.dh{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid #111;padding-bottom:.06in;margin-bottom:.16in}
.dh b{font-size:22pt;font-weight:800}.dh span{font-size:11pt;color:#444}
.pr{font-size:14.5pt;line-height:1.45;font-weight:600;margin:0 0 .14in}
.lbl{font-size:11pt;font-weight:700;margin:.12in 0 .04in;letter-spacing:.03em;text-transform:uppercase}
.feel{font-size:11pt;color:#333;margin-bottom:.06in}
.ln{border-bottom:1px solid #9a9a9a;height:.34in}
.blk{border:2px solid #111;border-radius:14px;padding:.3in;margin-bottom:.25in}
.q{font-size:12.5pt;font-weight:700;margin:.16in 0 .04in}
.body{font-size:13pt;line-height:1.55}
"""


def lines(n):
    return "".join("<div class='ln'></div>" for _ in range(n))


def day_page(n, theme, prompt):
    return (f"<div class='page'><div class='dh'><b>Day {n}</b><span>{theme} · Date: ____________</span></div>"
            f"<div class='lbl'>Today I feel</div><div class='feel'>{FEEL} · other: ________</div>"
            f"<p class='pr' style='margin-top:.14in'>{prompt}</p>{lines(13)}"
            f"<div class='lbl'>One kind thing I will do for myself today</div>{lines(2)}"
            f"<div class='lbl'>What I would say to a friend who had my day</div>{lines(2)}{K.foot(str(n))}</div>")


def review_page(i, theme, start):
    qs = ["What felt hardest in these fifteen days?", "What helped, even a little?",
          "Which kind words to myself do I want to keep?", "One thing I will practice in the next fifteen days:"]
    body = "".join(f"<div class='q'>{q}</div>{lines(4)}" for q in qs)
    return (f"<div class='page'><div class='dh'><b>Check-in {i} of 6</b><span>{theme} · Days {start}–{start + 14}</span></div>"
            f"<div class='lbl'>How kind was I to myself? (circle)</div><div class='feel' style='font-size:14pt'>1 &nbsp; 2 &nbsp; 3 &nbsp; 4 &nbsp; 5 &nbsp; 6 &nbsp; 7 &nbsp; 8 &nbsp; 9 &nbsp; 10</div>{body}</div>")


def main():
    assert len(BLOCKS) == 6 and all(len(p) == 15 for _, _, p in BLOCKS)
    allp = [p for _, _, ps in BLOCKS for p in ps]
    assert len(set(allp)) == 90
    K.CSS += CSS
    pages = [
        f"<div class='page center'><h1 style='font-size:38pt'>Self-Compassion<br>Journal for Women</h1>"
        f"<p class='sub' style='font-size:14pt;max-width:5.6in'>{SUB}</p>"
        "<div class='box' style='width:5in;margin-top:.5in;font-size:14pt'><b>This journal belongs to:</b><div class='line'></div>"
        "<b style='display:block;margin-top:.2in'>I started on:</b><div class='line'></div></div></div>",
        "<div class='page'><h2>How to use this journal</h2><div class='body'>"
        "<p>This journal gives you one gentle prompt a day for 90 days. Most days take five to ten minutes. If you miss a day, simply pick up where you left off: "
        "there is no falling behind here.</p>"
        "<p>The 90 days are divided into six parts of fifteen days each: <b>Noticing</b>, <b>Kindness</b>, <b>You Are Not Alone</b>, <b>The Inner Critic</b>, "
        "<b>Needs and Boundaries</b> and <b>Hope and Growth</b>. After each part there is a short check-in page.</p>"
        "<p>The structure follows the three parts of self-compassion described by psychologist Kristin Neff: treating yourself with kindness instead of harsh judgment, "
        "remembering that struggle is part of being human, and noticing painful feelings without being swept away by them.</p>"
        "<p>Every day page asks how you feel, gives you one prompt, and ends with two small questions: one kind thing you will do for yourself, and what you would say to a friend "
        "who had your day. Write as much or as little as you like. Nobody will grade it.</p></div>"
        "<div class='blk' style='margin-top:.2in;font-size:11.5pt;line-height:1.5'><b>Please note.</b> This journal is a reflection tool, not therapy or medical advice. "
        "If you feel unsafe, hopeless or unable to cope, please reach out to a doctor, a counselor or a crisis line. "
        "US: call or text 988 (Suicide &amp; Crisis Lifeline). UK &amp; Ireland: Samaritans 116 123. In an emergency, call your local emergency number.</div>"
        "<div style='margin-top:auto' class='sub'>Copyright © 2026 AureliaVenn. All rights reserved. Designed by our small shop, AureliaVenn, with the help of AI tools. "
        "No part of this book may be reproduced for resale.</div></div>",
        "<div class='page'><h2>Where I am today</h2><p class='sub' style='font-size:12pt'>Fill this in before Day 1. You will read it again at the end.</p>"
        + "".join(f"<div class='q'>{q}</div>{lines(3)}" for q in [
            "How do I usually talk to myself when something goes wrong?",
            "What am I most tired of carrying?",
            "What would I like to feel more often?",
            "Why did I pick up this journal now?",
            "In 90 days, I hope that…"]) + "</div>",
    ]
    n = 0
    for bi, (theme, intro, prompts) in enumerate(BLOCKS, start=1):
        start = n + 1
        pages.append(f"<div class='page center'><p class='sub' style='font-size:13pt;letter-spacing:.15em'>PART {bi} OF 6</p><h1 style='font-size:36pt'>{theme}</h1>"
                     f"<p style='font-size:14pt;line-height:1.55;max-width:5.4in'>{intro}</p></div>")
        for p in prompts:
            n += 1
            pages.append(day_page(n, theme, p))
        pages.append(review_page(bi, theme, start))
    pages.append("<div class='page'><h2>A letter to the woman who started</h2><p class='sub' style='font-size:12pt'>Read your \"Where I am today\" page first. Then write to her.</p>"
                 f"{lines(20)}</div>")
    pages.append("<div class='page'><h2>My gentle toolkit</h2><p class='sub' style='font-size:12pt'>Keep this page for hard days.</p>"
                 + "".join(f"<div class='q'>{q}</div>{lines(3)}" for q in [
                     "Three things that calm my body:", "Three people I can reach out to:", "Kind words that work for me:",
                     "What I will tell my inner critic:", "One small thing I can always do for myself:"])
                 + "<p class='sub' style='margin-top:auto;font-size:10.5pt'>If you would like more support, the Gentle Life Guides by Clara Linden "
                   "(for example <i>Who Takes Care of Mom?</i> and <i>The Woman Who Started Over</i>) offer practical, gentle help for hard seasons.</p></div>")
    K.paros_vege(pages)
    out = K.KDP / SLUG / "tmp" / "interior.html"; K.html(pages, out)
    np = K.render(out, K.KDP / SLUG / "interior.pdf")
    meta = {"slug": SLUG, "pages": np, "title": TITLE, "sub": SUB, "price": "9.99", "color": "#5E7A6B",
            "cover_sub": "90 days of gentle prompts · 5 minutes a day"}
    (K.KDP / SLUG / "meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False))
    print("days", n, "pages", np)


if __name__ == "__main__":
    main()
