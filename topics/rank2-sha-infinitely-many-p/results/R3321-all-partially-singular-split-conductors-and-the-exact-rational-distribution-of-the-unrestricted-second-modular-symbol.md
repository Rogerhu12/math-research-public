# R3321 — All partially singular split conductors and the exact rational distribution of the unrestricted second modular symbol

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-all-partially-singular-split-conductors-and-the-exact-rational-distribution-of-the-unrestricted-second-modular-symbol.md)。以下保留全部证明正文。

# All partially singular split conductors and the exact rational distribution of the unrestricted second modular symbol

Use $E:y^2=x^3+225$ and the [unrestricted Frobenius determinant](../notes/2026-12-13-the-complete-prime-conductor-second-symbol-is-one-fixed-semiabelian-frobenius-determinant-times-the-same-local-scalar-without-any-reduction-group-exclusions.md), retaining the same study primes. As in the [inert law](../notes/2026-12-13-an-exact-law-for-the-untrimmed-tame-symbol-at-inert-conductors-and-an-identity-between-its-densities-and-those-at-fully-split-conductors.md) put $M_q=(q-1)$ with the excluded primes removed and $J_q=M_q/\gcd(M_q,H_q(g))$. Now run over **all split** conductor primes in $K=\mathbf Q(\sqrt{-3})$. In particular use all of $q-1$ at each retained prime, even when it exceeds the exponent of the smaller invariant factor of the point group.

Fix one retained $p$, put $h=1/p$, $\epsilon=\chi_K(p)$ and $t=\ell\Sha(E/\mathbf Q)[p^\infty]$, allowing infinity. The following rational functions specify the local law:
$$
 G(T)=\frac{1-h}{1-hT},\qquad
 Z(T)=\frac{(1-h)(1-h^3T)}{(1-hT)(1-h^3T^2)}.
$$
Take the pair of probability generating functions
$$
 \begin{array}{c|c|c}
 \epsilon & M(x)& J(x)\\ \hline
  1&((1-h^2)/(1-h^2 x))^2&
            1-(1-x)/((p+1)(1-hx))\\
 -1&(1-h^4)/(1-h^4 x^2)&
            1-(p+1)(1-x)/((p^2+1)(1-hx)).
 \end{array}
$$
Define
$$
 \begin{split}
 R(T)&=(1-h)T^2 Z(T)\frac{1-M(hT^2)}{1-hT^2}\\
     &\quad+M(hT^2)
       \left((1-h)T G(T)\frac{1-J(h^2T^2)}{1-hT}+J(h^2T^2)\right),\\
 Z_+(T)&=\left(1-\frac1{p-\epsilon}\right)Z(T)
                                  +\frac{R(T)}{p-\epsilon}.
 \end{split}
$$
Conditional on $a=v_p(q-1)>0$, the exponent of $p$ in $J_q$ has law $(a-t-W)_+$ where $W$ has generating function $Z_+$. In particular for $k\ge1$ the relative natural density is
$$
             \Pr(p^k\mid J_q)=\frac{p^{-t-k}}{1-h} Z_+(h).              \tag{1}
$$
The law is independent across any finite list of distinct study primes, and the distribution of $J_q/\operatorname{rad}(J_q)$ converges in total variation with the corresponding local probabilities. The expression for $R$ includes **every** singular depth of the linear Frobenius; replacing the entire singular locus by a squared random Kummer determinant would give the wrong distribution beyond the first digit.

## The fixed alternating lattice

We recall the realization giving the symmetry needed even in the absence of an inverse to $\Phi-1$. For the fixed points in the two Poincaré extensions choose the off-diagonal lifts compatibly with the symmetry of the biextension; changing integral lifts by signs has no effect at odd order. Thus the 1-motive with two labels and two toric coordinates is self-dual under the principal polarization. In detail the maps from the label lattice and from the character lattice of the torus to the abelian variety and its dual agree via polarization; their Poincaré trivialization is symmetric by the choice just made. The resulting Tate pairing is alternating and perfect: it pairs the torus with the labels by evaluation and on the intervening graded piece is the elliptic Weil pairing. This is the polarized 1-motive construction of Deligne, *Théorie de Hodge III* (1974), §10.2, see also J. Milne, [Canonical models of (mixed) Shimura varieties and automorphic vector bundles](https://www.jmilne.org/math/articles/1990aT.pdf#page=73), IV §2, pp. 72–74. Equivalently the torsion pairing compares the two trivializations obtained by multiplying the respective division arguments in the two directions of the biextension. Interchanging them inverts the comparison; on the diagonal they agree. Perfection on the displayed graded pieces gives integral perfection. A symplectic basis respecting the filtration exists by splitting off the two torus-label hyperbolic pairs over the local ring.

Work first modulo $p^a$ on the fiber of cyclotomic determinant one. In this basis the pairing on triples is
$$
            u^t t' - t^t u' + x^t\mathcal J x',
     \qquad \mathcal J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$
Write $A$ for the elliptic Frobenius. The full matrix preserving this pairing has the shape
$$
  \begin{pmatrix}
    I & B^t\mathcal J A & C+\tfrac12 B^t\mathcal J B\\
    0 & A & B\\
    0&0&I
  \end{pmatrix},
                   \qquad C=C^t .                                    \tag{2}
$$
This follows by pairing the middle and last columns and then the last columns with each other. For fixed linear $A$, the two free matrices $B,C$ are independent uniform matrices in their respective spaces. Indeed the full translations of the two points give every $B$, and their commutators give every symmetric central matrix as in the inert law. This is valid jointly for finitely many primes, fixing any further finite linear division precision, by the scalar and translation argument there. A Frobenius orientation may multiply the determinant reading by a unit without changing its valuation.

Given $v_p(q-1)=a$, the conditional $A$ modulo $p^a$ is uniform in the norm-one Cartan by the full joint CM image. The condition at digit $a+1$ does not change uniformity because the norm is smooth and surjective on principal units at odd unramified primes. The probability of $A=I\bmod p$ is $1/(p-\epsilon)$. In every other case $A-I$ is invertible. As in the inert proof this gives the symmetric Haar determinant with generating function $Z$; one may also take the Schur complement directly in (2), since the correction to $C$ is symmetric. Thus only the identity residue class needs calculation. All subsequent Haar choices can be made over $\mathbf Z_p$ and then reduced modulo $p^a$, since only truncated valuations affect the answer.

## Reduction to two elementary divisors

On the singular locus $A+I$ is invertible. In the four-row determinant from (2), with the label columns first, subtract $B^t\mathcal J/2$ times the bottom rows from the top rows and multiply the last two columns by $2(A+I)^{-1}$. Multiplying the bottom rows by $-\mathcal J$ gives, up to a unit determinant factor,
$$
             \begin{pmatrix} C & B_0^t\\ B_0 & s S\end{pmatrix},
       \quad B_0=-\mathcal J B,\qquad
       s S=-2\mathcal J (A-I)(A+I)^{-1}.
$$
The Cayley coordinate $2(A-I)(A+I)^{-1}$ runs uniformly over the trace-zero Cartan multiples of $p$. This is a bijection in both directions at every finite depth. Choose a trace-zero generator of unit norm, for example $\sqrt{-3}$, and put $S$ equal to $-\mathcal J$ times its matrix. It is symmetric unimodular, split as a binary form if $p$ is split and anisotropic modulo $p$ otherwise: its determinant has square class $3$. Here $s$ is uniform in $p\mathbf Z_p$, independent of $B_0,C$.

Let $k_0=v_p(s)\ge1$, with mass $(1-h)h^{k_0-1}$. Almost surely $s\ne0$; eliminating the bottom block over the field shows that the desired valuation is that of
$$
                        s C - D,\qquad D=B_0^t S^{-1}B_0
$$
on taking the determinant. Indeed the two powers of $s$ cancel and $\det S$ is a unit. Write the elementary divisor valuations of $D$ as $m,m+2j$. The conditional generating function of this valuation is
$$
  \begin{cases}
       T^{2k_0}Z(T),& 1\le k_0\le m,\\
       T^{m+k_0}G(T),& m<k_0\le m+2j,\\
       T^{2m+2j},& k_0>m+2j .
  \end{cases}                                                         \tag{3}
$$
For the first case the translated symmetric matrix after scaling is Haar. For the second diagonalize the integral symmetric form by congruence (two is a unit). The first diagonal entry has exact valuation $m$, and the second Schur complement after division by $p^{k_0}$ is uniform since the second random diagonal entry is still independent. In the last case the perturbation cannot change the determinant valuation.

For the split form take hyperbolic coordinates and factor out the contents of the two rows of $B_0$. Their valuation sum has generating function $M$. The remaining two primitive rows have nonzero symmetrized product modulo $p$: the associated polynomial is twice a product of two nonzero linear forms. Thus the content exponent is exactly this sum $m$. The extra determinant exponent $j$ for the two primitive rows has $\Pr(j\ge d)=p^{1-d}/(p+1)$ for $d\ge1$, by fixing the first primitive row and counting the second coordinate of the other. It is independent of $m$ and gives $J$ as stated.

For the anisotropic form take out the common content of all four entries of $B_0$. At least one residual column is nonzero after this division, and its norm is a unit. Thus $m$ is twice the content valuation, giving the second displayed $M$. The residual primitive matrix has rank one with probability $(p-1)(p+1)^2/(p^4-1)=(p+1)/(p^2+1)$. At rank one the determinant has a unit partial derivative, so $\Pr(j\ge d)=(p+1)p^{1-d}/(p^2+1)$ for $d\ge1$. This law is again independent of $m$ and gives the other $J$. In both cases $v_p(\det D)=2v_p(\det B_0)=2m+2j$.

Sum (3) first over $k_0$. The first range contributes $(1-h)T^2 Z(T)(1-(hT^2)^m)/(1-hT^2)$. The second contributes $(hT^2)^m(1-h)T G(T)(1-(hT)^{2j})/(1-hT)$, and the last contributes $(hT^2)^m(hT)^{2j}$. Independence of $m,j$ gives exactly $R(T)$. This proves the stated mixture and, by summing the cyclotomic probabilities $1/\phi(p^{t+k+W})$, formula (1). Finally any prime factor of the radical-divided statistic requires $q=1\bmod p^2$; the same summable Brun–Titchmarsh bound and truncation as in the inert law give total variation convergence. As before, no infinitude of study primes of finite primary is inferred merely from the conditional distribution.
