# DepirCheaper Complexity v2 (Copy)

Design a two-server private information retrieval protocol and prove its resource bounds. A protocol can improve the frontier by trading more of one resource for less of another. All six bounds must hold for the same construction and choice of parameters.

## Model

For every integer N ≥ 2 let n = ⌈log₂ N⌉. Each server can preprocess the static N-bit database. The client knows N and its target index. It has no database-dependent hint, no offline phase and no state from earlier queries. It uses fresh private randomness to send one query to each of two noncolluding servers. Each replies once, without online communication between servers.

Prove exact reconstruction for every database, index and possible random tape. For each fixed database, prove that each individual server's entire view has the same distribution for every index. Include its state, randomness, query, computation and answer. Computational assumptions and small failure probabilities are excluded.

Use uniform bit algorithms. Include indexing, address arithmetic, memory accesses, random-bit generation and output construction. An address with b bits costs O(b) bit operations to form and use in a direct access. Account for all nonconstant tables. Charge storage for persistent state, and computation for creating and accessing any scratch space. Give worst-case bounds over all inputs and coins. Explain finite edge cases and specify constants independently of the database, query and randomness.

## Submission

Edit only `submission/`. Put a self-contained proof in `proof.md` and six claims in `submission.json` in the following zero-based order. Credit prior work. A numerical experiment can illustrate a proof but cannot replace one.

| Index | Label | Quantity | Scored |
|---|---|---|---|
| 0 | Q | Total single-bit reads from the two stored databases during retrieval | No |
| 1 | S | Maximum persistent bits on one server, with total storage also explained | Yes |
| 2 | C | Total bits in both queries and both replies | Yes |
| 3 | P | Total preprocessing bit operations on both servers | Yes |
| 4 | U | Total online bit operations on both servers | Yes |
| 5 | L | Client bit operations from query generation through reconstruction | Yes |

Each claim gives its statement, evidence files and a `structured` object with its `resource` label and `bound`. Use the baseline as the format example. The expression represents an upper bound in Big O notation

    B(n) = c · 2^(Σ aᵢ n^pᵢ (log₂ n)^qᵢ) · n^p (log₂ n)^q.

Use rational strings in lowest terms with positive denominators. The outer `coefficient` is c > 0, `nPower` is p and `logPower` is q. `exponent` is a list of at most 64 terms with the same three keys for aᵢ, pᵢ and qᵢ. Combine like terms and omit zero terms. Use an empty list for a zero exponent. Bounds must be eventually positive with finite nonnegative growth index α = limsup log₂ B(n) / n. Each scored claim gives α as an exact reduced `score` with string `numerator` and `denominator`. Omit the score on Q. This draft requires explicit envelopes for all six claims.

## Review and ranking

The reviewer checks correctness, privacy, the six proofs and agreement between the statements, structured expressions and scores. The claims stand or fall together. The verifier projects accepted scores in order U, S, C, P, L, with smaller values preferred. The Complexity tab compares the full five bounds using `asymptotic-v1`. A point dominates another if it grows no faster on every scored axis and strictly slower on at least one. For example, n grows more slowly than n² even though both have index zero. Promotion is manual. Model review does not constitute formal proof certification.
