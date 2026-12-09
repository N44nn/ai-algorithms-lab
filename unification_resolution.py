"""First-order unification with backward-chaining resolution.

Terms are lists such as ["Human", "John"]. Lowercase strings are variables,
capitalised strings are constants. Rules are (premises, conclusion), e.g.
Human(x) -> Mortal(x).
"""


def unify(x, y, theta):
    """Return a substitution that makes x and y equal, or None if impossible."""
    if theta is None:
        return None
    if x == y:
        return theta
    if isinstance(x, str) and x.islower():
        return unify_var(x, y, theta)
    if isinstance(y, str) and y.islower():
        return unify_var(y, x, theta)
    if isinstance(x, list) and isinstance(y, list) and len(x) == len(y):
        if not x:
            return theta
        return unify(x[1:], y[1:], unify(x[0], y[0], theta))
    return None


def unify_var(var, x, theta):
    if var in theta:
        return unify(theta[var], x, theta)
    if isinstance(x, str) and x in theta:
        return unify(var, theta[x], theta)
    return {**theta, var: x}


def substitute(term, theta):
    return [theta.get(t, t) if isinstance(t, str) else t for t in term]


def prove(goal, facts, rules):
    """Backward chaining: the goal holds if it matches a fact, or if it matches
    a rule's conclusion and all of that rule's premises can be proved."""
    for fact in facts:
        if unify(fact, goal, {}) is not None:
            return True
    for premises, conclusion in rules:
        theta = unify(conclusion, goal, {})
        if theta is not None and all(prove(substitute(p, theta), facts, rules) for p in premises):
            return True
    return False


if __name__ == "__main__":
    facts = [["Human", "John"]]
    rules = [([["Human", "x"]], ["Mortal", "x"])]   # Human(x) -> Mortal(x)

    for query in (["Mortal", "John"], ["Mortal", "Zeus"]):
        result = "resolved" if prove(query, facts, rules) else "could not be resolved"
        print(f"{query[0]}({query[1]}): {result}")
