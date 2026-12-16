"""Verify the 1,024 one-step prime endpoints in EXAMPLE.md with exact integers."""

import hashlib
import itertools
import json
import math
from functools import cache
from pathlib import Path


if not __debug__:
    raise RuntimeError("optimized execution refused")


DIGEST = "d3cb2c5dbb44a21d59faef8c5e978f4cbad931090c1a4ba72b9ea69c85dbaaf5"
SITES = 9
START = int("35" + "333" * SITES)
COUNT = 1024
SPLITS = ((3, 3, 3), (333,), (33, 3), (3, 33))


def need(condition, message):
    if not condition:
        raise ValueError(message)


def integer(n):
    # In particular, do not admit True, 1.0 or a rounded JSON number.
    return type(n) is int


def unique(pairs):
    obj = dict(pairs)
    need(len(obj) == len(pairs), "duplicate fields")
    return obj


def reject_float(_):
    raise ValueError("non-integral JSON")


def load(raw):
    return json.loads(
        raw,
        object_pairs_hook=unique,
        parse_float=reject_float,
        parse_constant=reject_float,
    )


def lucas(table):
    """Return a memoized primality prover using full factorizations of n-1."""
    @cache
    def prime(n):
        need(integer(n) and n >= 2, "integer candidate")
        if n == 2:
            return True

        row = table.get(str(n))
        need(type(row) is list and len(row) == 2, "certificate node")
        g, factors = row
        need(
            integer(g) and 1 < g < n and type(factors) is list
            and 1 <= len(factors) <= n.bit_length(),
            "base or factor count",
        )
        need(all(integer(q) and 1 < q < n for q in factors), "integer factors")
        need(math.prod(factors) == n - 1, "factorization")
        need(pow(g, n - 1, n) == 1, "full power")
        for q in set(factors):
            prime(q)
            residue = pow(g, (n - 1) // q, n)
            need(math.gcd(residue - 1, n) == 1, "order")
        return True

    return prime


def transform(parts):
    """Factor the small input parts by trial division, preserving their order."""
    output = []
    for value in parts:
        need(integer(value) and value >= 2, "part")
        divisor = 2
        while value > 1:
            if value % divisor == 0:
                value //= divisor
                output.append(str(divisor))
            else:
                divisor += 1
    # Every part has at least one factor, with equality just for prime parts.
    need(len(output) > len(parts), "no composite block")
    return "".join(output)


def step(mask, start):
    need(integer(mask) and 0 < mask < 4**SITES, "mask")
    parts = [3, 5]
    for _ in range(SITES):
        parts.extend(SPLITS[mask % 4])
        mask //= 4
    need("".join(map(str, parts)) == str(start), "not a partition")
    return int(transform(parts))


def branches(start):
    """Check the first composite output and its 84 specified successors."""
    def word(counts):
        return "35" + "".join("333" + "7" * k for k in counts)

    initial = [1] + [0] * (SITES - 1)
    first = word(initial)
    need(int(first) == step(1, start) and int(first) % 3 == 0,
         "first nonterminal step")
    choices = set()
    for subset in itertools.combinations(range(SITES), 3):
        parts = [3, 5]
        for i, k in enumerate(initial):
            parts.extend([333] if i in subset else [3, 3, 3])
            parts.extend([7] * k)
        need("".join(map(str, parts)) == first, "disjoint split")
        result = transform(parts)
        updated = [k + (i in subset) for i, k in enumerate(initial)]
        need(result == word(updated) and int(result) % 3 == 0,
             "next nonterminal step")
        choices.add(result)
    need(len(choices) == 84, "branch count")
    return first, len(choices)


def verify(data):
    fields = {"head", "sites", "start", "cert", "edges"}
    need(type(data) is dict and set(data) == fields, "document")
    start, sites = data["start"], data["sites"]
    table, pairs = data["cert"], data["edges"]
    need(
        integer(start) and start == START and data["head"] == "35"
        and integer(sites) and sites == SITES,
        "specific starting point",
    )
    need(type(table) is dict and type(pairs) is list and len(pairs) == COUNT,
         "exact witness count")

    prime = lucas(table)
    prime(start)
    ends, masks = set(), set()
    for pair in pairs:
        need(type(pair) is list and len(pair) == 2, "edge")
        mask, endpoint = pair
        need(
            integer(mask) and integer(endpoint) and mask not in masks
            and endpoint not in ends and start != endpoint,
            "distinct integers",
        )
        need(step(mask, start) == endpoint and prime(endpoint), "one-step prime")
        ends.add(endpoint)
        masks.add(mask)

    # Every node except the base case 2 must come from a different table entry.
    nodes = prime.cache_info().currsize
    need(len(ends) == COUNT and nodes == len(table) + 1, "all certificates used")
    first, choices = branches(start)
    return dict(
        start=start, sites=sites, distinct_prime_endpoints=len(ends), depth=1,
        first_composite=first, next_choices=choices, nodes=nodes,
        example=min(ends), max_example=max(ends),
    )


if __name__ == "__main__":
    raw = Path(__file__).with_name("certificate.json").read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    need(digest == DIGEST, "certificate digest mismatch")
    print(json.dumps(dict(sha256=digest, **verify(load(raw)))))
