import os

# Draft candidates (toddler negotiating bedtime / vegetables / one more story):
# 1. "I not sleepy, my eyes just closing for fun. One more story then I sleep tomorrow."
# 2. "If I eat one pea, can I have cake for being brave? Pea is very scary."
# 3. "Five more minutes means until you forget, right Mama?"
# 4. "I go bed if story has no ending, then we never finish."
# 5. "Broccoli is trees. I not eat trees, I hug trees. Cookie please?"
# 6. "You say one story, I say ten stories. We meet in middle: nine stories. Deal, Mama?"
# 7. "I'm not tired, you're tired. You go sleep, I watch you."
# 8. "Deal: I sleep now, but wake up is cancelled tomorrow."
# 9. "One more story and I promise sleep... after the next one."
# 10. "My tummy says no vegetables, it only speaks cookie."
#
# Judging: #1/#7 are cute denials but the negotiation is weak. #2/#5/#10 have
# good toddler logic about vegetables, though #5's tree joke is well-worn.
# #3/#4/#8/#9 are loophole jokes that land, but #4/#8 need a beat to parse.
# #6 is the purest negotiation: a toddler rigging a "compromise" in his own
# favour, with the maths joke landing instantly on first read. Picking #6.

LINE = "You say one story, I say ten stories. We meet in middle: nine stories. Deal, Mama?"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
