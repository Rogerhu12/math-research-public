# R1 — Minimal division fields for the actual geometric cofactor, and a joint information obstruction

**Proved, using the registered geometric inputs only.** No new usual-Selmer nonvanishing assertion is made. Retain precisely the E137 fixed one-motive $M=[\mathbb Z\to J]$, marked point $v$, and base $k=\mathbb Q(i,\zeta_8,\sqrt{137})$ of R112/R116 in Astra-ShaPair-053b0974-20261205. Use the full-depth image and finite-family independence in [ea01c4b6](https://github.com/Rogerhu12/math-research-public/commit/ea01c4b64d316660dde1b7e675c91a507e40e3b9), and the actual cofactor of R116 (f13ed5254cd65836c0fb99c2f655b6acda48c480). The R122 quartic trace (a8230bbdfe458d0c56af456c05819d82a420f719) has the same cofactor. Here we determine the *minimal* finite Galois information that can predict it on the nonsingular determinant-one Cartan fibres, even for arbitrary nonabelian auxiliary fields.

Write $A=\mathbb Z/p^a$, $F_{p,a}=k(M[p^a])$, $F_{p,0}=k$, and $G=G_{p,a}$ for all sufficiently large study primes, so
$
 G=\left\{\begin{pmatrix}\det c&r&z\\0&c&s\\0&0&1\end{pmatrix}:
 c\in(\mathcal O_K/p^a)^\times,\ r\in A^{1\times2},\ s\in A^{2\times1},\ z\in A\right\}.
$
Let $H$ be the unipotent kernel and $U\subset H$ the corner subgroup, identified with $A$. These are the actual Galois groups, not a statistical surrogate. Reduction mod $p^j$ is restriction to $F_{p,j}$.

## 1. Normal-subgroup congruence lemma

For *any* normal subgroup $N\triangleleft G$, let $N\cap U=p^b U$, $0\le b\le a$. Then
$
 N\subset\ker(G_{p,a}\to G_{p,b}).
 \tag{1}
$
In particular the nontrivial normal subgroups all contain the order-$p$ corner subgroup, and $b$ is exactly the largest depth whose full division field is contained in the fixed field of $N$.

Proof. For $b=0$ there is nothing to prove. Write the coordinates of $h\in H$ as $(r,s,z)$. Multiplication is $(r+r',s+s',z+z'+rs')$. If $h\in N\cap H$, commuting with arbitrary pure columns and rows gives corners $rs'$ and $-r's$ in $N\cap U$. Thus each entry of $r,s$ is in $p^b A$. The pure Cartan element $d_{-1}=\operatorname{diag}(1,-I_2,1)$ conjugates $h$ to $(-r,-s,z)$. The product of these two elements lies in $N\cap U$ with corner $2z-rs$. Since $p$ is odd, $z\in p^b A$. This proves (1) on $N\cap H$.

For arbitrary $n\in N$, the commutator with any pure column lies in $N\cap H$, since the Cartan quotient is abelian. On $H/U$ the conjugation action of $n$ is that of its Cartan component: $s'\mapsto c s'$, $r'\mapsto\det(c)r'c^{-1}$. Thus the column component of this commutator is $(c-I_2)s'$. By the preceding paragraph it is zero mod $p^b$ for every $s'$, giving $c=I_2\bmod p^b$. The commutators of $n$ with the pure Cartan elements also lie in $N\cap H$ and are therefore identity mod $p^b$. Hence the reduction of $n$, now in the unipotent group, commutes with every pure Cartan element. Commuting with $d_{-1}$ kills its row and column mod $p^b$. Commuting with a pure Cartan element of determinant $-1$ kills its corner mod $p^b$, because $-2$ is a unit. Such an element exists by surjectivity of the norm or product map. This proves (1). Conversely, a subgroup contained in the depth-$j$ reduction kernel has corner intersection contained in $p^jU$, so $j\le b$. In particular $b=a$ forces $N=1$. $\square$

## 2. Exact residual uncertainty over an arbitrary Galois field

Let $W/k$ be any finite Galois extension (no disjointness or solvability condition). Put
$
 b=\max\{j\le a:F_{p,j}\subset W\}.
$
In the compositum $F_{p,a}W$, the pure corner subgroup acting trivially on $W$ is *exactly* $p^bU$. Indeed apply (1) to $N=\operatorname{Gal}(F_{p,a}/(F_{p,a}\cap W))$; a member of $N$ lifts uniquely to a member of the joint group fixing $W$, and the converse holds by restriction.

At an auxiliary place with residue cardinality $Q\equiv1\bmod p^a$, write the actual value $Z_Q^{(Q-1)/p^a}$ additively in a fixed basis of $\mu_{p^a}$. With the R116 orientation this is
$
 d(g)=\det(1-c)z+r\,\operatorname{adj}(1-c)s .
$
Here and below we condition on $\det c=1$, and call $c$ nonsingular when $1-c$ is invertible mod $p$. On this locus multiplication by a pure corner $u$ changes $d(g)$ by exactly $\det(1-c)u$, a unit multiple of $u$. In any joint fibre over a specified Frobenius in $W$ and a specified nonsingular $c$, the value $d$ is uniform in a single coset of $p^b A$: uniformity follows from the free action of the pure $p^bU$; the coset is fixed by $W$, since $F_{p,b}\subset W$ and the cofactor polynomial reduces to depth $b$. The statement includes $b=0,a$. The orientation is chosen at a marked prime; invariant valuation/equality events are stable under simultaneous conjugation.

Consequently for *any* proposed prediction $f$ using only the Frobenius in $W$ and $c$, the proportion of correct full-depth predictions in such a fibre is zero if the predicted value disagrees with the known digits, and exactly $p^{-(a-b)}$ otherwise. More generally, a depth-$j$ prediction, $j\le a$, has success fraction at most $p^{-\max(0,j-b)}$. These are finite-group proportions, hence actual Chebotarev densities for conjugacy-invariant predictions and conditions. In particular at depth one no proper Galois subfield of $F_{p,1}$ (even augmented with arbitrary other finite Galois data not containing $F_{p,1}$) improves the uniform $1/p$ probability on a nonsingular fibre. The previous metabelian obstruction is a special case: $G_{p,1}''=U\ne1$.

## 3. Joint exact uncertainty and a density obstruction for a common model

Take any finite set $S$ of sufficiently large primes and arbitrary depths $a_p$. By ea01c4b6 the actual compositum $F=\prod_{p\in S} F_{p,a_p}$ has product Galois group over $k$. Let $W/k$ be any finite Galois extension, even one depending on $S$, and $N=\operatorname{Gal}(F/(F\cap W))$. Its projection $N_p$ to $G_{p,a_p}$ is normal; the fixed field of $N_p$ inside $F_{p,a_p}$ is precisely $F_{p,a_p}\cap W$. Define $b_p=\max\{j\le a_p:F_{p,j}\subset W\}$. Then $N_p\cap U_p=p^{b_p}U_p$ by (1). Moreover the whole corresponding **pure** corner is in $N$: choose $n\in N$ projecting to $u\in N_p\cap U_p$, and commute it with the element of the product group whose $p$-coordinate is a pure Cartan of determinant $-1$ and whose other coordinates are identity. The commutator belongs to $N$, has other coordinates identity, and $p$-corner $-2u$. As $u$ varies this gives the entire pure subgroup. The product of these pure corners acts independently in the joint group over $W$.

Thus, after specifying the Frobenius in $W$ and all Cartan coordinates, the vector of cofactors at the active primes (those with $\det c_p=1$ and $1-c_p$ invertible mod $p$) is uniform on the product of the known cosets of $p^{b_p}A_p$. This statement does not assume $W$ is disjoint from the division fields or that models at different primes are independent.

Here is a global implication for the *actual* proposed plus comparison $B_{\mathrm{Im},Q}^4=Z_Q^{\xi_Q}$ of the 286-prime note. Work at depth one, with $Q$ splitting completely in the fixed old field defining the plus conditions. The sign $\xi_Q$ is in $\{\pm1\}$, and the old sign/ray conditions can be encoded by a fixed finite Galois extension, included in $W$. Use $k$-prime densities (degree-one primes over the old completely split rational primes correspond to the rational conditions, as in ea01c4b6). Exclude a fixed finite set of study primes so the Cartan fields are independent of the fixed old field. Suppose for a finite window $S$ the angular $p$-power residue of $B_{\mathrm{Im},Q}^4$, multiplied in additive coordinates by $\xi_Q^{-1}$, is predicted from the Frobenius in a common finite Galois field $W/k$ and the Cartan coordinates for all active $p\in S$. It suffices that the predictions are correct on a comparison subset $\mathcal A$; we make no claim that such predictions actually exist. The finite old conditions and orientation must be respected. Write $S_0=\{p\in S:F_{p,1}\not\subset W\}$, and $m_p=p-1$ for split, $m_p=p+1$ for inert study primes. Then the relative upper natural density (also upper Dirichlet density) of $\mathcal A$ in the old plus family is bounded by
$
 \overline d(\mathcal A)\ \le\
 \prod_{p\in S_0}\left(1-\frac{m_p-1}{p\,m_p}\right).
 \tag{2}
$
Proof: on comparison primes all predictions must match $d_p$ at every active prime. Conditioning on $W$ and all Cartans, the fraction is at most $p^{-1}$ per active $p\in S_0$, independently by the pure-corner action just proved. Averaging over $W$ and then over Cartans is valid for an upper bound, since the latter bound depends only on Cartans. The determinant-one Cartan has $m_p$ elements out of $(p-1)m_p$, and exactly its identity is singular. In the split case the eigenvalues are $u,u^{-1}$, in the inert case the norm-one elements act by field multiplication; this proves the assertion about singularity. The Cartans are independent uniform under the fixed old conditions, by the registered disjointness theorem. The average factor is $1-(1-p^{-1})(m_p-1)/((p-1)m_p)=1-(m_p-1)/(p m_p)$. Chebotarev applies to the finite matching event, and $\mathcal A$ is a subset thereof. No Chebotarev assumption on $\mathcal A$ itself is necessary. $\square$

If $\overline d(\mathcal A)=\delta>0$ and such models exist for growing finite windows, (2) forces
$
 \sum_{p\in S,\ F_{p,1}\not\subset W}\frac1p
 \ \le\ -\log\delta+\sum_{p\in S}\frac1{p m_p}.
 \tag{3}
$
The correction sum converges. In particular a single fixed finite Galois field cannot give these predictions for every window on a positive-density comparison set. Nor can a family of common metabelian fields (even of arbitrarily large degree), because none contains $F_{p,1}$. More generally the common field must actually contain the entire nonmetabelian division field for a set of study primes with divergent reciprocal sum. Since these fields are linearly disjoint over $k$, its degree is at least $\prod_{p\in S,\ F_{p,1}\subset W}p^5(p-1)m_p$. This is a necessary information bound for such a finite Frobenius model, not an assumption on the true angular value.

## Scope and remaining gap

This strengthens the preceding metabelian-only restriction to arbitrary Galois information, gives a sharp minimal depth, and prevents a proposed fixed finite model from proving the observed equality by matching only old/ray data. It neither constructs the required angular trace nor establishes that actual Brandt values admit such a model. The R122 actual rank-four geometric trace already has the needed central response, but the original 142-state angular first moment has not been identified with it. Neither of the two original usual-Sha goals is proved. No new successful study prime is claimed. We do not infer that the conjectural comparison is false; rather a model of it must retain the full division-field information in the precise sense above.
