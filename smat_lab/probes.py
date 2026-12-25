"""Synthetic counterexamples. They do not replay the historical subjects."""
from .core import EvidenceBoard, Plateau, backlog, frontier


def spaced_sources(times, gap):
    """A witness set, not merely the number of eligible events."""
    chosen = []
    for t in sorted(times):
        if not chosen or t - chosen[-1] >= gap:
            chosen.append(t)
    return chosen


def run():
    # Two workers can both be correct about their local evidence while a draft
    # based on a superseded interpretation is not safe to release.
    data = backlog([(1, "x"), (2, "y"), (3, "x"), (4, "y")], {"x": 1, "y": 2})
    board = EvidenceBoard()
    board.propose("gap-is-count")
    board.draft("early", ["gap-is-count"])
    board.decide("gap-is-count", "refuted", "interleaved-events", expected=0)
    board.propose("count-rows")
    board.decide("count-rows", "supported", "stream-filter", expected=0)
    board.draft("revised", ["count-rows"])
    p = Plateau()
    scores = [60, 60.1, 60.2, 62]
    alternatives = {"fast": {"coverage": 2, "slack": 9},
                    "careful": {"coverage": 3, "slack": 4},
                    "redundant": {"coverage": 1, "slack": 2}}
    return {"synthetic_only": True, "interleaving": data,
            "early_draft_releasable": board.releasable("early"),
            "revised_draft_releasable": board.releasable("revised"),
            "non_dominated": sorted(frontier(alternatives)),
            "alerts_at_steps": [i for i, x in enumerate(scores, 1) if p.observe("a", x)],
            "eligible_times": spaced_sources([0, 3599, 3600], 3600)}
