from types import SimpleNamespace
from pathlib import Path
import yaml
from src.utils import build_food_map, make_phase_plans, summarize


def test_plan():
    s = SimpleNamespace(**yaml.safe_load(Path("config/config.yaml").read_text(encoding="utf8"))["task"])
    labels = build_food_map(s, 999)
    assert len(set(labels.values())) == 12
    assert build_food_map(s, 998)["A"] != labels["A"]
    blocks = [make_phase_plans(s, phase, labels, s.random_seed) for phase in s.phase_order]
    assert list(map(len, blocks)) == [16,6,15,21,8]
    assert sorted(p.cue_roles[0] for p in blocks[-1]) == list("ABCDEFGH")
    assert sum(p.condition_id == "ab_pos" for p in blocks[3]) == 6


def test_missing_controls_and_zero():
    rows = [dict(is_test=True, cue_roles=r, causal_rating=v) for r,v in zip("BCD", [0,5,7])]
    assert summarize(rows)["blocking_score"] == 6
    assert summarize(rows[:2])["blocking_score"] is None
    assert summarize(rows)["prediction_accuracy"] is None
