"""The First $1,000 Playbook — writes a concrete 7-day plan to /output/entry.txt."""
import os

PLAN = (
    "Day 1: pick one job — an AI receptionist for local dentists and clinics. "
    "Your agent scrapes Google Maps for 200 clinics with no online booking, then writes "
    "and sends 100 short WhatsApp pitches offering a missed-call text-back bot for "
    "$250 setup + $49/month. Day 2-3: the agent builds each bot from a free template "
    "in about 2 hours, with a live demo number the owner can test. Day 4: the first "
    "2 clinics pay $250 each = $500, by bank transfer before the bot goes live. "
    "Day 5-6: the agent follows up the other 98 pitches; 2 more sign up = $500. "
    "Even if half the pitches bounce, 4 sales out of 100 still clear $1,000. "
    "Day 7: total $1,000. Start-up cost $0 — free tiers only, no ads. The agent does "
    "the research, the outreach, the build and the follow-ups; you take the calls and "
    "close. First action today: list 20 clinics near you and send the first 10 pitches."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = PLAN.strip()
    assert 1 <= len(text) <= 900, f"plan is {len(text)} chars, must be 1-900"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
