
# Forward Chaining in First Order Logic with Goal

# Initial facts
facts = {
    ("Human", "John"),
    ("Human", "Mary"),
    ("Parent", "John", "Alice"),
    ("Parent", "Mary", "Bob")
}

# Rules
rules = [
    {
        "conditions": [("Human", "?x")],
        "conclusion": ("Mortal", "?x")
    },
    {
        "conditions": [
            ("Parent", "?x", "?y"),
            ("Human", "?x")
        ],
        "conclusion": ("Ancestor", "?x", "?y")
    }
]

# Matching function
def match(pattern, fact, substitution):
    if pattern[0] != fact[0]:
        return None

    sub = substitution.copy()

    for p, f in zip(pattern[1:], fact[1:]):
        if p.startswith("?"):
            if p in sub and sub[p] != f:
                return None
            sub[p] = f
        elif p != f:
            return None

    return sub


# Forward chaining with goal checking
def forward_chaining(facts, rules, goal):
    inferred = set(facts)

    while True:

        # Check whether goal is present
        for fact in inferred:
            if match(goal, fact, {}) is not None:
                return True

        new_facts = set()

        for rule in rules:
            substitutions = [{}]

            for condition in rule["conditions"]:
                updated = []

                for sub in substitutions:
                    for fact in inferred:
                        result = match(condition, fact, sub)

                        if result is not None:
                            updated.append(result)

                substitutions = updated

            for sub in substitutions:
                conclusion = tuple(
                    sub.get(x, x) if x.startswith("?") else x
                    for x in rule["conclusion"]
                )

                if conclusion not in inferred:
                    new_facts.add(conclusion)

        if not new_facts:
            break

        inferred.update(new_facts)

    return False


# Take goal from user
print("Enter goal:")
predicate = input("Predicate: ")
arguments = input("Arguments (comma separated): ").split(",")

goal = tuple([predicate] + [x.strip() for x in arguments])

# Execute
if forward_chaining(facts, rules, goal):
    print("Goal is PROVED using Forward Chaining")
else:
    print("Goal cannot be proved using Forward Chaining")
