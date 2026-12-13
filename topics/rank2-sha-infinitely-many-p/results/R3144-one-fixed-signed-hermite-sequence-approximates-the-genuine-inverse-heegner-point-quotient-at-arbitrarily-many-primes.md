# R3144 — One fixed signed Hermite sequence approximates the genuine inverse Heegner point quotient at arbitrarily many primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-fixed-signed-hermite-sequence-approximates-the-genuine-inverse-heegner-point-quotient-at-arbitrarily-many-primes.md)。以下保留全部证明正文。

# One fixed signed Hermite sequence approximates the genuine inverse Heegner point quotient at arbitrarily many primes

Take $A=E_{225},B=E_{2025},C=E_{25}$ over $K=\mathbf Q(\sqrt{-3})$. Write $u_{D,n}$ for the actual $n$th Néron derivatives of the physical row for $D$ in the common degree-$360$ chart of [the full angular convolution square](../notes/2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md). The partial sequence
$$
             w_n=\frac{u_{A,n}}{u_{C,n}},\qquad
                  6\mid n,\quad n>0,\quad u_{C,n}\ne0                 \tag{1}
$$
consists of algebraic numbers in a single fixed number field. All its terms use the original fixed old sections. At every sufficiently large prime $p$ of the strong split old ray let $Q_p=J_B(X,0)/J_C(X,0)$ be the genuine ordinary point quotient, $\gamma_p=1+p$ and $N=p-1$. There is a single nonzero algebraic $a$, independent of $p$, and one sign $\varepsilon_p$ for each $p$, independent of the weight, with the following properties.

* All terms of (1) with $N\mid n$ are defined and are integral at the marked place. There
$$
       Q_p(\gamma_p^n-1)\equiv \varepsilon_p a\,w_n\pmod{p^n}.        \tag{2}
$$
* With $h=N$, $1\le m<p-2$ and the rational interpolation weights
$$
        b_i=\prod_{0\le j\le m,\ j\ne i}
                                  \frac{-1-jh}{(i-j)h},
$$
the actual inverse-weight quotient itself satisfies
$$
     \frac{Q_p(\gamma_p^{-1}-1)}{\varepsilon_p a}
                 \equiv \sum_{i=1}^m b_i w_{ih}\pmod{p^{m+1}}.        \tag{3}
$$
Thus no sign choice per critical member is required when reconstructing the unsquared point value. As $n$ tends to $-1$ $p$-adically along unbounded positive multiples of $N$, the left side of (3) is the limit of $w_n$ and is transcendental.
* There is an infinite set of strong primes and a single sequence of positive indices such that these same algebraic terms converge to the indicated true transcendental limits at **all** the primes of the set. Also, for every $H\ge1$, on the defined members with $H\mid n$ the sequence (1) cannot agree eventually with a constant-coefficient linear recurrence over $\overline{\mathbf Q}$ in $n/H$.

## The sign of the square root

Write $U_{D,p}(X)$ for the restriction of the original physical unary measure to the Teichmüller-trivial Mellin branch in the chart above. The variable is evaluated against $\langle x\rangle^w$ at $X=\gamma_p^w-1$. Use one common multiplicative marking of $E_1$ transported to the two curves as in the convolution identity. [The genuine ordinary point square](../notes/2026-12-13-the-true-inverse-weight-cm-point-logarithms-measure-exactly-half-the-anticyclotomic-katz-lambda-invariant.md) gives $Q_p^2\mathcal K_C^-=c\mathcal K_A^-$ for one fixed nonzero algebraic $c$. At a positive multiple $n$ of $N$ the native Katz test characters have trivial tame correction. On prime ideals the old sextic parts of the added angular powers are trivial since $6\mid n$. With the prime convention fixed as in the genuine square, the two relevant primitive complex central values are $L_D(n)=L_K(\phi_D^{2n+1},n+1)$ up to conjugation of the ideal variable. The ordinary Euler factors of the two rows agree on the strong old ray, including their unit roots. The archimedean and $p$-adic period powers, with the common differential, also agree. Thus the exact interpolation gives $Q_p(\gamma_p^n-1)^2=c' L_A(n)/L_C(n)$ with a fixed nonzero algebraic constant $c'$. The unit native reference proves the denominator is nonzero.

For clarity we do the change from these common Katz periods to the true individual chart before taking the root. Write $\Omega_D=\Omega_1/\tau_D$, $\tau_D^6=D_{\rm curve}$, $f_D$ for the old primitive conductor generator, $d=360$ for the chart degree and $A_{D,d}$ for the old nonzero algebraic scalar in equation (1) of the full convolution calculation. Its exact complex Hermite identity reads
$$
 A_{D,d}\left(\frac{\tau_D^2}{d}\frac{f_D}{\bar f_D}\right)^n
       u_{D,n}^2
   =6n!\left(\frac{2\pi_{\mathbf R}}{\sqrt3}\right)^n
       \frac{f_D^{2n+1}}{N(f_D)^n\Omega_D^{2n+1}}L_D(n).
$$
The identity $f_D^{2n+1}/N(f_D)^n=f_D(f_D/\bar f_D)^n$ gives
$$
 u_{D,n}^2=
 \frac{6f_D\tau_D}{A_{D,d}\Omega_1}
 n!\left(\frac{2\pi_{\mathbf R}d}{\sqrt3\,\Omega_1^2}\right)^n L_D(n).
$$
In particular the positive-weight ratio has no translating factor at all in the common chart. The old point mass in the individual Bannai–Kobayashi normalization includes the choice of its period parameter $\Omega_D/f_D$ and cannot simply be retained in a quotient formed using common Hsieh periods. Choose $a\in\overline{\mathbf Q}^\times$ so that $a^2=c'(f_C\tau_C/A_{C,d})/(f_A\tau_A/A_{A,d})$. Then
$$
 Q_p(\gamma_p^n-1)^2u_{C,n}^2=a^2u_{A,n}^2.                           \tag{4}
$$

At our positive weights the integral measure's unit moment satisfies $U_{D,p}(\gamma_p^n-1)=\Omega_{1,p}^n u_{D,n}+O(p^n)$, with a common unit Igusa period for both old sections. Indeed the full moment has the displayed main term and integration over $p\mathbf Z_p$ costs $p^n$. In particular both scaled derivatives in (4) are integral. Fix any positive integer weight $x$ and take an unbounded sequence of positive multiples of $N$ tending to $x$ in $\mathbf Z_p$. After multiplying (4) by $\Omega_{1,p}^{2n}$, substitution of the unit moments and passage to the limit prove $Q_p^2 U_{C,p}^2=a^2 U_{A,p}^2$ at $X=\gamma_p^x-1$. These positive-integer points have a limit point inside the disk. Thus the equality holds in the power series domain. The physical reference is an integral unit by its own angular convolution square and the original unit rank-zero reference. Choosing one square root $a$ globally and factoring in that domain gives the **linear** identity
$$
                         Q_p(X)=\varepsilon_p a\,
                                    U_{A,p}(X)/U_{C,p}(X).              \tag{5}
$$
The sign is constant on the disk, including all finite wild twists. The proof first compares the physical phases at the level of entire series, so a separate root per weight never enters.

## Deletion, positive interpolation and the inverse point

The $u_{D,n}$ are algebraic in a fixed field since the marked section is reduced sigma to the power $360$ times an algebraic elliptic function; its invariant derivatives at zero are in the fixed field of the Weierstrass model and old marks. At $N\mid n$ the unit moment in $U_{D,p}$ is the $n$th full physical moment minus its restriction to $p\mathbf Z_p$. The latter is a multiple of $p^n$ by boundedness. Thus, with the same unit Igusa period $\Omega_{1,p}$ in both rows,
$$
 U_{D,p}(\gamma_p^n-1)=\Omega_{1,p}^n u_{D,n}+O(p^n).
$$
In particular the reference derivative has valuation zero. The target derivative is integral. Reducing (5) proves (2) including sign. Only the common physical chart and the bounded measure are used for the deletion estimate.

Modulo $p^{m+1}$ the function $w\mapsto Q_p(\gamma_p^w-1)$ on $\mathbf Z_p$ agrees with a polynomial of degree at most $m$. Indeed expand $(1+p)^w$ using $\binom wj p^j$, keeping $j\le m$; in the composition with an integral series every coefficient of $p^j$ has polynomial degree at most $j$, and $j!$ is a $p$-unit. Interpolate at $0,h,\ldots,mh$. The value at zero vanishes and each $b_i$ is $p$-integral. Since every $ih$ here is at least $m+1$, (2) proves (3). The same argument applies at higher fixed precisions for sufficiently large $p$. For a fixed $p$, direct continuity in (2) gives unrestricted convergence to the stated value along $n\longrightarrow-1$ in $\mathbf Z_p$, $n\to+\infty$ at the real place. The [inverse point quotient transcendence theorem](../notes/2026-12-13-every-inverse-weight-value-of-the-genuine-ordinary-point-quotient-is-transcendental-and-both-normalized-rows-are-linearly-independent.md) applies in particular with trivial finite twist. Multiplication by the fixed nonzero algebraic $a$ and the sign preserves transcendence.

## A common sequence and the restriction on recurrences

Choose distinct strong primes $p_1,p_2,\ldots$ increasingly so that none divides $p_i-1$ for a different member of the list. To add a prime, require it to be different from one modulo each previous prime, retaining the strong old condition. The finite cyclotomic fields for those congruences are linearly disjoint from the fixed normal old field after the excluded ramified primes are omitted. Indeed their abelian intersection would be unramified at every finite prime over $\mathbf Q$. Chebotarev supplies the next choice. The increasing order excludes divisibility in the reverse direction. For the first $j$ primes the integer $\operatorname{lcm}_{i\le j}(p_i-1)$ is then coprime to $\prod_{i\le j}p_i$. Choose an increasing positive $n_j$ divisible by this lcm and congruent to $-1$ modulo $\prod_{i\le j}p_i^j$. The Chinese remainder theorem supplies the indices. For fixed $i$ equation (2) and continuity give simultaneous convergence of the common sequence $w_{n_j}$ at its marked place.

Finally suppose an algebraic constant-coefficient recurrence in $k$ agrees with $w_{Hk}$ at all its sufficiently large defined members. For $k$ sufficiently large its solution is a finite sum $\sum_\nu P_\nu(k)\alpha_\nu^k$ with nonzero algebraic $\alpha_\nu$ and algebraic polynomials $P_\nu$. Choose any retained $p\nmid H$ outside the finitely many primes where a recurrence root is a nonunit. Take a common multiple $M$ of $p-1$ and the multiplicative orders of the reductions of all $\alpha_\nu$ at the marked place. All factors are prime to $p$. Choose positive unbounded $k$ divisible by $M$ and tending to $-1/H$ in $\mathbf Z_p$. The physical terms $w_{Hk}$ are defined. For each $\alpha_\nu$, its Teichmüller factor is killed along the sequence and the remaining power tends to the value at $-1/H$ of its continuous principal-unit power. This value is algebraic since its $H$th power is the inverse of the algebraic principal-unit part of $\alpha_\nu$. The finite sum would therefore have an algebraic limit. Its true limit from (2) is transcendental. The same proof excludes approximation along all such defined indices with an error tending to zero at this particular $p$. This restriction on exponential-polynomial models does not imply nonvanishing of the native first derivative at infinitely many study primes.
