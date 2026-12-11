# One cubic ratio across different denominator exponents and a count independent of their number

Use [the primitive denominator theorem](R2119-a-linear-bound-in-the-primitive-logarithmic-denominator-from-one-cubic-fractional-ideal.md). Fix a sufficiently large $p\equiv1\bmod3$, the integer $B>1$ there, and an upper limit $D\ge1$. Count distinct nonintegral $J$ from all actual non-CM nonsplit-normalizer pairs at $p$ with $\operatorname{den}J=B^{pd}$ for $1\le d\le D$. Thus $B$ is not a proper power. Let $R$ be the ordinary regulator of the cyclic cubic field $F$ of conductor $p$ and $H=\log|J|$.

**Theorem.** For
$$
                  T\ge C p(1+R)\log(2pD\log(2B))                     \tag{1}
$$
with $C$ a sufficiently large absolute effective constant, the number with $H\ge T$ is at most
$$
           3^{\omega(B)}\left(\frac{p-1}{2}
                              +O\left(\frac{p^2\log p}{T}\right)\right). \tag{2}
$$
There is no multiplicative factor $D$. For each choice of the oriented ideal $\mathfrak a$ in the primitive denominator theorem, the normalized absolute values $|W|^{1/d}$ agree at **every** real embedding, for all the points counted. If $T\ge C D p\log p$ in addition to (1), then for each nonempty such ideal class of points, writing $d_*$ for the largest exponent represented, one has
\[
            \sum_{J}(d_*-d_J)\ll D p^2\log p/T .
\]
In particular only one exponent occurs there if $T\ge C D p^2\log p$ with $C$ large enough.

If one counts only $|J|\ge\operatorname{den}J$, (2) holds with **no** restriction on $d$ as soon as $T\ge C' p(1+R)\log(2p\log(2B))$. The exponent assertion then uses the corresponding additional threshold with $D$ replaced by $C''p\log^3p$.

## 1. Quotients which are actual units

Use the common character, real cusp normalization, $\sigma$, $W$ and $t$ of [the cubic unit line calculation](R2119-one-cubic-unit-line-and-a-linear-count-of-large-integral-invariants-at-a-single-prime.md), §§1–2. Its analytic expansions remain valid for all these points, since integrality was used to put $W$ in the unit lattice, and for the previous height bound. Write
$$
                 X=\log|W|,\qquad Z=\log|\sigma W| .
$$
Then
$$
       |X|\ll p^{C_1}e^{-H/p},\qquad
       |Z|\asymp p^5 H,\qquad H\ll p^2\log^2p\log(pD)\log B             \tag{3}
$$
by the two cited calculations. In particular $X\ne0$ because $W$ is real and has nontrivial ideal. The ideal identity $(W)=\mathfrak a^{dM_p}$ has at most $3^{\omega(B)}$ choices of $\mathfrak a$. In fact at a given pole, as one passes through the embeddings ordered by $\sigma$, the valuations of the ideal have the order $0,v_q(B),-v_q(B)$ up to cyclic shift. The sign order is fixed by $a_0r_1+a_1r_2=M_p/p>0$ in the primitive denominator proof.

For two points with the same oriented ideal, denoted by subscripts $1,2$, the number
$$
                         U=W_1^{d_2}W_2^{-d_1}
$$
is an ordinary unit of $F$. All its real log coordinates are $O(Dp^5\max H_i)$ by (3) and the sum-zero relation, and
$$
                        |\log|U||\ll Dp^{C_1}e^{-T/p}.
$$
If $U\ne\pm1$, the two-logarithm estimate of [R2069, §1, part four](R2069-determinant-cubic-and-quartic-units-near-quadratic-integral-height-and-depth-exclusions.md) gives
$$
               \log|\log|U||\ge
                      -C_2(1+R)\log(2+Dp^5\max H_i).
$$
Use a Gauss-reduced unit basis of $F$ and its squares, whose height product is $O(1+R)$ and whose logarithmic coordinate inverse is bounded absolutely. Apply Baker–Wüstholz to $\log|U^2|$, which is nonzero by reality. The upper bound on the heights in (3) makes the logarithmic factor $O(\log(2pD\log(2B)))$. This contradicts (1). Hence $U=\pm1$, proving the assertion on the normalized absolute values.

## 2. Counting all exponents simultaneously

In particular $\rho=X/Z$ is one common nonzero ratio for every point of this oriented ideal. Apply §§2–4 of the cubic unit line calculation to these points with this $\rho$. In that argument the height bound was used first to get a common ratio, now obtained above, and also in the estimate for the center of the height interval. The count itself after fixing the ratio uses only $|\rho|\le1$, the analytic equation and the first coefficients. Thus it applies without any change to $T$ of (1). Each $t$ determines the entire rational invariant and hence its denominator as well. This proves (2).

## 3. Control of the exponents

Fix an oriented ideal represented in the count. Let $d_*$ be the largest exponent represented, and choose a corresponding $J_*$. The coefficient $A_\lambda$ of $L$ in the second logarithm in the cubic unit line calculation equals $M_p/p$ by construction, independently of $\lambda$. Since $Z/d$ is constant and $Z=-(M_p/p) H+O(p^5\log p)$, there is a common real $u$ such that
$$
                 H=d u+O(\log p),\qquad u\ge T/(2D).
$$
Use $d_\lambda=\log^+(1/|D_\lambda|)$ for the coefficient loss of that calculation. The parameters with $d_\lambda>T/(4p)$ contribute $O(p^2\log p/T)$ points by its Jensen bound, hence contribute $O(Dp^2\log p/T)$ to the asserted sum. For each other parameter at most one point occurs and $|X|\gg\exp(-d_\lambda-H/p)$. On the other hand the equality $|X|=(d/d_*)|X_*|$ and (3) give
$$
           d_\lambda \ge (H_*-H)/p-O(\log p)
                     \ge (d_*-d)T/(2Dp)-O(\log p).
$$
For $d<d_*$ the error can be absorbed when $T\ge C D p\log p$. Summing and using $\sum d_\lambda\ll p\log p$ proves the weighted bound. It also bounds the number of distinct exponents by $1+O(\sqrt{D p^2\log p/T})$, by summing distinct nonnegative integer gaps.

Finally $|J|\ge\operatorname{den} J$ implies $d\ll p\log^3p$ by the primitive denominator theorem. Inserting this limit in (1) and the weighted estimate proves the last assertion.
