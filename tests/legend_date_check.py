#!/usr/bin/env python3
"""Regression test: legend line must not contradict the panel date labels.

Incident (QA blocker, v2 news-image-20261204, 6 Dec 2026 ~05:30 WIB):
the jury-note line under the masthead read

    FRI = TODAY (4 DEC) • THU = YESTERDAY • WED = TWO DAYS AGO —
    EVERY STORY HAPPENED, OR WAS FIRST REPORTED, ON 4 DECEMBER 2026

but 14 of the 38 panels are labelled THU/WED — they happened, and were
first reported, on 3 Dec (THU) / 2 Dec (WED), not 4 Dec. Jury criterion #3
verbatim: "tanpa kontradiksi atau hal yang juri tahu salah". The fix scopes
the claim: the legend now only states the day key and that each panel is
date-labelled.

Run:  python3 tests/legend_date_check.py        (exit 0 = all pass)
"""
import ast
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD_IMAGE = os.path.join(os.path.dirname(HERE), "build_image.py")

# The exact wording that shipped with the blocker (kept so the test keeps
# reproducing the failure it guards against).
OLD_NOTE = (
    "FRI = TODAY (4 DEC)  \u2022  THU = YESTERDAY  \u2022  WED = TWO DAYS AGO  \u2014  "
    "EVERY STORY HAPPENED, OR WAS FIRST REPORTED, ON 4 DECEMBER 2026"
)

# An equivalent scoped wording (per the fix order) must also pass.
ALT_SCOPED_NOTE = (
    "EACH PANEL IS DATE-LABELLED \u2014 FRI STORIES HAPPENED, "
    "OR WERE FIRST REPORTED, ON 4 DECEMBER 2026"
)

DAY_LABELS = ("FRI", "THU", "WED")


def extract_note(source):
    """Return the `note` string literal assigned in build_image.py."""
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == "note":
                    return ast.literal_eval(node.value)
    raise AssertionError("`note = ...` assignment not found in build_image.py")


def extract_panel_days(source):
    """Return the set + counts of day labels in the STORIES list."""
    start = source.index("STORIES = [")
    end = source.index("\n]\n", start)
    block = source[start:end]
    days = re.findall(r'"(FRI|THU|WED)"', block)
    counts = {d: days.count(d) for d in DAY_LABELS if d in days}
    return set(days), counts


def check_legend(note, days):
    """Return a list of contradictions between `note` and the panel days.

    `days` is the set of day labels actually used by the panels
    (e.g. {"FRI", "THU", "WED"}). An empty list means no contradiction.
    """
    issues = []
    text = " ".join(note.upper().split())
    mixed = sorted(days - {"FRI"})
    if not mixed:
        return issues  # all panels are FRI: any single-date claim is true
    # Rule 1 — universal claim: EVERY/ALL stories/panels happened, or were
    # first reported, on one date, while non-FRI panels exist.
    if re.search(
        r"\b(EVERY|ALL)\s+(STORY|STORIES|PANEL|PANELS)\b"
        r"[^—]*?\b(HAPPENED|REPORTED)\b[^—]*?"
        r"\bON\s+\d{1,2}\s+[A-Z]+\s+\d{4}\b",
        text,
    ):
        issues.append(
            "universal date claim (EVERY/ALL stories ... ON <date>) "
            "contradicted by %s panels" % "/".join(mixed)
        )
    # Rule 2 — any happened/reported + ON <date> clause must be scoped to
    # FRI; a bare date clause claims the date for every story.
    for segment in re.split(r"[—•]", text):
        if re.search(r"\b(HAPPENED|REPORTED)\b", segment) and re.search(
            r"\bON\s+\d{1,2}\s+[A-Z]+\s+\d{4}\b", segment
        ):
            if "FRI" not in segment:
                issues.append(
                    "unscoped date claim %r with %s panels present"
                    % (segment.strip(), "/".join(mixed))
                )
    return issues


def test_old_wording_fails():
    """The pre-fix wording MUST be flagged (reproduces the QA blocker)."""
    issues = check_legend(OLD_NOTE, {"FRI", "THU", "WED"})
    assert issues, "old wording was NOT flagged — regression test is blind"
    assert any("universal" in i or "unscoped" in i for i in issues), issues


def test_scoped_alternative_passes():
    """An equivalent FRI-scoped wording must pass."""
    assert check_legend(ALT_SCOPED_NOTE, {"FRI", "THU", "WED"}) == []


def test_current_wording_passes():
    """The legend actually shipped in build_image.py must pass."""
    with open(BUILD_IMAGE, encoding="utf-8") as fh:
        source = fh.read()
    note = extract_note(source)
    days, counts = extract_panel_days(source)
    # Guard against a vacuous pass: the image really does mix days.
    assert days == {"FRI", "THU", "WED"}, counts
    assert counts["THU"] + counts["WED"] == 14, counts
    assert "EVERY STORY" not in note.upper(), note
    assert "ALL STORIES" not in note.upper(), note
    issues = check_legend(note, days)
    assert not issues, "current legend contradicts panel days: %s" % issues


def test_current_note_fits_without_clipping():
    """The legend must fit the 1000 px auto-fit budget at size 13."""
    from PIL import ImageFont

    with open(BUILD_IMAGE, encoding="utf-8") as fh:
        source = fh.read()
    note = extract_note(source)
    fnt = ImageFont.truetype(
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13
    )
    width = fnt.getlength(note)
    assert width <= 1000, "legend %.1f px at size 13 — would shrink/clip" % width


TESTS = [
    test_old_wording_fails,
    test_scoped_alternative_passes,
    test_current_wording_passes,
    test_current_note_fits_without_clipping,
]


def main():
    failures = 0
    for test in TESTS:
        try:
            test()
        except AssertionError as exc:
            failures += 1
            print("FAIL %s: %s" % (test.__name__, exc))
        else:
            print("PASS %s" % test.__name__)
    print("%d/%d tests passed" % (len(TESTS) - failures, len(TESTS)))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
