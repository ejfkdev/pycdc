# -*- coding: utf-8 -*-
from __future__ import print_function
# issue #30: mixed and/or short-circuit guards with an early-return body and
# reachable trailing statements. The 3.12+ TO_BOOL encoding of these guards
# used to reconstruct with inverted polarity / truncated tails. The shapes
# are exercised on 3.10+ (the POP_JUMP encoding era the fix targets); 3.9 and
# older use JUMP_IF_*_OR_POP, a different layout handled separately.
import sys

if sys.version_info >= (3, 10):
    import itertools

    def g1(identifier, cached, matches, record):
        if not identifier or cached and matches:
            record("reject")
            return
        record("create")
        record("load")
        record("attach")

    def g2(low_quality, machine, model, record):
        if low_quality and not machine or not model:
            record("reject")
            return
        record("create")

    def g3(a, b, c, record):
        if not a and b or c:
            record("reject")
            return
        record("create")

    def g4(a, b, c, record):
        if a and not b or c:
            record("reject")
            return
        record("create")

    def g5(a, b, c, record):
        if not a and not b or not c:
            record("reject")
            return
        record("create")

    def g6(a, b, c, d, record):
        if not a or b and c and d:
            record("reject")
            return
        record("create")

    def g7(a, b, c, d, record):
        if a and b or c and d:
            record("reject")
            return
        record("create")

    def g8(a, b, c, record):
        if a or not b and c:
            record("reject")
            return
        record("create")

    def run(fn, n):
        for combo in itertools.product([False, True], repeat=n):
            log = []
            fn(*(combo + (log.append,)))
            print("".join(log))

    run(g1, 3)
    run(g2, 3)
    run(g3, 3)
    run(g4, 3)
    run(g5, 3)
    run(g6, 4)
    run(g7, 4)
    run(g8, 3)
else:
    print("mixed-guard era: 3.10+")
