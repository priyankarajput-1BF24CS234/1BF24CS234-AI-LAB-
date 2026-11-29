
def unify(x, y, subs={}):
    if subs is None:
        subs = {}

    if x == y:
        return subs

    if isinstance(x, str) and x.islower():
        return unify_var(x, y, subs)

    if isinstance(y, str) and y.islower():
        return unify_var(y, x, subs)

    if isinstance(x, tuple) and isinstance(y, tuple):
        if x[0] != y[0] or len(x) != len(y):
            return None

        for a, b in zip(x[1:], y[1:]):
            subs = unify(a, b, subs)
            if subs is None:
                return None

        return subs

    return None


def unify_var(var, x, subs):
    if var in subs:
        return unify(subs[var], x, subs)

    if isinstance(x, str) and x in subs:
        return unify(var, subs[x], subs)

    subs[var] = x
    return subs


# Example
expr1 = ("Knows", "x", "John")
expr2 = ("Knows", "Mary", "y")

result = unify(expr1, expr2)

print("Expression 1:", expr1)
print("Expression 2:", expr2)

if result is not None:
    print("Unification Successful!")
    print("Substitution:", result)
else:
    print("Unification Failed!")
