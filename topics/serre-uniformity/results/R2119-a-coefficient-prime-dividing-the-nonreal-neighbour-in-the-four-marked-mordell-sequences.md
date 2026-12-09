# A coefficient prime dividing the nonreal neighbour in the four marked Mordell sequences

Fix $d\in\{19,43,67,163\}$, $k=\mathbf Q(\sqrt{-d})$, $K_0=\mathbf Q(\zeta)$, where $\zeta^2+\zeta+1=0$, and $\mathcal O=\mathbf Z[\zeta]$. Put $\pi=1+2\zeta$. Let $G=G_d$ be the distinguished nontorsion rational point of $M:y^2=x^3+(3d)^3$ in [R1337](R1337-original-CM-generators-of-four-Mordell-sequences.md). Write $A=x(G)/(3d)$. The four values of $A$ in order are $8,80,440,53360$. In each case $v_d(1+A^3)=1$.

Consider primes $r>3,p>37$ in the [original perfect-power reconstruction](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md), with $B_r^2=\operatorname{den}x([r]G)$, $B_r=Z^p>1$, and $p$ inert in $k$. Write $\delta\in\{\pm1\}$ for $r\bmod3$, $X=1+(r/p)^2$, and

$$
 \beta=(r-\delta\zeta)/\pi,\qquad V_r=N\beta=(r^2+\delta r+1)/3 .

$$
There is an effective constant depending only on the four curves such that

$$
                 p\mid V_r\quad\Longrightarrow\quad
                 \log\log p\ll_d 1+(r/p)^2 .                         \tag{1}

$$
In particular no sufficiently large pair of bounded $r/p$ in these original sequences has $p\mid V_r$. The quantitative implication is $r\gg_d p\sqrt{\log\log p}$ as $p\to\infty$.

We prove a local assertion which also applies outside the window for (1). Take $W=\exp(C_d X)$ as in the [nonreal-neighbour relative norm and small-divisor theorem](R2119-a-compulsory-small-prime-of-the-nonreal-cm-neighbour-norm-in-the-four-original-mordell-sequences.md), with $C_d$ sufficiently large. If $p\mid V_r$ and $p>W$, then every prime $\ell\ne p$ dividing $V_r$ satisfies

$$
                            \log p \ll_d \ell .                         \tag{2}

$$
Neither the size nor the number of the other divisors is restricted.

## Two comparisons using the actual Frobenius

Let $c=\sqrt{(3d)^3}>0$, $L=kK_0$ so $c\in L$, $w(S)=(y(S)-c)/(y(S)+c)$, and $R_a=w([a]G)/w([\bar a]G)\in k$. This relative norm has rational norm one. The stated relative-norm theorem gives, for $a=\gamma v\mid\beta$ and $Nv$ supported above $W$,

$$
                         R_{\gamma v}\equiv\pm R_\gamma^{e}\pmod p,
                   \qquad e=v\bmod\pi\in\{\pm1\}.                      \tag{3}

$$
Here and below “above $W$” means rational prime factors greater than $W$. The same formula holds on $\bar\beta$, since $R_{\bar a}=R_a^{-1}$ and conjugation is trivial on $\mathcal O/\pi$. These are units at the inert prime of $k$ above $p$.

The elements $\beta,\bar\beta$ are coprime since $\beta+\bar\beta=-\delta$, and $N\beta$ is prime to 6. Every prime factor of $V_r$ splits in $K_0$, in particular $p\equiv1\bmod3$. The curve $M$ has good ordinary reduction at $p$, and its arithmetic Frobenius endomorphism (the coordinate $p$th-power map) equals $[\lambda]$ for $\lambda\in\mathcal O$, $N\lambda=p$. Indeed the CM endomorphisms are defined over $\mathbf F_p$; specialization contains the maximal order, and the ordinary geometric endomorphism algebra is quadratic. The sign of this actual generator satisfies $\lambda\bmod\pi=-1$: the points $(0,\pm c)$ of order three are interchanged by Frobenius since $(3d/p)=(-3/p)(-d/p)=-1$. Write $\beta_0=\beta$ or $\bar\beta$, choosing the one divisible by $\lambda$. All reductions below use one fixed geometric place over $p$.

Choose a prime $\ell\ne p$ dividing $V_r$ and choose $\nu\mid\beta_0$ with $N\nu=\ell$. Its conjugate is coprime to $\nu$. Multiplication by a cube root of unity arranges $\nu\equiv1\bmod2$ because $\mu_3$ maps isomorphically onto $(\mathcal O/2)^\times$. The divisors $\lambda,\nu\lambda$ of the same $\beta_0$ give, by (3),

$$
                    R_\lambda\equiv\pm1,\qquad
                    R_{\nu\lambda}\equiv\pm R_\nu^{-1}.               \tag{4}

$$

We may suppose $\log p>C\ell$, where $C$ is as large as necessary depending only on $d$, and derive a contradiction. For a fixed algebraic nontorsion point $U$ of $M$, the height of $w([\nu]U)$, or of its conjugate-generator counterpart, is $O_{d,U}(1+\ell)$: the canonical height scales by $N\nu$, and $w$ is a fixed rational function. All the point coordinates used below belong to a field of degree bounded independently of $\nu,\ell,r,p$. A nonzero difference of the indicated finite values or their fixed bounded products therefore cannot reduce to zero at a place above $p$ once $\log p>C\ell$. This also ensures all of those fixed-source, variable-$\nu$ nonzero finite values are $p$-units. All points $U$ to which we apply this bound are specified below.

Put $\bar Q=[\bar\lambda]\bar G$, with bars on points denoting reduction. Frobenius fixes $\bar G$. Hence $\bar Q=[p]\bar G$. For large $p$, $p$ is prime to $\#M(\mathbf F_p)$ since this order is even and smaller than $2p$. Thus $\bar Q$ has the order of $\bar G$, tending to infinity as $p\to\infty$ by the fixed sequence. In particular neither is a special point of $w$, and $w(\bar G)\ne0,\infty,\pm1$. The first equation of (4) gives two possibilities.

If $w(\bar Q)=w(\bar G)$, the ordinates agree, so $\bar Q=[\zeta^i]\bar G$. As $w$ is invariant under $\mu_3$, the second equation gives $R_\nu^4\equiv1\bmod p$. But $R_\nu\in k$, and $k$ has only two roots of unity. The equality $R_\nu=1$ would give $[\nu]G=[\zeta^i\bar\nu]G$, impossible by nontorsion and coprimality. To see $R_\nu\ne-1$, use the normalized curve from the next paragraph at $d$. Both $[\nu]G,[\bar\nu]G$ specialize to the same nonzero two-torsion point since $\nu,\bar\nu\equiv1\bmod2$; their normalized ordinates both vanish in the residue field, whereas $w([\nu]G)=-w([\bar\nu]G)$ requires their product to be 1. Thus $R_\nu^4-1\ne0$, contradicting the height bound.

It remains that $w(\bar Q)=-w(\bar G)$. Pass to the good model

$$
            \mathcal E:\ Y^2=X^3+1,\qquad X=x/(3d),\qquad Y=y/c .

$$
We also denote the normalized point by $G=(A,Y_G)$, with $Y_G\in\mathbf R$, $Y_G^2=1+A^3$. The product of the two normalized ordinates is 1. Fix the real algebraic point

$$
          Q_*=\left(-A/\sqrt[3]{1+A^3},\,1/Y_G\right)

$$
on $\mathcal E$, corresponding to a point of $M$ in $L(\sqrt[3]{1+A^3})$. The three possible reductions with that ordinate are the $\mu_3$-translates of $Q_*$. Outside a fixed finite set of $p$, every chosen place in this extension therefore recovers the required point up to $\mu_3$. The point $Q_*$ has formal parameter at the identity of valuation $1/6$ over $d$; the formal logarithm is injective there as verified below, so it is nontorsion. In particular all the fixed-source $w$-values in the following equation are nonzero finite. The second equality of (4), now in $\mathcal E$ with $w=(Y-1)/(Y+1)$, gives

$$
          w([\bar\nu]Q_*)=\tau\,\frac{w([\nu]G)^2}{w([\bar\nu]G)},
       \qquad
          w([\nu]Q_*)=\tau\,\frac{w([\bar\nu]G)^2}{w([\nu]G)},
                     \quad \tau\in\{\pm1\}.                            \tag{5}

$$
The first is initially a congruence, promoted to equality by $\log p>C\ell$ and the fixed-degree height bound. The second is its complex conjugate: both normalized source points and the ordinate map are real, and the CM action is conjugated. The same sign occurs in both identities.

## The two equations at the ramified place

We prove directly that (5) has no nonreal $\nu$ as above. This characteristic-zero obstruction is independent of $p$. Fix a completion of $L(\sqrt[3]{1+A^3})$ at $d$, with integer ring $\mathcal R$, maximal ideal $\mathfrak m$, and valuation normalized by $v(d)=1$. The field $K_0$ splits at $d$, so the values $x=\nu$, $y=\bar\nu$ at this one embedding both belong to $\mathbf Z_d$, even though the two source points lie in an extension. The model $\mathcal E$ has good reduction. The point $G$ specializes to a nonzero point of order two, with unique two-torsion lift $S$. Write $G_1=G-S$. For $t=-X/Y$ at the identity one has

$$
         v(t(G_1))=1/2,\qquad v(t(Q_*))=1/6 .

$$
Indeed $v(Y_G)=1/2$; at $S$ the ordinate $Y$ is an étale parameter because $X(S)$ is a unit, and translation preserves integral parameters with unit derivative. At $Q_*$ the two affine coordinates have valuations $-1/3,-1/2$. Both parameter depths are strictly greater than $1/(d-1)$.

For a formal point $U=G_1$ or $Q_*$, define $[z]U$ by $\exp_{\mathcal E}(z\log_{\mathcal E}U)$ in the formal parameter, for $z\in\mathcal R$. For the CM actions at hand this agrees with the algebraic endomorphisms under the chosen Lie embedding ($[\zeta](X,Y)=(\zeta X,Y)$). More precisely,

$$
              t([z]U)/t(U)\equiv z\pmod{\mathfrak m\mathcal R\langle z\rangle}.

$$
The ring here consists of restricted power series, so the reduction is coefficientwise. For a direct verification, the coefficient of degree $j$ of the formal exponential lies in $(j!)^{-1}\mathcal R$: its numerator is obtained by iterating the integral invariant derivation on $t$ at the identity. The degree $j$ coefficient of the logarithm lies in $j^{-1}\mathcal R$, by integrating the unit-normalized invariant differential. Since $v_d(j!)\le (j-1)/(d-1)$, the nonlinear terms after scaling by the input parameter have strictly positive valuations tending to infinity. In particular both the exponential and logarithm preserve the leading term at the two given depths.

Form the normalized analytic functions

$$
 A_1(z)=\frac{\log(-w(S+[z]G_1))}{-2Y_G},\qquad
 B_1(z)=\frac{\log w([z]Q_*)}{-2Y_G}.

$$
They are odd restricted series in $\mathcal R\langle z\rangle$, with

$$
                   A_1(z)\equiv z,\qquad B_1(z)\equiv z^3
                     \pmod{\mathfrak m\mathcal R\langle z\rangle}.     \tag{6}

$$
In fact $Y(S+P(t))=a_1t+O(t^2)$, $a_1$ a unit, while $1/Y(P(t))=-t^3+O(t^4)$, both integral expansions. At $z=1$ the respective values are exactly $Y_G$ in both cases. After dividing by $Y_G$ the coefficientwise leading terms are $z,z^3$. In each logarithm one uses $\log((1-u)/(1+u))=-2\sum_{j\ {\rm odd}}u^j/j$ with coefficientwise $v(u)\ge1/2$. Terms $j\ge3$ after dividing by $Y_G$ lie in $\mathfrak m$ and tend to zero. Oddness follows from $S=-S$ and $w(-P)=w(P)^{-1}$.

In (5) each value from $G$ reduces to $-1$, and each from $Q_*$ reduces to $+1$, so $\tau=-1$. Taking the two logarithms gives

$$
     B_1(x)+A_1(x)=2A_1(y),\qquad B_1(y)+A_1(y)=2A_1(x).              \tag{7}

$$
Here $[\nu]G=S+[x]G_1$ and $[\bar\nu]G=S+[y]G_1$ because both endomorphisms fix $S$. By (6), the two residues in $\mathbf F_d$ solve $x^3+x=2y,\ y^3+y=2x$. If $x\ne\pm y$ there, division of their sum by $x+y$ and their difference by $x-y$ gives $x^2-xy+y^2=1$, $x^2+xy+y^2=-3$. Thus $(x-y)^2=3$. This is impossible in $\mathbf F_d$ since $d\equiv7\bmod12$. Using the residue field of $\mathbf Z_d$ for $x,y$ is essential at this step.

The remaining residue pairs are diagonal $x=y\in\{0,\pm1\}$ or antidiagonal $x=-y$ with $x^2=-3$, besides the origin. The determinant of the Jacobian of (7) reduces to $(3x^2+1)(3y^2+1)-4$, respectively $-3,12,60$ at the origin, the two nonzero diagonal pairs, and the nonzero antidiagonal pairs. These are units for all four $d$. Each indicated residue pair has at most one zero of (7) above it in $\mathcal R^2$: the Taylor difference at two congruent zeros is their difference times the same invertible Jacobian modulo $\mathfrak m$, using integrality of all coefficients. But (7) is invariant under the swap and under simultaneous negation. At a diagonal residue, $(y,x)$ is a zero with the same residue as $(x,y)$; at an antidiagonal residue, $(-y,-x)$ has the same residue. Uniqueness gives $x=y$ or $x=-y$ in the completion. The embedding of $K_0$ is faithful, so $\nu=\pm\bar\nu$ in $K_0$. This contradicts the two distinct prime ideals above $\ell$, proving (2).

## Consequence for the coefficient

The small-divisor theorem gives $\min(\log\log p,\log P^-(V_r))\ll_d X$. If its first alternative holds, (1) follows immediately. Otherwise $P^-(V_r)\le\exp(C_dX)$; enlarge the constant used in $W$ to dominate this bound. If $p\le W$, we already have $\log p\ll_d X$. If $p>W$, the smallest prime $\ell$ differs from $p$, and (2) gives $\log p\ll_d\ell\le O_d(W)$. Taking one logarithm proves (1). This argument tests the coefficient prime as a divisor of the quadratic neighbouring norm. The original pairs with $p\nmid V_r$ are outside this implication.