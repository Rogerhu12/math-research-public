# R2735 — Independent specialization of the original diagonal and all high-rank starred exterior directions at every tame depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-independent-specialization-of-the-original-diagonal-and-all-high-rank-starred-exterior-directions-at-every-tame-depth.md)。以下保留全部证明正文。

# Independent specialization of the original diagonal and all high-rank starred exterior directions at every tame depth

Put $K=\mathbf Q(\sqrt{-3})$, $A=E_{225}$ and $B=E_{2025}$. Use the marking and Artin logarithm of [the original integer table](../notes/2026-12-11-one-fixed-integer-brandt-table-and-a-product-of-residue-directions-detecting-every-usual-primary.md). A strong-ray prime has a generator $\pi\equiv1\bmod720\mathcal O_K$. For a strong row $q$ write $U_q=W_q^{a_q(A)-2}$ for the global starred angular lift of [the exterior Kummer rank theorem](../notes/2026-12-12-near-linear-exterior-kummer-rank-on-the-original-star-eligible-prime-rows-for-almost-all-moving-study-primes.md). Fix representatives in $K^\times$. Their sixth-root ambiguities have zero logarithm at the study primes below.

Fix $0<\epsilon<1/20$, $X^{2/5+\epsilon}\le T\le X^{1/2-\epsilon}$ and $B_0>0$. For sufficiently large $X$, outside $O_{\epsilon,B_0}(T/\log^{B_0} X)$ primes $t\in[T,2T]$ one can choose distinct strong rows $q_i\in(X,2X]$, $1\le i\le d$, with
$$
 t\parallel q_i-1,\qquad t\nmid a_{q_i}(A)-2,\qquad
 d\gg_\epsilon X/(t\log^3 X).
$$
For every $h\ge1$ put $m=t^h$, $R=\mathbf Z/m$. For every $z\in R$ and $(b_i)\in R^d$ there is a positive-density set of strong primes $s$ admitting markings with
$$
 \begin{split}
 v_t(s-1)&=h,\qquad \psi_A(\mathfrak s)\equiv-1\bmod m,\\
 H_{{\rm int},s}(P_2,\sqrt{-3}P_1)&=z,\qquad
       \ell_s(Z_s^*)=(32d_0/k)c(t)z\quad\bmod m,\\
 \ell_s(U_{q_i}\bmod\mathfrak s)&=b_i\quad(1\le i\le d).
 \end{split}                                                     \tag{1}
$$
At that same place every element of $K^\times$ supported on ideals of norm at most $\sqrt{3X}$ has zero logarithm modulo $m$. In particular all the [short representatives](../notes/2026-12-12-every-split-angular-product-from-periodic-directions-of-norm-at-most-the-square-root-of-three-halves-times-the-prime.md) of these $q_i$ reduce to $m$th powers. The rows are independent of $h$. The density is for fixed $X,t,h$ and prescriptions. Equation (1) includes $z=0$ and remains valid when $c(t)=0$.

## The common base field

Fix a finite Galois field $F/\mathbf Q$ containing the old ray field, the cubic field and the field of the marked points and compact Poincaré lift. Use $F_a=F(A[a])$ and let $H_m/F_m$ be the marked Heisenberg field of [the directed product, Sections 3–4](../notes/2026-12-11-the-directed-norm-one-product-and-independence-from-any-fixed-list-of-algebraic-units.md). For sufficiently large $t$ the torsion image over $F$ is $(\mathcal O_K/a)^\times$ for $a=m,mt$. Over $F_m$ the Heisenberg group has abelianization $A[m]^2$ and center $\mu_m$. Conjugation by a lift of a rational CM scalar $u$ acts by $u$ on the former and by $u^2$ on the latter. The field is unramified outside $t$ and fixed old primes, by good reduction and the integral divisions in its construction.

Let $C_m/F_m$ adjoin $m$th roots of generators of the group of short elements in the theorem. This group is finitely generated since $K$ has class number one and finite unit group. The radicands are in $K$, so $C_m/F$ is Galois with abelian relative group over $F_m$. Conjugation by a lift of $u$ on this relative group is multiplication by $u^2$, the cyclotomic action. For $u=-1$ this is the identity, whereas its action on the Heisenberg abelianization is $-1$. An abelian common quotient of odd order must vanish. Thus
$$
   H_m\cap C_m=F_m,\qquad
    {\rm Gal}(H_mC_m/F_m)={\rm Gal}(H_m/F_m)\times{\rm Gal}(C_m/F_m).
                                                                    \tag{2}
$$
Also $H_mC_m\cap F_{mt}=F_m$. Indeed the common quotient over $F_m$ is abelian, with trivial scalar action because $F_{mt}/F$ is abelian. On the abelianization in (2) a lift of $u=2$ acts by $2$ and $4$ on the two factors. Subtracting the identity is invertible on each when $t>3$. Put $L=H_mC_m F_{mt}$.

## Exterior minors retain every digit

From the proof of the exterior rank theorem, choose rows and oriented split prime columns with a $d$-rowed valuation minor on the $U_{q_i}$ which is a unit modulo $t$. The block minors there use $v_{(\rho)}Q_q$. Conversion to $W_q$ multiplies these valuations by $\pm1/3$, a unit at $t$, by $W_q^{12}=Q_q^{\pm4}$. The row star multiplier is invertible by eligibility. All column norms are comparable to $X$ and exceed $\sqrt{3X}$. For large $X$ they are different from $t$ and are unramified in $L/K$. For $C_m$ this follows because all radicands are units at those columns and $m$ is prime to their residue characteristics. The other fields are unramified there by construction.

At one prime over each column in $L$ the same matrix gives the valuations since the ramification index is one. Therefore
$$
     \prod_i U_{q_i}^{e_i}\in L^{\times m}
                    \quad\Longrightarrow\quad e_i\equiv0\bmod m
                    \quad(1\le i\le d).
$$
The minor works at every $h$. Since $\mu_m\subset L$, Kummer duality gives
$$
       {\rm Gal}\big(L(U_{q_i}^{1/m}:1\le i\le d)/L\big)
                        ={\rm Hom}(R^d,\mu_m).                        \tag{3}
$$

## A Frobenius with exact depth

In $H_mC_m/F$ take an involution $\tau_0$ lifting $-1$ on $A[m]$. It exists by raising a lift to a suitable odd $t$-power. It fixes $\mu_m$ and all chosen short radicals since it fixes their $m$th powers and has order two. Its Kummer coordinate for the marked compact lift is zero in coinvariants by averaging. Multiplication by a central element of $\operatorname{Gal}(H_m/F_m)$, trivial on $C_m$ by (2), translates this coordinate by any member of $\mu_m$. Indeed Frobenius minus one is invertible on the elliptic quotient $A[m]$, and the torus maps isomorphically onto the coinvariants of the semiabelian $m$-torsion. The fixed denominator of the rational compact lift is a unit at $t$. With one common index on $\mu_m$ this gives any prescribed $z$ for the compact pairing, including nonprimitive values.

On $F_{mt}$ choose the scalar $-1+m$ on $A[mt]$. Its reduction on $A[m]$ is $-1$, and its determinant is $1-2m\bmod mt$. By the intersection proved above the actions extend to $L$. Any lift of this element to the field of (3) fixes all $U_{q_i}$ and $\mu_m$ and has well-defined radical ratios. Multiplication by (3) translates these independently. Fix a primitive root indexing $\mu_m$. At degree-one arithmetic Frobenius the ratios give $\ell_s(U_{q_i})$ with that index, so precisely one lift in the fiber has the specified vector. An auxiliary generator inducing that index exists by cyclicity of $\mathbf F_s^\times$.

Chebotarev over $F$ realizes the resulting element at degree-one primes of positive density with a chosen prolongation. On passing to rational primes the existential marked condition still has positive density by taking conjugacy classes in a normal closure. Such primes split in the old ray and cubic fields, have $s\equiv1-2m\bmod mt$ and have all three elliptic Frobenius multipliers equal to $-1\bmod m$. Both $a_s(B)-2$ and $a_s(A)-2$ are $-4\bmod m$. Formula (8) of the original table, multiplied by the star exponent, gives the middle equality of (1).

Thus the off-diagonal logarithms can all be units while the genuine diagonal logarithm is zero, even with the full short group killed. Deducing nonvanishing of $c(t)$ from these classes still requires a relation at the indexing prime of a row.
