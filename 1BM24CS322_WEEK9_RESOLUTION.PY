
# First Order Logic Resolution

# Knowledge Base (CNF clauses)
clauses = [
    [("~Human", "?x"), ("Mortal", "?x")],
    [("Human", "John")]
]

# Unification function
def unify(x, y, sub):
    sub = sub.copy()

    for a, b in zip(x, y):
        if a == b:
            continue

        if a.startswith("?"):
            sub[a] = b
        elif b.startswith("?"):
            sub[b] = a
        else:
            return None

    return sub


# Apply substitution
def substitute(literal, sub):
    return tuple(sub.get(x, x) for x in literal)


# Resolution function
def resolve(c1, c2):
    resolvents = []

    for l1 in c1:
        for l2 in c2:

            # Check complementary literals
            if l1[0][0] == "~" and l1[0][1:] == l2[0]:
                pass
            elif l2[0][0] == "~" and l2[0][1:] == l1[0]:
                pass
            else:
                continue

            sub = unify(l1[1:], l2[1:], {})

            if sub is None:
                continue

            new_clause = []

            for lit in c1:
                if lit != l1:
                    new_clause.append(substitute(lit, sub))

            for lit in c2:
                if lit != l2:
                    new_clause.append(substitute(lit, sub))

            resolvents.append(new_clause)

    return resolvents


# Resolution algorithm
def resolution(clauses, goal):
    # Negate the goal and add to knowledge base
    clauses = clauses + [[("~" + goal[0],) + goal[1:]]]

    while True:
        new_clauses = []

        for i in range(len(clauses)):
            for j in range(i + 1, len(clauses)):

                resolvents = resolve(clauses[i], clauses[j])

                for r in resolvents:
                    if len(r) == 0:
                        return True

                    if r not in clauses and r not in new_clauses:
                        new_clauses.append(r)

        if not new_clauses:
            return False

        clauses.extend(new_clauses)


# Take goal from user
print("Enter goal:")
predicate = input("Predicate: ")
arguments = input("Arguments (comma separated): ").split(",")

goal = (predicate,) + tuple(x.strip() for x in arguments)

# Execute
if resolution(clauses, goal):
    print("Goal is PROVED using Resolution")
else:
    print("Goal cannot be proved using Resolution")
