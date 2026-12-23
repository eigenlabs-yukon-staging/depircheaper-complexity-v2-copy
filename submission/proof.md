# Two masked evaluations with local finite differences

This proof reconstructs the reference construction described in the public baseline metrics for `eigenlabs/depircheaper-complexity-v2/main` at `d1b3e7d`. It uses the Hamming-ball finite differences of Henzinger and Ragavan, *Two-Server Private Information Retrieval in Sublinear Time and Quasilinear Space* (ePrint 2025/2008). No novelty is claimed. The proof below uses no other submission as evidence.

## Preprocessing

For N ≥ 2, put n = ⌈log₂ N⌉. Take the least m with binom(m,⌊m/2⌋) ≥ N, let D = ⌊m/2⌋ and k = ⌊D/2⌋. Encode each index i from 1 through N by the incidence vector of the i-th D-subset E(i) of [m] in lexicographic order. We identify subsets and binary vectors. All polynomial arithmetic is over the two-element field. For database bits bᵢ use the multilinear polynomial

    f(x) = Σᵢ bᵢ ∏_{j in E(i)} xⱼ.

Each server stores its whole Boolean truth table. To construct it, initialize an array indexed by subsets with bᵢ at E(i) and zeros elsewhere. For each coordinate j in turn, for every set A containing j, XOR the entry A minus {j} into A. After processing a set of coordinates J, an entry A sums the original entries obtained by removing an arbitrary subset of A ∩ J. This follows by separating removals of the last coordinate from other removals. At the end the entry is exactly f(A).

## Query and response

Choose a uniform independent m-bit vector r. Send r to server zero and r + e to server one, where e = E(i). For its query x, each server returns f(x + A) for all subsets A of [m] of size at most k, ordered by size then lexicographically. The order is public. Each query is uniform for every i. Given the database, the state is fixed and the entire computation and reply of either server are deterministic functions of its own query. This proves perfect privacy for either view. The client retains only its fresh local state for this retrieval.

## Reconstruction

Let g(t) = f(r + t e) as a formal univariate polynomial. Its degree is at most D. Its coefficient of t^D is bᵢ since E(i) is the only indexed D-subset contained in E(i). We recover this coefficient using both replies.

For x = r or r + e, expand f(x + z) in multilinear monomials of z. The coefficient indexed by B is the sum of f(x + A) for A ⊆ B. Indeed a monomial indexed by T ⊆ B occurs 2^(|B|−|T|) times and only T = B survives modulo two. After substituting z = t e, the coefficient at degree j ≤ k is therefore

    Σ_{a=0}^j binom(D−a,j−a) · Σ_{A ⊆ E(i), |A|=a} f(x + A)    (mod 2).

The multiplicity counts j-subsets of E(i) containing A. Group the returned bits by a and XOR once per included bit. This gives the first k+1 coefficients at each of g(t) and g(1+t), using only the supplied offsets.

These are linear equations for the D+1 coefficients of g. They are consistent because g exists. A difference of solutions is divisible by t^(k+1) and by (t+1)^(k+1), hence by their product because the factors are relatively prime. Its degree is at most D < 2(k+1), so the difference vanishes. Binary Gaussian elimination recovers g and thus bᵢ. The argument works for every r, including when k = 0.

## Joint resource accounting

The central binomial coefficient is at least the average 2^m/(m+1). At m−1 it was below N, so 2^m < 2mN. In particular m = O(n) and m ≤ n + O(log n) (first use log₂ m ≤ m/2 for m ≥ 4, then substitute the linear bound). Each server stores 2^m bits plus O(poly(m)) bits for parameters and counters, and the sum for both servers is at most twice this bound. Thus S is O(2^n n). Pascal's triangle with O(m)-bit entries suffices to find m and rank or unrank subsets in polynomial time in m. During setup, generate successive D-subsets by advancing the rightmost movable element and resetting its suffix. Even O(m²) bit operations per subset suffice to update the index list and bit mask. Table initialization and the m transform passes take O(m² 2^m) bit operations including O(m)-bit addressing. Both servers together use P = O(2^n n³).

Write V = Σ_{a=0}^k binom(m,a). As k ≤ m/4, weighting each term by (1/3)^a gives V ≤ 3^(m/4)(4/3)^m. The base 4/3^(3/4) is strictly below 2^(41/50) because 2^118 < 3^75. Since m ≤ n + O(log n), the strict exponential slack absorbs any fixed polynomial in n. Thus V = O(2^((41/50)n)). Both servers together make exactly 2V table probes and communication is 2m + 2V bits. This proves the T and C claims.

The same successor procedure enumerates the offsets, without scanning all 2^m masks. Forming the table address, reading a bit and writing it to the reply costs O(m²) bit operations per offset including iteration. The client generates m random bits, forms the queries, scans both streams in offset order, tests containment and updates group parities in O(m²) bit operations per offset. Computing the binomial parities, setting up and solving the binary system, and obtaining e by unranking (subtracting block sizes from Pascal's triangle) cost only a fixed polynomial in m. This bounds both U and L by O(2^((41/50)n) n⁴). All costs are worst case with the same parameters and no client preprocessing. Dividing each envelope's base-two logarithm by n removes its polynomial factor in the limit, giving indices 41/50, 1, 41/50, 1, 41/50 in score order.
