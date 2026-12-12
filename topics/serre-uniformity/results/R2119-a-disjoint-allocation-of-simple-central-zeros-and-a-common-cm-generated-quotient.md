# Disjoint simple central zeros for small CM traces and a common quotient

Let $J_p=\operatorname{Jac}(X_{\rm ns}^+(p))$, $g=\dim J_p$, and $X=p/\log p$. Use the fundamental discriminants $-D$, maximal-order normalizer CM divisors $Z_D$, classes $z_D=[Z_D-h_D c]$ and inertia orders of [the weighted inertia inequality](R2119-nearly-linear-simultaneous-cm-rank-and-a-weighted-inertia-inequality.md). Here $c$ is any geometric cusp and the classes are rationalized.

**Theorem (proved).** For every sufficiently large prime $p$ there is a family of $\gg p/\log p$ distinct $D\in[X/2,X]$, squarefree, $3\bmod4$ and inert in the sense $(-D/p)=-1$, such that **each** $D$ can be assigned
$$
                            \gg \frac{(\log p)^2}{\log\log p}
$$
distinct normalized complex newforms in the spectrum of $J_p$, with no form assigned twice anywhere, for which the projection of $z_D$ is nonzero and
$$
                     L'(f,1)L(f\otimes\chi_{-D},1)\ne0 .
$$
All assigned forms have inertia order greater than $c_0\log p$ for an absolute $c_0>0$. The constants are effective. Different coefficient embeddings count as different forms.

There is one rational Hecke quotient $A$ of $J_p$ up to isogeny with
$$
              \operatorname{rank} A(\mathbf Q)=\dim A
                    \gg \frac{p\log p}{\log\log p},
$$
generated after rationalization over its good-Hecke algebra by a single class
$$
                        z=\sum_D a_D[B_2 Z_D],\qquad
                 0\le a_D\le g,\quad a_D\in\mathbf Z,\quad B_2=T_2-3 .
$$
For each rational point $P$ of this same normalizer curve, the projection of $[P-c]$ is $b_P z$ with a unique $b_P$ in the rational Hecke algebra acting faithfully on $A$.

## Proof

For a subfamily $\mathcal B$ of the family in the weighted inequality, put $b=\#\mathcal B$ and take $t_d$ there for this subfamily. If $b\ge8$, that inequality gives
$$
                 \sum_{s,d}c_d(\log s)t_d
                      \ge (1/2-o(1))b\log p .
$$
Here $s$ runs over prime divisors of $p-1$ and $d$ over its own list $\mathcal D_s$. The total weight $c_d\log s$ for $d\le H$ is at most $\sum_{s^j\le H}\log s+O(1)\ll H$ by the Chebyshev bound. This includes the exceptional dyadic lists since the only weight two is at $d=2$. As $t_d\le b$, taking $H=c_0\log p$ with $c_0$ small leaves $\gg b\log p$ on larger orders. On those orders
$$
                \frac{D_d}{c_d\log s}\gg\frac{\log p}{\log\log p},
               \qquad D_d=[\mathbf Q(\zeta_d+\zeta_d^{-1}):\mathbf Q],
$$
since $d$ is a prime power, $\varphi(d)\ge d/2$ and $\log s\le\log d$.

Join each $D$ to every normalized form of these larger listed orders on which $z_D$ has nonzero projection. Each such edge gives the two nonvanishings by [the disjoint simple zero theorem, §5](R2119-many-disjoint-simple-central-zeros-at-each-individual-inertia-label.md). For any $\mathcal B$ with $b\ge8$ the number of neighbours is at least $\sum_{d>H}D_d t_d\gg b(\log p)^2/\log\log p$, since the projection rank is bounded by the number of nonzero coordinates in those rank-one systems, and different labels are disjoint. Let $K$ be the integer part of a sufficiently small positive constant times $(\log p)^2/\log\log p$. Remove a subset of largest cardinality among the subsets having fewer than $K$ times their size in neighbours, or nothing if there is none. At most seven are removed. Any deficient subset of the remaining family would give a larger one by union, using subadditivity of the neighbour count. Hall's theorem applied to $K$ copies of each remaining member now gives the assignment.

For $A$ take the product of the factors of the assigned systems together with their full Galois orbits, with no repetition. As in [the CM-generated quotient theorem](R2119-one-cm-generator-for-a-large-rank-one-quotient-at-every-prime.md), Gross–Zagier, the Kolyvagin–Logachev rank assertion there and multiplicity one give a line over the Hecke field on every factor. For every selected orbit at least one $B_2 Z_D$ has nonzero projection since $B_2$ is invertible there and $[B_2 Z_D]=B_2 z_D$ after rationalization. The vanishing of the indicated linear combination on any one factor therefore excludes at most a fraction $1/(g+1)$ of the grid of coefficients, by fixing all but one coordinate. There are at most $g$ factors, so some grid point is nonzero on every factor. The product of the fields acts faithfully and the generator spans the product of the lines. This proves the last assertion by rationality of $[P-c]$ modulo torsion as in the cited theorem. Neither nonvanishing of a particular coordinate of $b_P$ nor any bound for its denominator is inferred here.
