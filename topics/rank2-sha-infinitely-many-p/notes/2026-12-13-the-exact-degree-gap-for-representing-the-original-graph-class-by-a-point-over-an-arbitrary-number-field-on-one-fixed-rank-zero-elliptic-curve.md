# The exact degree gap for representing the original graph class by a point over an arbitrary number field on one fixed rank-zero elliptic curve

Use the fixed quadratic twist $B$, character $\epsilon$, and twisted projective fields $F_n=K(\epsilon\,\psi_A/\bar\psi_A\bmod n)$ from the [fixed rank-zero realization](2026-12-13-one-fixed-rank-zero-quadratic-twist-receives-the-genuine-centered-graph-points-at-every-conductor-on-an-abelian-field-where-the-two-curves-are-locally-isomorphic-everywhere.md). Set $F_1=K$. For any strong split conductor $N$, interpret the centered original integer numerator $Y=Y_N^0$ as a point on $B(F_N)$. Write $d_N$ for its true order in $B(K^{\rm ab})/[N]B(K^{\rm ab})$, given by the [exact mixed denominator](2026-12-13-one-mixed-graph-on-the-original-curve-retains-every-prime-power-denominator-through-all-conductors-on-an-infinite-set.md). All fields below lie inside a fixed algebraic closure of $K$.

Let $H/K$ be **any** finite extension and $U\in B(H)$ an ordinary point such that
$$
                        U-Y\in[N]B(HK^{\rm ab}).                         \tag{1}
$$
Write $H_0=H\cap K^{\rm ab}$, $e=[H:H_0]$ and $d=d_N$. Then
$$
                    F_{\,d/\gcd(d,e)}\subseteq H_0,\qquad
                       [H:K]\ \ge\ e\varphi(d/\gcd(d,e))
                                      \ \ge\ \varphi(d).                 \tag{2}
$$
Conversely one can take $U=0$, $[H:K]=d$ and $H\cap K^{\rm ab}=K$. One such field comes from a **single ordinary CM division point of one rational linear combination of the two fixed rational basis points** on $A$. The minimum degree among all fields satisfying (1) with $U=0$ is exactly $d$.

For $d=p^k>1$, the minimum degree with $U$ allowed to vary over all $B(H)$ is either $\varphi(p^k)$ or $p^k$, with no intermediate possibility. If a field of degree less than $p^k$ works, it has degree exactly $\varphi(p^k)$ and
$$
                   H_0=F_{p^{k-a}},\qquad [H:H_0]=p^a,\qquad 0\le a<k.
                                                                         \tag{3}
$$
In this case $HK^{\rm ab}$ is the unique degree-$p^a$ intermediate field in the cyclic degree-$p^k$ genuine splitting extension over $K^{\rm ab}$. In particular a low-degree representation forces the actual division field and the abelian twisted field simultaneously. The degree test remains valid without imposing normality, any torsion-field requirement, or any height restriction on $U$.

## What the ordinary integer coefficients force

Put $G_0=G_{K^{\rm ab}}$. It acts trivially on $B[N]$ by CM. The ordinary Kummer class of $Y$ on $G_0$ is consequently an actual homomorphism $c:G_0\to B[N]$. Write $\chi_N=\epsilon\,\psi_A/\bar\psi_A\bmod N$. Relabeling the least positive integer representatives in the centered numerator gives, on the twist,
$$
                 gY-[\chi_N(g)]Y\in[N]B(K^{\rm ab})\qquad(g\in G_K).
$$
Indeed on $A$ the ratio acts on the class by its label; the trace subtracted in centering is an $N$-multiple. The twist contributes precisely the extra sign. Independence of the lift of the unit label is automatic.

Suppose (1) holds. On $G_1=G_{HK^{\rm ab}}$ the classes of $U,Y$ are the same homomorphism. Every $g\in G_H$ fixes $U$, while its action on the class of $Y$ is multiplication by $\chi_N(g)$ as just shown. The subgroup $G_1$ is normal in $G_H$ since $HK^{\rm ab}/H$ is Galois. Equivariance of Kummer on this subgroup therefore implies
$$
                        (\chi_N(g)-1)c|_{G_1}=0\qquad(g\in G_H).
$$
The index of $G_1$ in $G_0$ equals $e$ since $K^{\rm ab}/K$ is Galois. The index of $c(G_1)$ in $c(G_0)$ divides $e$, even when $G_1$ is not normal in $G_0$, by counting the preimage of $c(G_1)$. The exponent $d$ of $c(G_0)$ thus loses at most $\gcd(d,e)$ on restriction. It follows that $\chi_N$ on $G_H$ is one modulo $d/\gcd(d,e)$, proving the field inclusion. The twisted projective field at each divisor $l$ of $N$ has degree $\varphi(l)$ over $K$ by the independent full CM unit residues and the disjoint fixed twist. Multiplicativity of $\varphi$ gives (2).

For $d=p^k$ and $[H:K]<p^k$, one has $a=v_p(e)<k$ and the integer degree is divisible by $p^a\varphi(p^{k-a})=\varphi(p^k)$. There is only one such positive multiple below $p^k$. Equality forces both assertions of (3). The surviving exponent on $G_1$ is exactly $p^{k-a}$, since $H_0$ cannot contain $F_{p^{k-a+1}}$. The original image over $K^{\rm ab}$ is cyclic by the one-sided field formula below. An index-$p^a$ subgroup of $G_0$ whose image in that cyclic quotient has index $p^a$ is exactly the inverse image of its unique subgroup of that index. This gives the last field assertion.

## Exact clearing by one fixed-basis origin

Write $p^{k_p}\Vert d$ for its positive prime exponents and choose one original primitive strict opposite combination $R_p^*=r_{1,p}P_1+r_{2,p}P_2$ at each such prime. By the [one-sided field identification](2026-12-13-all-original-stickelberger-division-fields-descend-from-one-sided-unramified-strict-kummer-extensions-of-the-two-fixed-rational-points.md), the cyclic splitting field of the original $p$-part over $K^{\rm ab}$ is cut out by the opposite Kummer character of $R_p^*$ at precision $k_p$. This holds at mixed conductor as well: the mixed deletion calculation identifies the actual $p^b$-component modulo $p^b$ with the one-prime numerator times the stated deletion scalars. Each scalar valuation merely shortens that same cyclic character, to precisely $k_p$. The fixed twist is trivial over $K^{\rm ab}$. Jointly the images at the distinct primes are the full product by their coprime orders, cyclic of order $d$.

Choose integers $r_1,r_2$ by the Chinese remainder theorem lifting the entries of $R_p^*$ modulo $p^{k_p}$ simultaneously, and put $P=r_1P_1+r_2P_2$. Take
$$
                   \alpha=\prod_{p\mid d}\bar\pi_p^{\,k_p}
                       \in\mathcal O_K,\qquad [\alpha]Q=P .
$$
The ordinary isogeny has degree $d$, so $[K(Q):K]\le d$. Over $K^{\rm ab}$ its ordinary translation homomorphism gives precisely the preceding product of one-sided characters, up to coordinate units: the other isogeny factors are units on each component. Thus $K^{\rm ab}(Q)$ is the true entire splitting extension there and has degree $d$. This forces $[K(Q):K]=d$, $K(Q)\cap K^{\rm ab}=K$, and establishes (1) for $U=0$. Conversely when $U=0$ its required compositum must contain the splitting field, giving $e\ge d$. For $d=1$ use $H=K$.

Finally the infinite conductor sequence with no loss in the mixed formula can be thinned to have $\prod_p(1-1/p)>1-\eta$ for any prescribed $\eta>0$. On every conductor supported there, even allowing arbitrary points and nonabelian fields, the optimal degree is between $(1-\eta)d_N$ and $d_N$. These are quantitative bounds for the genuine class and include the possibility $d_N=1$; they do not by themselves force infinitely many nontrivial single-prime classes.