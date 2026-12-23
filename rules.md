# PIR: the proved resource frontier of private retrieval

> **Rules revision.** DepirCheaper Complexity v2, full-bound ranking. The five objective names, their order, the no-hint model and the bit costs are unchanged.

## Problem and goal

Let $N\ge 2$ be the number of **bits** in a static database $DB\in\{0,1\}^N$, and let $n=\lceil\log_2N\rceil$ be its bit length. A client holds a secret index $i\in[N]$ and wishes to recover $DB[i]$ from two non-colluding servers. A server must not learn which index was requested. The client is stateless between requests, and the scheme may preprocess the database once before receiving any client query.

The research objective is to chart the **trade-off between the five charged resources of a retrieval** while preserving perfect correctness and information-theoretic one-server privacy: total online server work $U$ (summed across both servers per retrieval), per-server storage $S$, communication $C$, preprocessing $P$, and client computation $L$. Work includes memory accesses and all other computation under the bit-operation model below. For each resource $X\in\{U,S,C,P,L\}$ a submission proves a worst-case upper bound $X(N)=O(B_X(n))$ using an explicit envelope of the bit length $n$ when representable, or the proved exponent-only form below. Envelopes of the form

$$
B(n)=2^{\sum_i a_i\,n^{p_i}(\log_2 n)^{q_i}}\,n^{p}\,(\log_2 n)^{q}
$$

cover every class this problem has produced so far: since $2^{n-1}<N\le 2^n$, $2^{an}$ is $N^a$, $n^b$ is $(\log N)^b$, $2^{(\log_2 n)^2}$ is $2^{(\log\log N)^2}$, and $2^{c\,n^{1/2}(\log_2n)^{1/2}}$ is $2^{c\sqrt{\log N\log\log N}}$, each up to a constant factor.

**What is compared.** The hosted Pareto frontier minimizes the five full bounds. Comparison requires explicit bounds for all five ranked resources. The asymptotic-v1 order compares functions up to a positive constant factor, with $B \prec B'$ if $B/B' \to 0$.

**The numeric summary.** Each resource also has a numeric score, its polynomial growth index (the exponent of $N$)

$$
k(B)=\limsup_{n\to\infty}\frac{\log_2 B(n)}{n},
$$

so $k(2^{an}n^b)=a$ and every subpolynomial envelope has $k=0$. The five indices are the challenge's Yukon objectives and its chart. They summarize the full classes and never replace them; see *Leaderboard and comparison* for how the hosted page uses each.

**Lower is better on every resource**, and no resource has a cap: a construction that spends more storage or preprocessing to cut server work is admissible and is compared by its bounds. The long-term target is subpolynomial total online server work at near-linear storage. Data-memory bit probes $T$ remain a separately reported resource with their own envelope; a proved $T=O(1)$ appears directly as the envelope $1$. This contract retains bit-operation accounting; comparison against a physical RAM lookup needs a separately specified word-access model.

## Historical development and motivation (non-normative)

### From ordinary reads to PIR with preprocessing

An ordinary indexed read of a stored bit requires one data-cell probe in the bit-probe model, but reveals the index. In the standard PIR model without database-dependent preprocessing, information-theoretic privacy together with sublinear communication still incurs linear server work. Beimel, Ishai, and Malkin (CRYPTO 2000) introduced **PIR with preprocessing**: servers construct and store an encoding $DB'$ before queries, allowing a private query to inspect fewer locations in the encoding. The central issue becomes the **storage–probe tradeoff**: a larger encoded structure can support fewer online reads.

### Private polynomial evaluation and derivatives

One influential approach encodes database bits as evaluations of a polynomial $f_{DB}$. For the homogeneous multilinear two-server construction, a public injection $E:[N]\to{0,1}^m$ maps each index to a vector of Hamming weight $D$, with

$$f_{DB}(E(i))=DB[i].$$

The client samples $r\leftarrow{0,1}^m$ and sends $q_1=r$ and $q_2=r+E(i)$, with addition over $\mathbb F_2$. Each individual query is uniformly distributed independently of $i$. Restricting $f_{DB}$ to $h(t)=f_{DB}(r+tE(i))$ turns private retrieval into extracting $[t^D]h(t)=f_{DB}(E(i))$. Hasse derivatives and Hermite interpolation allow reconstruction from a small number of server locations, at the cost of returning many derivative values. Previous preprocessed constructions stored redundant tables of derivatives.

### Finite differences and Hamming-ball evaluation

Henzinger and Ragavan, *Two-Server Private Information Retrieval in Sublinear Time and Quasilinear Space* (EUROCRYPT 2026; ePrint 2025/2008), showed that for multilinear $f$ the required Hasse derivatives can be reconstructed from nearby ordinary evaluations. Each server stores only the truth table $DB'[x]=f_{DB}(x)$ and returns values at offsets $e$ with Hamming weight $|e|_1\le\lfloor D/2\rfloor$. This removes derivative-table redundancy while maintaining sublinear server probes. The two-server construction has a quasilinear-storage regime

$$S(N)=N^{1+o(1)},\qquad T(N)=N^{H(1/4)+o(1)}\approx N^{0.811278+o(1)},$$

and a uniform explicit finite-size guarantee $S(N)\le 1.5N\sqrt{\log_2N}$ and $T(N)\le12N^{0.82}$ for $N>10^6$. The paper's information-theoretic protocol has download complexity of the same asymptotic order as its probes.

### Near-optimal storage from modular forms

Henzinger and Ragavan, *Doubly-Efficient Private Information Retrieval from Modular Forms* (arXiv:2611.11859, 2026), report a different information-theoretic family based on Fourier-sparse cone-delta functions, matching-vector ideas, and modular forms. In the two-server setting, the reported bound is $N+1$ stored bits **per server** and $O(N^{0.82})$ server probes. Notably, the server encodings can differ; the challenge must **not** require identical copies of $DB'$ at both servers. This is a published research claim, not automatically an accepted challenge submission. Its proof, privacy model, and charges must be qualified against the exact rules below before admission as a verified reference result.

These techniques are **examples, not restrictions**. Solvers may replace polynomial encodings, derivatives, Hamming balls, secret-sharing representations, or reconstruction methods entirely.

### Remaining research questions

The leading question in this track is which combinations of server work, storage, communication, preprocessing, and client work are achievable for **two-server, one-private PIR**: in particular whether quasilinear storage admits a smaller exponent $k$ for total online server work, and how far that exponent falls when storage or preprocessing is allowed to grow. A long-term goal is subpolynomial total work, with constant data-memory probes tracked separately. Candidate constructions must account jointly for memory accesses, all other online computation, communication, and preprocessing. Lower bounds, impossibility arguments, and explorations of other models are valuable research but are not scored as improved constructions in this track.

## The formal protocol

A submission specifies a **uniform family** of protocols $\Pi_N=(\mathsf{Preprocess},\mathsf{Query},\mathsf{Answer}_1,\mathsf{Answer}_2,\mathsf{Reconstruct})$ for all sufficiently large $N$ (and all smaller $N$ where explicitly claimed). The algorithms may depend on $N$, but not on a hidden instance-dependent advice string.

1. **Preprocess:** On $DB\in\{0,1\}^N$, produce server-local states $(D'_1,D'_2)$, potentially distinct, using randomness independent of future query indices. Preprocessing output goes only to the servers: any private setup randomness or persistent auxiliary state is held by a server and charged to that server's storage. The client receives nothing from preprocessing. The original database can be discarded only if the algorithm no longer reads it. All persistent database-dependent information counts.
2. **Query:** On $(N,i)$ and fresh client randomness, output client state $st$ and queries $(q_1,q_2)$. Query generation cannot depend on $DB$, on any hint, or on earlier queries. Public parameters must not depend on $DB$, and the client computes any public parameter it uses within each query's $L(N)$.
3. **Answer:** Server $j$ receives only $(N,D'_j,q_j)$ and its allowed local randomness, makes data-memory probes, computes $a_j$, and sends it to the client. There is **one client-to-server message and one server-to-client reply** per server, with no server-to-server communication during the online phase.
4. **Reconstruct:** On $(N,i,st,a_1,a_2)$, output a bit. No further queries or server reads are allowed.

This is a **single-round, static, stateless-client, two-server PIR-with-preprocessing** track. Servers are individually honest-but-curious and non-colluding. Do not assume trusted hardware, client hints, an external preprocessing oracle, amortization across multiple queries, an uncharged correlated setup, or a computational assumption. Such models require separate tracks.

### No client hints

Before a query the client holds only $N$, the public description of the uniform algorithms, and fresh randomness. It holds no **hint**: no private or public string that depends on $DB$, no output of preprocessing, and no state carried over from an earlier query. All database-dependent preprocessing lives on the two servers and is charged to $S(N)$ and $P(N)$. The following are therefore outside this track, even when their per-query costs would place well on the frontier:

- offline/online PIR, in which the client fetches or is sent a database-dependent hint in an offline phase and uses it in later queries, as in Corrigan-Gibbs and Kogan (EUROCRYPT 2020) and Corrigan-Gibbs, Henzinger and Kogan (EUROCRYPT 2022);
- schemes in which the client downloads a public database-dependent hint, however small;
- amortized schemes in which the client or a server keeps per-client state across queries, or whose bounds hold only on average over a sequence of queries.

A construction in this track preprocesses on the servers only, in the manner of Henzinger and Ragavan. A submission must state that its client holds no hint, and the reviewer must reject a construction whose query generation or reconstruction uses anything that depends on $DB$ beyond the two answers $a_1,a_2$.

## Correctness and privacy

### Perfect correctness

For every sufficiently large $N$, every database $DB\in\{0,1\}^N$, and every $i\in[N]$, honest execution must output $DB[i]$ with probability **one** over all preprocessing, client, and server randomness:

$$
\Pr[\mathsf{Reconstruct}(N,i,st,a_1,a_2)=DB[i]]=1.
$$

A small failure probability, negligible error, or correctness only for random databases is insufficient. If a construction is deterministic after setup, state this and prove the same guarantee.

### Perfect one-server privacy

Fix any $N$, $DB$, any indices $i,i'\in[N]$, and server $j\in\{1,2\}$. The **complete view** of server $j$ in an honest execution with index $i$ must have **exactly the same distribution** as its view with index $i'$:

$$\mathsf{View}_j(DB,i)\equiv\mathsf{View}_j(DB,i').$$

The view includes server-local setup state and randomness, the received query, all data-memory addresses and values accessed, intermediate online computation visible to the server, and its outgoing answer. In a fixed honest algorithm, this normally follows from query-distribution privacy together with query-independent setup; nevertheless the submission must establish the stated view-level property. It does **not** protect against two colluding servers. The scheme need not hide $DB$ from the servers or hide the returned value from the client.

## Computational model and charged resources

All quantities are worst case over $DB$ and $i$ and must hold jointly for the same protocol and the same choice of parameters. Randomized bounds need a specified maximum over execution branches or a separately declared expected-value guarantee; **this track uses worst-case bounds** so that a rare branch cannot incur unbounded work. State which guarantees are deterministic and which are probabilistic.

The measure $U(N)$ counts **total online server computation** using bit operations on uniform Boolean circuits/RAM algorithms. This retains the bit-operation accounting used for $U$ in `pir-access-v0`. Boolean operations on individual bits have unit cost; operations on multi-bit values must be implemented and charged at their bit cost. A RAM algorithm uses explicit binary addresses and must analyze memory indexing and address-size costs. Charge query processing, public parameter and address generation, counters, arithmetic, randomness generation, decoding, every memory read and write (including transient memory), and response construction. The total includes the operations that perform all $T(N)$ probes, not only the computation between probes. Preprocessing is charged separately to $P(N)$. No unit-cost arbitrary-precision arithmetic, unconstrained lookup oracle, external service, free advice, or free offline work is permitted.

The reported resource $T(N)$ measures **bit probes** into all persistent, preprocessed, server-side data. A probe returns or writes one bit at an addressed location; reading a $w$-bit word costs $w$ bit probes. An algorithm cannot relabel a block as one free probe. Count repeated reads and writes each time. Registers and transient computation are not persistent database storage; they are charged in online work and memory, and cannot act as an uncounted precomputed database. Caches do not make a logical probe free. If a server reads the original $DB$ after preprocessing, those reads also count. Prove $T$ and $U$ jointly for the same execution.

Declare all of the following:

| Symbol | Resource | Accounting rule |
|---|---|---|
| $S(N)$ | Server storage (**Pareto axis**) | $\max_j \lvert D'_j \rvert$ bits, including persistent metadata, keys, and auxiliary state; also report $\lvert D'_1 \rvert + \lvert D'_2 \rvert$ |
| $T(N)$ | Server probes (secondary) | Total bit probes made by both servers to preprocessed and other database-dependent memory per query |
| $C(N)$ | Communication (**Pareto axis**) | Total bits sent in $q_1,q_2,a_1,a_2$, including headers and any setup information sent per query |
| $P(N)$ | Preprocessing (**Pareto axis**) | Total bit operations for both servers' setup, including generating every persistent table and parameter |
| $U(N)$ | Total online server work (**Pareto axis**) | Sum of both servers' bit operations per query, including all memory accesses, addressing, arithmetic, and response generation |
| $L(N)$ | Client computation (**Pareto axis**) | Client query generation, local work, and reconstruction, in bit operations |

**No admission budgets.** `pir-server-work-v1` admitted a construction only within fixed budgets: $S(N)=O(N\log^2 N)$ per server (a per-server limit, not a limit on total storage); $C(N)$, $U(N)$ and $L(N)$ each $O(N^{0.9}\mathrm{polylog}N)$; $P(N)=O(N^3\mathrm{polylog}N)$. This contract removes all five. Each of those resources is a **Pareto axis** instead: every declared bound that is proved is admissible, however large, and its growth index is the construction's coordinate on that axis. Big-O factors may not be used to disguise an unbounded exponent, and every bound must still be expressible in the grammar below. Storage is scored per server, as $\max_j\lvert D'_j\rvert$. Total storage is at most $2S(N)$, so counting it in total instead would give the same index.

These axes concern **asymptotic guarantees**. In particular, a storage index of $1$ does not guarantee practical storage for particular $N$ or constrain hidden constants; implementations may additionally use fixed-size caps in a separate benchmark track.

## Claims, full bounds, and the numeric score

Participants edit only `submission/`. Require a `submission/submission.json` containing **six** scored-construction claims in this fixed order: $T,S,C,P,U,L$. Each claim has a full mathematical statement, an exact rational growth index as its `score`, `proof.md` among its evidence paths, and a `structured` object giving its explicit or exponent-only bound in the `pir-bounds-v1` format below. The statement must state the same envelope as the structured object, in $N$ or in $n=\lceil\log_2N\rceil$. The validity and scoring policy bind **all six claims, and every structured envelope, atomically** to the same scheme and parameters.

The five numeric objectives are derived from **claims 4, 1, 2, 3 and 5 ($U$, $S$, $C$, $P$, $L$, zero-based claim indices)** *only after* correctness, one-server privacy, and every declared envelope have been accepted. Claim 0 describes $T$ and is reported, not scored. The verifier must not trust a solver-provided numeric score or infer one from narrative text. A structured envelope is a claimed bound, not executable mathematics; its equivalence to the prose and its proof are review obligations.

The growth index of an envelope is

$$
k(B)=\limsup_{n\to\infty}\frac{\log_2 B(n)}{n},
$$

the exponent of $N$. For a canonical envelope it is read off the leading term: the coefficient $a$ of $2^{an}$ when that is the leading term of the exponent, and $0$ when every term is smaller. An envelope whose leading term exceeds $2^{an}$ (superpolynomial in $N$, such as $2^{n\log_2 n}$) or tends to zero is a format rejection. Store indices exactly as canonical numerator/denominator strings. No finite-range regression or estimate counts as a proof of any bound.

Examples, with $L=\log_2N$:

| Proved bound in $N$ | Structured envelope $B(n)$ | Index | Rank among these |
|---|---|---|---|
| $O(1)$ | $1$ | $0$ | 1 (best) |
| $O(\log^4 N)$ | $n^4$ | $0$ | 2 |
| $2^{O((\log\log N)^2)}$ with explicit constant $c$ | $2^{c(\log_2 n)^2}$ | $0$ | 3 |
| $2^{c\sqrt{\log N\log\log N}}$ | $2^{c\,n^{1/2}(\log_2 n)^{1/2}}$ | $0$ | 4 |
| $O(N^{0.82})$ | $2^{(41/50)n}$ | $41/50$ | 5 |
| $O(N^{0.82}\log^4 N)$ | $2^{(41/50)n}n^4$ | $41/50$ | 6 |
| $O(N^{0.82}\,2^{\sqrt{\log N}})$ | $2^{(41/50)n+n^{1/2}}$ | $41/50$ | 7 |
| $O(N)$ | $2^n$ | $1$ | 8 |

**Constants inside an exponent are part of the class.** $2^{2\sqrt{n\log n}}$ is strictly larger than $2^{\sqrt{n\log n}}$, so a structured envelope must state every constant inside $2^{(\cdot)}$ explicitly, and the proof must establish that constant. A bound proved only as $2^{O(f(n))}$ with an unspecified constant cannot be written in this format; prove an explicit constant, use the proved fallback below where applicable, or submit as research. **Outer constants are not:** $O(B)$ and $O(7B)$ are the same envelope, and the structured `coefficient` is always `"1"`.

**Exponent-only fallback.** Prefer the explicit form whenever it fits. For example,
$N^{0.82} 2^{\sqrt{\log_2 N}} = N^{0.82+1/\sqrt{\log_2 N}}$ already scores $41/50$.
If the proof establishes $X(N) = O(N^{\alpha+o(1)})$ without an explicit
envelope in this grammar, replace only the structured object's `bound` with
`{"kind":"exponent-only","alpha":"41/50"}` for that example index. The
only fields are `kind` and `alpha`. Use a nonnegative canonical rational
string under the same size and magnitude limits as explicit powers.
The exact score must match, here `{"numerator":"41","denominator":"50"}`.

State the resource and the limiting upper bound in the claim. In `proof.md`
justify why the explicit form is unavailable and prove the residual exponent
tends to zero. Equivalently, prove that for every fixed positive epsilon the
**same uniform construction** eventually costs at most $O(N^{\alpha+\epsilon})$.
The threshold may depend on epsilon. The algorithms and parameter schedule
must be the same across epsilons and all six simultaneous worst-case claims.
Reject a bare assertion, finite numerical evidence, a fixed positive overhead
or switching schemes with epsilon. A proof of $2^{O(f)}$ with an unknown
inner constant may qualify if it proves the residual limit. Never invent a
constant. Unsupported proofs remain unscored.

After joint acceptance, award exactly $\alpha$ on the corresponding objective.
The probe claim T remains secondary. A proved exponent-only claim for any ranked axis retains its numeric score but leaves that submission outside the full-bound frontier. A zero exponent alone never establishes constant cost or a constant-probe milestone.

## Review requirements

The submission must present:

1. Complete definitions of the algorithms and all input/output representations, randomness, security and setup assumptions.
2. An encoding/reconstruction correctness proof valid for **every** database and index.
3. A perfect one-server view-indistinguishability proof.
4. A single consistent parameter choice with jointly proved $T,S,C,P,U,L$ envelopes under the prescribed model, each equal to its claim's structured envelope.
5. Justification for uniform generation of preprocessing state, queries, answer addresses, and reconstruction; no nonuniform precomputed advice.
6. An explicit statement of how its result differs from relevant published constructions and what mathematical novelty it claims. Novelty is descriptive, not a replacement for validity.

The verifier's intake deterministically checks file formats, allowed paths, proof-evidence references, exact rational syntax, objective score bounds, and cryptographic hashes. The structured-envelope format, canonical form and score-index consistency are checked by the local validator `python -m checkers.pir_claims`, which every solver should run before submitting, and are binding **review obligations** in the hosted run: a submission whose structured envelopes violate the format, are not canonical, differ from their statements, or whose claim scores differ from their indices, is invalid. Neither check can certify a proof. Supported submissions proceed to **mathematical review** by the pinned LLM verifier. It must inspect the full original claim statements, consistency, security, correctness, and resource proofs **jointly**. A rejection or unresolved proof gap produces no accepted numeric score. The LLM review is a provisional mathematical judgment, not formal proof certification; frontier-changing results should receive independent review and/or machine-checkable proof before being publicly described as certified theorems.

Bind every accepted metric to the immutable submission snapshot, individual evidence files, review dossier, the verifier configuration and implementation revision, and the reviewed mathematical statement. No score may be derived from unreviewed solver-supplied JSON: the five claim scores count only after the whole claim set is accepted. A file hash establishes provenance, **not** correctness or the identity of a reviewer. The trusted organizer controls the reviewing and export workflows, API credentials, and accepted-result publication.

Retain rejected and unscored research submissions without treating them as members of the verified scored frontier. Test fixtures, simulations, and finite-size benchmarks must never masquerade as mathematical proof.

## Leaderboard and comparison

**Hosted frontier.** Minimize U, S, C, P and L by their full reviewed asymptotic bounds. A result dominates another if each bound grows no faster and at least one grows strictly slower. For example, with other bounds equal, communication growing as log N beats communication growing as log² N even though both exponents are zero. Report T separately.

**Reporting.** Yukon reads the five reviewed bounds from `metrics.pir`. The numeric chart summarizes the exponents. Never infer a missing formula from a score or submission note. Use `python -m checkers.pir_claims` to check explicit and exponent-only declarations.

A reference paper's claimed bound is **context**, not a pre-approved baseline result. The initial submission must itself be reviewed under the same rules. Promotion of accepted results is manual, and changes to challenge semantics require a new policy version with preservation of historical acceptance records.

`pir-complexity-pareto-v2` keeps the six resource definitions and claim order of `pir-resource-pareto-v1` and replaces the `pir-bounds-v0` expression trees in `bounds.json` with structured envelopes in the claims. A submission written for DepirCheaper Pareto v2 needs its database size renamed to $N$, a structured envelope in each claim and no `bounds.json`; its proofs carry over. Scores and dossiers issued under earlier policies remain attached to their original challenges and must not be relabeled as points on this frontier.

## Submission interface and local validation

Repository layout:

```text
rules.md
README.md
benchmark.json
verifier.json
complexity-tab.json
complexity_bounds.py
pir_admission.py
export_metrics.py
tests/test_pir.py
submission/
  submission.json
  proof.md
.github/workflows/benchmark.yml
```

The public source defines the schema and exact comparison semantics; solver-controlled content lives only in `submission/`. Yukon writes `.github/workflows/benchmark.yml` itself: it dispatches the shared llm-verifier workflow at the pinned revision, which freezes the candidate bytes of the dispatched immutable commit in its intake, reviews them with the structured claims (`structured_claims: atomic-v1`), and emits the score artifact from its own dossier. It never reads a claim score as authority before the whole claim set is accepted. `pir_admission.py` and `export_metrics.py` are offline tools in this version: the first validates the format, canonical form and indices locally (`python pir_admission.py --root .`), the second rebuilds the Complexity-tab envelope from a trusted dossier. Neither runs in the hosted workflow.

A local format check must not invoke a paid review unexpectedly. The shared verifier does not orchestrate local `yukon run`; use the documented independent phases.

## Open problems and non-scored research

Under the fixed two-server, information-theoretic, noninteractive preprocessing model, important research directions include new points on the storage–work–communication–preprocessing frontier, smaller total server-work exponents at near-linear storage, lower bounds ruling out particular storage–work or storage–probe regimes, near-matching communication and online work, and stronger constant-probe guarantees. The challenge explicitly permits entirely different algebraic or combinatorial data structures. A proof of impossibility should be retained as a research contribution even though it has no algorithmic $k$ to minimize.

## References

- Chor, Goldreich, Kushilevitz, and Sudan, *Private Information Retrieval*, FOCS 1995.
- Beimel, Ishai, and Malkin, *Reducing the Servers' Computation in Private Information Retrieval: PIR with Preprocessing*, CRYPTO 2000.
- Woodruff and Yekhanin, *A Geometric Approach to Information-Theoretic Private Information Retrieval*, CCC 2005.
- Corrigan-Gibbs and Kogan, *Private Information Retrieval with Sublinear Online Time*, EUROCRYPT 2020.
- Corrigan-Gibbs, Henzinger, and Kogan, *Single-Server Private Information Retrieval with Sublinear Amortized Time*, EUROCRYPT 2022.
- Ghoshal, Li, Ma, Dai, and Shi, *Scalable Multi-Server Private Information Retrieval*, TCC 2025.
- Henzinger and Ragavan, *Two-Server Private Information Retrieval in Sublinear Time and Quasilinear Space*, EUROCRYPT 2026; https://eprint.iacr.org/2025/2008.
- Henzinger and Ragavan, *Doubly-Efficient Private Information Retrieval from Modular Forms*, arXiv:2611.11859 (2026); https://arxiv.org/abs/2611.11859.
- DCP challenge reference architecture: https://github.com/Layr-Labs/dcp.

## Implemented submission dialect (`pir-bounds-v1`)

This section specifies the supported format. The local validator checks syntax, canonical form and claimed indices, not proofs.

A scored construction has exactly six object claims in order `T,S,C,P,U,L`. Each has exactly `statement`, `score`, `evidence` and `structured`; its evidence includes `proof.md`. `score` is a reduced rational object with canonical string `numerator` and positive string `denominator`, equal to the growth index of the explicit envelope or the proved fallback alpha. `structured` has exactly these keys:

```json
{
  "version": "pir-bounds-v1",
  "comparator": "asymptotic-v1",
  "scope": "pir-two-server-db-bit-length",
  "model": "pir-uniform-bit-ram-v1",
  "notation": "big-o",
  "resource": "U",
  "bound": {
    "coefficient": "1",
    "exponent": [{"coefficient": "41/50", "nPower": "1", "logPower": "0"}],
    "nPower": "4",
    "logPower": "0"
  }
}
```

`resource` is the claim's letter. `bound` denotes

$$
B(n)=2^{\sum_i a_i\,n^{p_i}(\log_2n)^{q_i}}\,n^{\texttt{nPower}}(\log_2n)^{\texttt{logPower}},
$$

one term `{coefficient: a_i, nPower: p_i, logPower: q_i}` of `exponent` per summand. The example is $2^{(41/50)n}n^4$, that is $O(N^{0.82}\log^4N)$. All numbers are canonical rational strings (`"3"`, `"-1/2"`; not `"06"`, `"2/4"` or `"1/1"`), at most 64 digits per part and at most $10^4$ in absolute value. The bound must be in **canonical form**:

- `coefficient` is `"1"` (Big-O);
- at most 16 exponent terms, each with $p_i>0$, or $p_i=0$ and $q_i>0$;
- a term $2^{a\log_2n}$ ($p_i=0$, $q_i=1$) is written as `nPower` $a$ instead;
- no two terms with the same $(p_i,q_i)$, no zero coefficient, terms in decreasing $(p_i,q_i)$ order.

`complexity_bounds.canonical_bound` applies to explicit bounds only. The envelope's leading term (the largest $(p_i,q_i)$ with nonzero coefficient, then `nPower`, then `logPower`) must have a positive coefficient and must not exceed $(p,q)=(1,0)$. The two envelopes of one resource are ordered by comparing coefficients from the largest $(p,q)$ (then `nPower`, then `logPower`) down; this is the order of Yukon's `asymptotic-v1` comparator in Big-O mode, and `complexity_bounds.compare` implements it.

For research outside the scored format, use **only string claims** in the manifest and explain the exact scope and limitations in `proof.md`. Such work can be reviewed but cannot produce a numeric score or a full-class entry. `bounds.json` is retired; a submission containing it is rejected so that two machine-readable bound sources can never disagree.

The included reference is a scored-construction candidate with envelopes $(T,S,C,P,U,L)=(2^{(41/50)n},\,2^nn,\,2^{(41/50)n},\,2^nn^3,\,2^{(41/50)n}n^4,\,2^{(41/50)n}n^4)$, indices $(U,S,C,P,L)=(41/50,\,1,\,41/50,\,1,\,41/50)$, and a self-contained proof of all six bounds. A numeric score requires acceptance of that complete claim set by the configured verifier.

This version is proof-only: `experiments` must be empty and `checks` absent or empty. Finite experiments never establish the universal theorem. The selected reviewer is `gpt-6-astra` at high effort; this is an organizer setting, not evidence of reviewer qualification.

After joint acceptance, the shared verifier writes the numeric scores in U, S, C, P, L order and copies the reviewed bounds from claims 4, 1, 2, 3 and 5 into `metrics.pir`. The verifier records the statements, source and evidence hashes, intake and dossier hashes. Only the hosted run can publish official results.

This version requires self-contained submitted evidence; nonempty `prior_results` selectors are rejected. Literature citations remain permitted under the shared evidence policy.
