# The two coupled tame logarithms of the original elliptic unit

Let $p>7$ be a sufficiently large prime on the inert ray of the [pure tame elliptic-unit criterion, (8)–(9)](2026-12-07-twelve-independent-elliptic-unit-directions-at-every-inert-depth.md), chosen with $p\equiv-1\bmod222$. Put $\Phi=K_p$, $\mathcal O=\mathcal O_\Phi$, $q=p^2$, $M=q-1$. The completion of $K(\mathfrak f p)$ at a chosen place is $L=\Phi(\pi)$ with $\pi^M=p$: use the parameter of the Lubin–Tate group with $[-p](X)=-pX+X^q$. The tame field $K(\mathfrak f)$ splits here since $-p\equiv1\bmod\mathfrak f$. For $\zeta\in\mu_M$ put $\sigma_\zeta(\pi)=\zeta\pi$ and let $\phi$ be the unramified involution acting by $p$th power on residue-field Teichmüller units and fixing $\pi$. For $a=1,p$ write $P_a=M^{-1}\sum_\zeta\zeta^{-a}\sigma_\zeta$ on $L$. We use the usual $p$-adic logarithm on $\mathcal O_L^\times$.

## The integral image of both coordinates

For a local unit $u$ set
$$
 x(u)={p\over\pi}P_1\log u,\qquad
 y(u)=\phi\!\left({p\over\pi^p}P_p\log u\right).
$$
These are in $\mathcal O$. Taking $\mathcal O$-linear combinations **after** the displayed operations, their joint image on $\mathcal O_L^\times\otimes_{\mathbf Z}\mathcal O$ is exactly
$$
 \mathcal I=\{(x,y)\in\mathcal O^2:\ x-(1+p)y\in p^2\mathcal O\}. \tag{1}
$$
In particular the two separate projected logarithm ideals are $\pi p^{-1}\mathcal O$ and $\pi^p p^{-1}\mathcal O$.

To prove this, discard Teichmüller constants and successively lift the $\pi$-digits to factor an arbitrary principal unit as a convergent product of $1-c_k\pi^k$, with each $c_k$ zero or Teichmüller. In $x$ the $n$th log term of such a factor survives when $kn=1+dM$ and has coefficient $-p^{1+d}c_k^n/n$. In $y$ replace $1$ by $p$ and conjugate the coefficient. For $d\ge2$ all terms have valuation at least $2$: for the only borderline index $d=2$ both $a+2M$ are prime to $p$; for $d\ge3$ use $v_p(n)\le\log_p(a+dM)<d$ for $p>7$. At $d=1$ the only multiple of $p$ is $q$ in the first projection. At $d=0$ the possible integers are $1$ and $p$. The resulting pairs modulo $p^2$ for the only contributing factors are
$$
 k=1:\ (-(1+p)c_1,-c_1),\qquad
 k=p:\ (-p\,c_p^p,-p\,c_p^p).
$$
For $k=p$ this pair is accurate modulo $p^3$: subsequent admissible exponents $n$ are $p+M$ and $1+M$, respectively, and both contributions have valuation at least three. For $c_1=c_p=1$ the determinant of the two actual pairs therefore has valuation exactly two. This gives equality with the right side of (1), already shown to contain the image. Normalizing each of the two coordinates to have unit image individually misses the index $p^2$ coupling.

For the full projected global unit one may first take the $\mathbf Z_p$-rational idempotent $e_\xi+e_{\xi^p}$. Its torsion-free class is in $p^3$ times the whole unit lattice if the usual primary $\Sha$ is infinite, by the cited finite Gras and class-rank criterion. Equivalently apply (1) $\mathcal O$-linearly to $e_\xi$ on the localized tensor. In the second coordinate the **local** $\phi$ acts before the external coefficients are multiplied. Thus the correct raw $p$-angle sum uses the coefficient-conjugate tame weights before $\phi$. Both coordinates transform by the same external tame $p$-character: $P_1\sigma_\zeta=\zeta P_1$ and $\phi P_p\sigma_\zeta=\zeta\phi P_p$. Prime-to-$p$ torsion has zero log, and $p$-power roots of unity also contribute zero. We obtain the three necessary congruences
$$
 x\equiv y\equiv0\bmod p^3,\qquad
 x-(1+p)y\equiv0\bmod p^5.                                      \tag{2}
$$
Violation of any of these, for the actual smoothed unit of $j=1$ or $3$, implies finiteness of the corresponding usual $\Sha[p^\infty]$.

## The entire finite expansion modulo $p^5$

At the original tame mark use the unit-valued regular function
$U_T(X)={}_5\theta_E(T+P(X))^{-1}$, with the integral Lubin–Tate intertwiner to the curve and its original smoothing. Its logarithmic derivative
$$
 X\,{U_T'(X)\over U_T(X)}=\sum_{k\ge1} C_k(T) X^k
$$
has integral coefficients. The horizontal constants of $\log U_T$ disappear under both nontrivial tame angles. Apply the original tame coefficient projector, or its coefficient conjugate as specified above, to the following formulas. For an individual $U_T$ they are
$$
\begin{split}
 x={}&pC_1+C_q+
      {p^3C_{2q-1}\over2q-1}+{p^4C_{3q-2}\over3q-2}\pmod {p^5},\\
 y={}&\phi\left(C_p+
       {p^2C_{q+p-1}\over q+p-1}+
       {p^3C_{2q+p-2}\over2q+p-2}+
       {p^4C_{3q+p-3}\over3q+p-3}\right)\pmod {p^5}.             \tag{3}
\end{split}
$$
Indeed the exact projected series is $\sum_{d\ge0}p^{1+d} C_{a+dM}/(a+dM)$. At $d=4$ both denominators are units. For $5\le d<p-1$ the denominators are units; for $d\ge p-1$, the bound $a+dM<p^{d-3}$ for $p\ge11$ gives valuation at least five. This proof uses the true wild denominators of the ordinary logarithm, including $q$ itself, even though the extension under consideration is tame.

For reference let $\ell(X)=X+A X^q+O(X^{2q-1})$, with $A=-1/[p(1-p^{q-1})]$, and write $D_z\log U_T=\sum f_i z^i$ in the Néron logarithm. Then $C_q=f_{q-1}+qA f_0$, $C_p=f_{p-1}$ and $C_{q+p-1}=f_{q+p-2}+(q+p-1)A f_{p-1}$. These are identities before reduction. In particular
$$
 x\equiv f_{q-1}+(p+qA)f_0,\qquad
 y\equiv\phi\left((1+p^2 A)f_{p-1}+
                 {p^2 f_{q+p-2}\over q+p-1}\right)\pmod {p^3}.  \tag{4}
$$
The first extra coefficient $p+qA$ has valuation $q$ and $1+p^2 A\equiv1-p\bmod p^3$. Use the full indicated sums for integral reduction. Formula (3), unlike (4), keeps the terms of orders three and four needed in (2). The nonvanishing of the resulting expression for infinitely many of the original primes remains to be proved.