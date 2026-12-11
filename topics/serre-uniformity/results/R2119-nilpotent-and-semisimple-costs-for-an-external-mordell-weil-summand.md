# Nilpotent and semisimple costs for an external Mordell–Weil summand

Use the setting of [the higher rank alternative](R2119-a-lower-level-multiplicative-subspace-and-the-external-rank-cost-at-every-higher-level.md) with $m\ge3$, $n=p+1$ and $a=p^{m-2}$. Take one indicated auxiliary sibling type and divide all dimensions by its rank. Write $G$ for the terminal layer and $Q_m$ for the external Mordell–Weil quotient. Let $R_m$ be its rational dimension outside the $G$-invariants, and $R_m(P)$ the dimension outside the invariants of the transverse plane $P\subset G$ complementary to the nonsplit axis. Label the nonzero terminal characters by trace-zero matrices over $\mathbf F_p$ using the trace pairing and a fixed primitive $p$-th root. Nilpotent and semisimple refer to these matrices.

**Theorem.** The rational dimension outside the terminal invariants has the form
$$
                      R_m=n(p-1)a\,u+(p-1)a^2\,v,\qquad u,v\ge0            \tag{1}
$$
with $u,v$ integers, the two terms being the dimensions of the nilpotent and semisimple parts respectively. The first term is entirely nontrivial on $P$. Consequently
$$
 \dim_{\mathbf F_p}(D_m/D_m^{\rm low})\ge c_m
 \quad\text{or}\quad
 R_m\ge(p-1)a\min(n,a)
$$
in the notation of the higher rank alternative. For $m\ge4$ the second bound is $n(p-1)a$. If the first bound fails and $R_m<(p-1)a^2$, one has $R_m(P)=R_m\ge n(p-1)a$ and every nonzero terminal character is nilpotent. These assertions concern the rational quotient after removal of the marked lattice.

## 1. A deep abelian subgroup

The wild group $U_1=\operatorname{Gal}(H_m/H_1)$ is the full first principal projective subgroup modulo $p^m$. This follows from the noncyclic local hypothesis and [the full congruence filtration](R2119-the-entire-upper-ramification-filtration-above-every-noncyclic-second-projective-level.md). Write $U_i$ for its $i$-th principal subgroup, so $G=U_{m-1}$. By independence from the auxiliary group the rational multiplicity space carries this action and the action of the residual normalizer on its terminal characters. Indeed one may take the homomorphism space from the chosen rational sibling type, whose endomorphism field is $\mathbf Q_p$ by absolute simplicity modulo $p$. The marked lattice is stable under these actions.

Put $h=\lceil m/2\rceil$ and $b=m-h$. In the abelian subgroup $U_h$, multiplication on matrices $1+p^h X$ is addition in $X$ modulo $p^b$ and modulo scalars. Its characters over $\overline{\mathbf Q}_p$ have the form
$$
           \theta_B(1+p^hX)=\zeta_{p^b}^{\operatorname{tr}(BX)},\qquad
                        B\in\mathfrak{sl}_2(\mathbf Z/p^b).
$$
Use compatible roots throughout. We keep only $B$ with $\bar B\ne0$ modulo $p$. These are precisely the characters nontrivial on $G$.

The $U_1$-orbit of $\theta_B$ has size $p^{2(b-1)}$. Indeed by the trace pairing the stabilizer modulo $p^b$ is the projective centralizer of $B$ for ordinary matrix conjugation. Since $\bar B$ is nonscalar, there is a cyclic vector modulo $p$, and any lift is a cyclic vector modulo $p^b$. The full matrix centralizer therefore consists of the polynomials $x+yB$: a commuting matrix is determined by the image of the cyclic vector. Its projective elements reducing to the identity have representatives $1+yB$ with $p\mid y$, uniquely, giving $p^{b-1}$ elements in the group of order $p^{3(b-1)}$. This proves the orbit count.

For odd $m=2b+1$ the dimension of the $\theta_B$-space is divisible by $p$. Indeed $U_b$ preserves that space, and the commutator of $1+p^bX,1+p^bY$ acts on it by
$$
                        \zeta_p^{\operatorname{tr}(\bar B[X,Y])}.
$$
Choose $X,Y$ so this is nontrivial. This is possible by nondegeneracy of the trace pairing on trace-zero matrices and nonscalarity of $\bar B$. The second operator then permutes the eigenvalues of the first in cycles of length $p$, with equal multiplicities in a cycle. This proves the divisibility. For either parity it follows that the dimension on every orbit is a multiple of
$$
                          p^{2(b-1)}p^{m-2b}=a .                            \tag{2}
$$
Each orbit has fixed terminal character since the full first principal group centralizes $G$.

## 2. Nilpotent support

The nonzero nilpotent lines of trace-zero matrices correspond bijectively to the projective lines of $\mathbf F_p^2$ via their common image and kernel. The global residual rotations act transitively on those lines by the full nonsplit rotation assertion used in §2 of [the transverse rank alternative](R2119-a-transverse-rank-alternative-from-the-second-field-selmer-classes.md). The coefficient Galois group permutes the $p-1$ nonzero scalar multiples transitively. Thus all $n(p-1)$ nonzero nilpotent terminal characters occur with equal dimension, each divisible by $a$ by (2). This proves the first summand of (1). A terminal character trivial on $P$ lies on the trace-dual axis, which has only semisimple nonzero elements: the transverse plane and the nonsplit axis are orthogonal for the trace pairing. Hence all of this first summand is nontrivial on $P$.

## 3. Semisimple support

Now $\det B$ is a unit. Choose an integral trace-zero lift of $B$ and let $c$ be the class of $1+pB$ modulo $p^m$. It stabilizes $\theta_B$. Its eigenvalues on the $\theta_B$-space are all primitive $p^{m-1}$-th roots. In fact $c^{p^{m-2}}$ is represented by $1+p^{m-1} B$ modulo $p^m$, acting by $\zeta_p^{\operatorname{tr}(\bar B^2)}\ne1$. The order of $c$ divides $p^{m-1}$ by the same congruence.

For odd $m$, the eigenspaces of $c$ inside the $\theta_B$-space are themselves stable by $U_b$. Indeed for $g=1+p^bX$, $Y=cXc^{-1}$ satisfies $Y-X\equiv0\bmod p$, and
$$
                  cgc^{-1}g^{-1}\equiv 1+p^b(Y-X)\pmod{p^m}
$$
since the error is divisible by $p^{2b+1}$. This element lies in $U_h$ and has trivial $\theta_B$-value since $\operatorname{tr}(B(Y-X))=0$ by commutation with $c$. Hence the preceding commutator argument gives the factor $p$ separately in each $c$-eigenspace.

The Galois group of the coefficient field fixing $\zeta_{p^b}$ acts on these primitive eigenvalues in orbits of size $p^{m-1-b}=p^{h-1}$ and preserves the $\theta_B$-space. It follows from §1 that the total dimension of the $U_1$-orbit of this character is divisible by $a p^{h-1}$. There are $(p-1)p^{b-1}$ distinct scalar conjugates of that orbit under the coefficient Galois group. To verify this last count, if $zB$ is conjugate to $B$ by a first principal element modulo $p^b$, reduction gives $z\equiv1\bmod p$ and determinants give $z^2\equiv1\bmod p^b$. Thus $z=1\bmod p^b$. The scalar orbits have equal dimension by rationality. Multiplying gives the divisor
$$
                      a p^{h-1}(p-1)p^{b-1}=(p-1)a^2.
$$
This proves the second summand of (1). The alternatives follow immediately from (2) of the higher rank alternative, applied to the single sibling type.
