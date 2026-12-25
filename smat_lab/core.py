"""Small reference mechanisms, not a model runner. All state is in memory."""
from collections import defaultdict
from dataclasses import dataclass, field
import math


def scalar(x):
    """Booleans and infinities must not enter an objective vector."""
    return type(x) is int or (type(x) is float and math.isfinite(x))


def frontier(candidates):
    """Non-dominated labels on a single, explicit, maximize-only axis schema."""
    if not candidates:
        return set()
    axes = set(next(iter(candidates.values())))
    if not axes or not all(isinstance(k, str) and k.strip() for k in axes):
        raise ValueError("empty or unnamed objective")
    if any(set(row) != axes or not all(map(scalar, row.values()))
           for row in candidates.values()):
        raise ValueError("incomparable objectives")

    def dominates(a, b):
        return all(a[k] >= b[k] for k in axes) and any(a[k] > b[k] for k in axes)

    return {k for k, row in candidates.items()
            if not any(dominates(other, row) for other in candidates.values())}


@dataclass
class Plateau:
    """Observe only fresh verified results. Alert is advisory, not a kill signal."""
    limit: int = 3
    delta: float = 0.25
    states: dict = field(default_factory=dict, init=False)

    def __post_init__(self):
        if (type(self.limit) is not int or self.limit < 0
                or not scalar(self.delta) or self.delta < 0):
            raise ValueError("invalid alert policy")

    def observe(self, branch, score, *, valid=True, passed=False, cached=False):
        if valid is not True or cached or not self.limit:
            return False
        if passed:
            self.states.pop(branch, None)
            return False
        if not scalar(score):
            return False
        best, streak = self.states.get(branch, (None, 0))
        if best is None or score >= best + self.delta:
            best, streak = score, 0
        # The new best itself is the first observation in the new streak.
        self.states[branch] = (best, streak + 1)
        return (streak + 1) % self.limit == 0


@dataclass
class EvidenceBoard:
    """Didactic extension: invalidate a dependent draft if a premise is withdrawn.

    A reviewer supplies a verdict, not the board. No IO or external execution.
    """
    _claims: dict = field(default_factory=dict, init=False)
    _drafts: dict = field(default_factory=dict, init=False)

    def propose(self, key):
        if not key or key in self._claims:
            raise ValueError("claim must be new")
        self._claims[key] = (0, "open", None)

    def decide(self, key, verdict, receipt, *, expected):
        if verdict not in ("supported", "refuted") or not str(receipt or "").strip():
            raise ValueError("explicit verdict and receipt required")
        revision, _, _ = self._claims[key]
        if revision != expected:
            raise ValueError("stale verdict")
        self._claims[key] = (revision + 1, verdict, receipt)

    def draft(self, name, dependencies):
        deps = {k: self._claims[k][0] for k in dependencies}
        if not deps or name in self._drafts:
            raise ValueError("new draft and at least one dependency required")
        self._drafts[name] = deps

    def releasable(self, name):
        return all(self._claims[k][:2] == (v, "supported")
                   for k, v in self._drafts[name].items())


def backlog(events, watermarks):
    """Compare an invalid global-ID shortcut with a per-stream row count.

    Synthetic data only. Assume unique, increasing sequence numbers and already
    eligible events. A scheduling policy may impose additional restrictions.
    """
    maximum = defaultdict(int)
    count = last = 0
    for seq, stream in events:
        if type(seq) is not int or seq <= last:
            raise ValueError("events must be strictly increasing")
        last = seq
        maximum[stream] = seq
        count += int(seq > watermarks.get(stream, 0))
    return {"gap_estimate": sum(max(0, v - watermarks.get(k, 0))
                                for k, v in maximum.items()), "row_count": count}
