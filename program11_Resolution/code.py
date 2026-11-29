
def resolve(ci, cj):
    resolvents = []

    for literal in ci:
        opposite = literal[1:] if literal.startswith('~') else '~' + literal

        if opposite in cj:
            new_clause = (ci - {literal}) | (cj - {opposite})

            # Remove tautological clauses
            if not any(
                (x[1:] if x.startswith('~') else '~' + x) in new_clause
                for x in new_clause
            ):
                resolvents.append(new_clause)

    return resolvents


def resolution(kb, query):
    clauses = [set(c) for c in kb]

    # Negate the query and add it to KB
    negated_query = '~' + query
    clauses.append({negated_query})

    print("Initial Clauses:", clauses)

    while True:
        new = []

        for i in range(len(clauses)):
            for j in range(i + 1, len(clauses)):

                resolvents = resolve(clauses[i], clauses[j])

                for clause in resolvents:

                    if len(clause) == 0:
                        print("Derived empty clause: {}")
                        return True

                    if clause not in clauses and clause not in new:
                        new.append(clause)

        if not new:
            return False

        print("New Clauses:", new)
        clauses.extend(new)


# Knowledge Base in CNF
kb = [
    {'~P', 'Q'},    # P -> Q
    {'~Q', 'R'},    # Q -> R
    {'P'}           # P is true
]

query = 'R'

print("Knowledge Base:", kb)
print("Query:", query)

if resolution(kb, query):
    print("\nResult: Query is Proved!")
else:
    print("\nResult: Query Cannot Be Proved!")
