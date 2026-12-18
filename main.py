"""The Funniest Three-Word Production Outage Alert.

Brief: one line, up to 140 characters: a hilarious three-word production
outage alert followed by a brief parenthetical reason. The judge checks the
form first (exactly three words before the parenthesis), then rewards the
sharpest laugh, a specific production-flavoured reason, a fresh angle over
recycled memes, and shareability in a team chat.

Angles drafted and compared:
- Intern got commit access: instantly clear, but the most obvious joke
  in the field.
- Deploy succeeded, nobody can log in: clean deadpan twist, though deploy
  jokes will crowd the bracket.
- Users noticed before monitoring: true and relatable, slightly worn.
- Cache betrayal / stale data, fresh confidence: neat, more wordplay
  than laugh.
- On-call quit mentally incidents ago: funny, but about the human, not
  the outage.
- Rollback also broken, deploying archaeology: the escalation nobody
  plans for, specific to production, and a fresh image.

The winner is the rollback line: the alert itself is the escalation, and
the parenthetical turns a recovery failure into digging through history,
which anyone who has been paged recognises instantly. Revision pass
contracted "we are now" to "we're now" — the flatter, more exhausted
rhythm of an actual incident channel.
"""

LINE = "Rollback Also Broken (we're now deploying archaeology)"


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE.strip() == LINE, "line must not have surrounding whitespace"
    head, sep, _ = LINE.partition(" (")
    assert sep, "line must contain a parenthetical reason"
    assert len(head.split()) == 3, f"alert must be exactly 3 words, got {head!r}"
    assert LINE.endswith(")"), "parenthetical reason must close the line"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE, "written entry must read back unchanged"


if __name__ == "__main__":
    main()
