def example_one(identifier, cached, matches, record):
    if not identifier or cached and matches:
        record("reject")
        return
    record("create")
    record("load")
    record("attach")


def example_two(low_quality, machine, model, record):
    if low_quality and not machine or not model:
        record("reject")
        return
    record("create")


def example_three(a, b, c, record):
    if not a and not b or not c:
        record("reject")
        return
    record("create")
