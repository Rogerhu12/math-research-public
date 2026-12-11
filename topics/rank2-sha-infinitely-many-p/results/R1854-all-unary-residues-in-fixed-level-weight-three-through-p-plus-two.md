# R1854 — All unary residues in fixed level, weight three through p plus two

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-all-unary-residues-in-fixed-level-weight-three-through-p-plus-two.md)。以下保留全部证明正文。

# All unary residues in fixed level, weight three through p plus two

Use the lattice $\mathcal L_x^+$, its element $e=(0,p)$ and the sum (5) of [the fixed-level test](../notes/2026-12-11-a-weight-three-test-on-one-fixed-level-with-all-moving-primes-removed.md), with $M=\operatorname{lcm}(16N,4a)$. Keep either $f=q$ or $f=qr$. Write $G_j$ for its **reduced** series with the extra factor $n^{2j}$ in the summand, including all terms at $j=0$. Put $d_0=(p-1)/2$.

For every $0\le j\le d_0$ the series $G_j$ is a cusp form of weight $3+2j$ on the same level $\Gamma_1(M)$ with the same character on $\Gamma_0(M)$. The direct consequence for (5) restricted to each $n^2\bmod p$ is as follows. Let $S_t$ denote that restriction to $n^2\equiv t\bmod p$, where $t=0$ or $t$ is a nonzero square. Then
$$
  \boxed{\quad
       S_t=0\text{ for a single nonzero square }t
            \quad\Longleftrightarrow\quad
       S_u=0\text{ for every nonzero square }u .
      \quad}                                                        \tag{1}
$$
The series $S_0$ separately is modular at the same fixed level in weight $p+2$. The $S_t$ for $t\ne0$ in general mix several weights.

Any nonzero $S_t$ proves $\Sha(E/\mathbf Q)[p^\infty]=0$. If one of the unit-residue series is nonzero, then all are nonzero and their first nonzero indices $m_t$ satisfy
$$
             \frac{1}{d_0}\sum_{t\in\mathbf F_p^{\times 2}}m_t
                    \le \frac{p+2}{12}
                          [\mathrm{SL}_2(\mathbf Z):\Gamma_0(M)] .  \tag{2}
$$
The same right side bounds the first nonzero index of $S_0$ whenever that series is nonzero.

## Integral harmonic projection and its last denominator

At a fixed vertex and tuple of lines use the linear form $J$ on the ternary coordinates in (5) of the fixed-level test, with its integral lift. In the four-variable rational space let $R_f=R/f$, and take $\Delta$ to be the Laplacian for the inverse matrix of this quadratic polynomial. In other words if $R_f(X)=X^{\rm t}A X$ then $\Delta=\sum (A^{-1})_{ij}\partial_i\partial_j$. Since the unary part is $a n^2/(pf)$ and $J$ is independent of $n$,
$$
                  \Delta(n^{2j}J)
                     =\frac{pf}{a}\,2j(2j-1)n^{2j-2}J .            \tag{3}
$$
Let $\ell=2j+1$. The harmonic projection is
$$
       H_\ell=
         \sum_{k=0}^j
              \frac{(-1)^k R_f^k\Delta^k(n^{2j}J)}
                    {4^k k!\,\ell(\ell-1)\cdots(\ell-k+1)} .       \tag{4}
$$
For $k=0$ the denominator is one. Indeed for homogeneous $P$ of degree $\ell-2k$ the extra term in $\Delta(R_f^kP)$ besides $R_f^k\Delta P$ is $4k(\ell-k+1)R_f^{k-1}P$ in four dimensions. The consecutive terms in (4) cancel.

Each Laplacian contributes a factor $p$ by (3), and $R_f$ itself is integral at $p$ on the whole lattice by the defining congruence. For $\ell<p$ all correction terms therefore vanish modulo $p$. When $\ell=p$, exactly one denominator factor $p$ occurs at every $k\ge1$. All terms remain integral and only $k=1$ can contribute to the reduction. Thus
$$
              \overline H_p=
                  n^{p-1}\overline J
                   -\frac{f}{2a}\,R_f n^{p-3}\overline J .          \tag{5}
$$
Indeed the coefficient before reduction is $-f(p-1)(p-2)/(4a)$.

Use these projected polynomials in the harmonic theta construction of the fixed-level test. The weight is $2+\ell$. At $p$ the old self-dual lattice remains unchanged. At $i\mid f$ the only reduction weights added to the former linear contraction are powers of $n$ and $R_f$, constant for each fixed $n,Q_0(w)$, including at the fractional indices from the Fourier transformation. The cancellation of the split shell errors and of the constant line vectors applies separately at each of these fixed parameters. The discriminant action on the harmonic components is unchanged. Consequently these integral projected sums descend after reduction to the same level and character, by exactly the finite transformations and descent of the fixed-level test.

For $\ell<p$ this proves the assertion for $G_j$. For $\ell=p$ the projected sum has reduction
$$
                     G_{d_0}-\frac{f}{2a}D G_{d_0-1},
                           \qquad D=X\,d/dX ,
$$
by (5). The second term also has weight $p+2$ at the fixed level. In fact the preceding projected lift has weight $p$ in characteristic zero. Apply the Serre derivative $D-(p/12)E_2$ to it, where $E_2$ is the standard normalized Eisenstein series of weight two. This is a cusp form of weight $p+2$, and its reduction on Fourier expansions is just $D$. The derivative intertwines the slash actions of the two weights by the transformation of $E_2$. Thus the integrality at the cusps and the reduction identities for the slashes at the moving primes are preserved, so the same fixed-level descent applies. Adding back this term proves the remaining assertion for $G_{d_0}$.

## Separating the residues

Write $A$ for the Hasse invariant of weight $p-1$ and expansion one. Then
$$
               S_0=A G_0-G_{d_0},\qquad
               S_t=\frac1{d_0}\sum_{j=1}^{d_0}t^{-j}G_j
                           \quad (t\in\mathbf F_p^{\times 2})       \tag{6}
$$
as series, by finite multiplicative orthogonality. The assertion about $S_0$ follows directly. For the second assertion one must keep the different weights in (6). The weights $3+2j$ for $1\le j\le d_0$ are pairwise distinct modulo $p-1$. The weight separation for Fourier expansions therefore shows that $S_t=0$ for a single unit $t$ implies $G_j=0$ for each of these $j$.

Here are details of weight separation. On the connected modular curve of the fixed level over $\overline{\mathbf F}_p$ take a rational Hodge frame $\omega$ regular and nonvanishing at a supersingular point and the cusp in use. Write $A=b\omega^{p-1}$. The Hasse invariant has simple zeros at supersingular points in this prime-to-$p$ fine level. For instance, pass to auxiliary level two and use the Legendre parameter $z$. The Hasse polynomial is, up to a unit,
$\sum_{u=0}^{d_0}\binom{d_0}{u}^2 z^u$, by taking the coefficient of $x^{p-1}$ in $(x(x-1)(x-z))^{d_0}$ in the Cartier calculation of the invariant differential. Its values at zero and one are nonzero by the binomial identity. Its coefficients satisfy the equation
$z(1-z)y''+(1-2z)y'-y/4=0$ in characteristic $p$ by their ratio. A multiple root away from zero and one is impossible by the lowest nonzero term at that root and the degree less than $p$. The level changes on the open moduli stack are étale. Hence adjoining $T$ with $T^{p-1}=b$ gives a field extension of degree $p-1$ by Eisenstein at the simple zero.

On that curve choose the branch at the cusp so that $T\omega$ agrees with the Tate frame, possible since the expansion of $A$ is one. The functions $G_j/(T\omega)^{3+2j}$ have the given expansions on this branch. Any vanishing sum of their expansions is a vanishing sum of rational functions. Their characters under $T\mapsto cT$, $c\in\mathbf F_p^\times$, are distinct, and this group has order prime to $p$. Each function must vanish separately. This proves weight separation and hence (1).

## Bounding the mean first index

Take the formal product over all nonzero squares of the right sides in (6). As a polynomial in the symbols $G_j$ it is invariant under $G_j\mapsto c^jG_j$ for every nonzero square $c$, since this permutes the factors. Thus every monomial occurring has sum of indices divisible by $d_0$. Its total weight is consequently congruent modulo $p-1$ to $d_0(p+2)$ and is at most that value. Multiply each monomial by the required nonnegative power of $A$ to make it of weight $d_0(p+2)$. This leaves all Fourier expansions unchanged, and every monomial has the same character, the $d_0$-th power of the original one. The product is therefore the expansion of a fixed-level form of that weight.

If one unit series is nonzero, all are, so the product has order exactly $\sum_t m_t$ by (1). The weight bound for this form gives (2). One can lift the argument by using the weight-$p-1$ normalized Eisenstein lift of $A$ and the projected and Serre derivative lifts above, then taking the norm from the auxiliary level as in the fixed-level test. All slashes over that level have the same reduction up to the common character, so the number of factors cancels in the bound. The single form $S_0$ gives its stated bound in the same way.

The implication for the usual primary follows since the proof of (1) in the fixed-level test applies at each fixed $n,Q_0(w)$ before these restrictions. In the single-prime case $S_0$ is identically zero by the sign in that test, and $G_0\ne0$ already implies simultaneous nonvanishing of every unit-residue series by (1) here. The result leaves existence of such a nonzero series on an infinite set of primes open.