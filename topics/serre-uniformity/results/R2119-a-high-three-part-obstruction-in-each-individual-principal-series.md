# A high three-part obstruction in each individual principal series

**Theorem (proved).** In the hypotheses of [the angular fibre theorem](R2119-retaining-three-power-angular-fibres-at-the-entire-actual-conductor.md) use $N=p+1$, $P=3^{v_3(N)}$, residual angular order $d$. For sufficiently large $p$,
$$
        P>C\,4^{\omega(d)}\log^7p
       \quad\Longrightarrow\quad
        e_\alpha\gg \frac{p}{4^{\omega(d)}\log^4p}                    \tag{1}
$$
for **each** $\alpha$ of index at most $p^{1/3}$ in the principal character group. Here $C$ is an absolute constant. No conductor prime is required to satisfy any previously imposed Frobenius condition, and $d=1,2$ are allowed.

## 1. The two three-adic classes

Fix $\alpha$. Use the good systems at every exponent of $\Gamma_1=\{u\in(\mathbf Z/N)^\times:u\equiv1\bmod3\}$; their common size $t$ is $O(\log p)$ by §1 of [the stacked proof](R2119-a-carmichael-bound-for-unbounded-conductors-by-stacking-principal-series.md). Take $B$ the least power of three greater than $30(1+t)^2$. In (1) we may assume $B\mid P$. Any subgroup of $\Gamma_1$ of size less than $P/B$ has trivial reduction modulo $B$. Indeed the order modulo $P$ of a principal unit $u$ with $v_3(u-1)<v_3(B)$ is $P/3^{v_3(u-1)}$ by successive cubing.

As in [the stabilizer count](R2119-a-rank-conflict-between-two-prescribed-residue-classes-of-primitive-angles.md), each nonempty incidence set is a union of at most $t$ cosets of its stabilizer. Looking at systems through one shows that ratios from systems of stabilizer size $<P/B$ occupy at most $t^2$ classes modulo $B$. Choose $v\equiv1\bmod3$ outside them and different from one modulo $B$. Between all exponents $1\bmod B$ on the left and $v\bmod B$ on the right at most $tNB/P$ systems can be common by counting incidences. Thus the fibre pairing of the cited theorem, with **all** primitive $d$-exponents and all $H$ indicators on each side, has rank at most
$$
                                 tNB/P+e_\alpha .                    \tag{2}
$$

## 2. The initial matrix with possibly trivial residual angle

Write $g_0=N/(dH)$. Besides $g_0\le108B$ we have $B\mid g_0$, since $H$ divides $P/B$. The initial pairing formulas need a check when the left and right prime-to-three angles agree. Use the integral angular lifts of (2) of the fibre theorem with the prime-to-three character and the same zero-one indicators. These functions are fixed by the multiplication subgroup $S$ of order three in the principal series. At the maximal unmarked order they therefore admit the usual orbit sums. At a wild ternary marking compute in the reduced fixed line with its same normalized pairing as there.

Every normalizer projectivity acts on $T$ as a translation or a translation composed with inversion. Its normalized norm ratio is constant ($1$ or $-1$). In any ordinary pairing against such an operator the summands are constant on each fibre of
$$
                      T\longrightarrow C_d\times C_H ,
                    \qquad x\longmapsto (\kappa(x),\varrho(x)),
$$
using characteristic-zero labels. Each fibre has size $g_0$. Even after the single division by three in the pairing the contribution is therefore zero on reduction, because $9\mid B$. This includes the horizontal terms in the norm-seven proof and all normalizer terms in the Hurwitz expansion. In the marked model the separate low dot product was normalized before this division, as in the fibre theorem.

Every off-normalizer term of the Hurwitz proof groups into left $S$ triples exactly as before, giving the coefficient four per double coset. The norm-seven proof also still gives its formula (6): $j$ acts with the same sign on $(1-\pi(j))w_{a,i}$ and its dual, and $[\sqrt{-3}]$ of order two acts by a common sign on the unprojected vectors, since all primitive exponents have the same parity when $d$ is even and the indicator has odd order. When $d$ is odd that sign is one. Thus the same bounded family of projectivities occurs, with one isolated double coset and nonzero weight at each of its directions. The formulas do not require a separate nonvanishing assumption on the projected vectors.

## 3. Sparse filtering

Before the angular transform, place the weighted edges of those projectivities in a matrix on $C_d\times C_H$ on each side, by the displayed map. The transform on $C_d$ alone is invertible in characteristic three, and the $C_H$ labels are kept as coordinates. Filter both sides by the product of the differences $1-R_r$ for $r\mid d$ prime, using translation by an element of order $r$ in $C_d$. This retains exactly the primitive $d$ frequencies in the sense of rank; at $d=1$ use the empty product. The filtered matrix thus has the rank sought in (2).

Put $S_0=2^{\omega(d)}$. On the isolated graph, the unshifted edge at a given input can meet another shifted edge only through an equation between projectivities, with at most $(g_0 S_0)^2$ pairs of lifted translations per graph. Each nonidentity equation costs at most two inputs. The only identity is the original edge by isolation of the torus double coset and trivial intersection of distinct multiplication tori. This is the same collision argument as in §3 of [the three Hurwitz double cosets](R2119-three-isolated-hurwitz-double-cosets-at-the-ramified-cubic-prime.md), with translations in the kernel of both labels on lifting. With at most $M$ graphs this leaves at least $N-2M(g_0 S_0)^2$ inputs giving a nonzero entry. A row accounts for at most $g_0$ of these inputs, and each column contains at most $M g_0 S_0^2$ nonzero entries. A column basis covers every nonzero row. Hence the rank is at least
$$
                  \frac{N}{M(g_0 S_0)^2}-2
                           \gg \frac{N}{4^{\omega(d)}\log^4p},
$$
where $4^{\omega(d)}=p^{o(1)}$ uniformly. Comparing with (2) and increasing $C$ in (1) proves the theorem.
