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

For the full projected global unit first take the $\mathbf Z_p$-rational idempotent $e_\xi+e_{\xi^p}$. Its torsion-free class is in $p^3$ times the whole unit lattice if the usual primary $\Sha$ is infinite, by the cited finite Gras and class-rank criterion. In the convention of that criterion, $\xi=\operatorname{Teich}(\bar\psi_j\bmod p)$. Since $\psi_j(\sigma_\zeta)=\zeta$, both coordinates in (1) select $e_{\xi^p}=e_{\operatorname{Teich}(\psi_j\bmod p)}$ on the localized tensor. They kill the other summand of the rational idempotent. In the second coordinate the **local** $\phi$ acts before the external coefficients are multiplied. Thus the correct raw $p$-angle sum uses the coefficient-conjugate tame weights before $\phi$. Both coordinates transform by the same external tame $p$-character: $P_1\sigma_\zeta=\zeta P_1$ and $\phi P_p\sigma_\zeta=\zeta\phi P_p$. Prime-to-$p$ torsion has zero log, and $p$-power roots of unity also contribute zero. We obtain the three necessary congruences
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

## Removing the smoothing and comparing the native wild generator

On $E_*:y^2=x^3+1$ put $g(P)=(y(P)-1)/(y(P)+1)$ and $R=(0,1)$. For clarity, use $f=2\delta\,37$ and split the original class $1/(fp)$ as $-1/f+S$ on the CM torus, where $S=[f^{-1}\bmod p](1/p)$ and we use its actual primitive parameter $\pi$. The first summand is correct because $p\equiv-1\bmod f$. For a principal ideal $(a)$, write $\varphi_j((a))=\epsilon_j(a_f)a$ in the two CRT labels $a_f,a_p$. On the original elliptic-unit values the two torsion arguments are multiplied by these labels, up to simultaneous multiplication by a CM unit (which preserves the logarithm of the normalized smoothing). The $e_{\xi^p}$ projector has $a_f$ coefficient $w_j(a_f)=\epsilon_j(a_f)^{-1}$, and $a_p$ weight $\omega(a_p)^{-1}$. Replacing the first argument $-a_f/f$ by $b/f$ changes the weight to $-w_j(b)$, by oddness. Thus the first row uses the conjugates of the original $-w_j^{-1}$ array. For the raw second column the coefficients are $-w_j(b)^{-1}$ before $\phi$. The common finite normalization is $1/|(\mathcal O_K/\mathfrak f)^\times|=1/7776$: summing over both CRT groups and dividing by their product of orders already accounts for the diagonal six CM units. This factor is a $p$-unit and is omitted in the unnormalized complete arrays below. In either complete tame array let $e_T$ be its actual coefficients, $c_X=e_{X+R}$ for the order-$74$ marks, so $e_{X-R}=-c_X$. Let $W(P)=\sum c_X\log g(X+P)$, with the coefficients understood externally. Equations below apply to each actual array; the second coordinate still conjugates its local coefficients as in (1). Since $\operatorname{div}g=3[R]-3[-R]$,
$$
   \sum_T e_T[-T]=-\tfrac13\sum_X c_X\,\operatorname{div}\bigl(g(X+P)\bigr).
$$
The smoothing has divisor $\operatorname{div}({}_5\theta)=25[O]-[5]^*[O]$. Multiplication by $5$ has $e_{5T}=-e_T$ for either actual array: at the inert prime $5$ the Hecke value on $(5)$ is $-5$. Applying the two divisor identities on the translated curve gives
$$
 3\sum_T e_T\log U_T(P)=25W(P)+W([5]P)+\text{constant}.              \tag{5}
$$
One can take products with integer exponents in each coefficient coordinate before taking logs. The nontrivial $p$-tame angles kill all constants. On $E[p]$, multiplication by $5$ equals multiplication by its Teichmüller lift $\omega(5)\in\mathbf Z_p$. The two projections in (1) therefore both multiply the corresponding coordinates of $W$ by the **same** scalar $(25+\omega(5))/3$, a $p$-unit for the primes in question. No derivative-dependent smoothing factor remains at the actual torsion evaluation.

The norm identity for each unsmoothed function is exact. For $g$ itself the product over the $[-p]$-fibre equals $g$ at the image, since $[-p](\pm R)=\pm R$ and at $O$ the pairs of opposite nonzero $p$-division points give reciprocal values. The same norm identity holds for $g_X(P)=g(X+P)$ because $[-p]X=X$. Writing $C_k(X)$ for its strict logarithmic derivative coefficients gives the full recurrence
$$
 C_k(X)=\sum_{d\ge0}p^d\binom{k+d-1}{d} C_{qk+Md}(X)\qquad(k\ge1).  \tag{6}
$$
Indeed for all roots $r$ of $r^q-pr-Y=0$ one has $\prod_r(1-rZ)=1-pZ^M-Y Z^q$. Thus $[Z^N](-\log(1-pZ^M-Y Z^q))=\sum_r r^N/N$. Use the trace of $\log g_X(r)$ and compare its coefficient at $Y^k$ with $C_k(X)/k$. The summation converges since all $C_N(X)$ are integral and for fixed $k$ the displayed trace has the factor $p^d$. The same proof works for the entire linear combination. In particular $C_1=\sum_{d\ge0}p^d C_{q+dM}$. For $k=p$ the first four nonzero summands modulo $p^5$ have weights $1,p^2,p^3(p+1)/2,p^4(p+1)(p+2)/6$.

Finally one can use exactly the [complete integral Coleman function of both native wild tests](2026-12-07-both-original-divided-derivatives-on-the-fixed-flex-coleman-function.md). In the same array set
$$
 B(Y)=\sum_X c_X\Omega(X+P(Y))=\sum_{k\ge0}\beta_kY^k,\qquad
 \Omega(P)=(H([-p]P)+p^3H(P))/p^2,\quad DH=\tfrac16\log g.
$$
All its coefficients are integral. Write $\beta_k^*$ for the series for the raw second array before applying $\phi$. At $S=P(\pi)$ the term $DH([-p](X+S))=DH(X)$ is constant on every nonzero $p$-division orbit. Also differentiating $\ell(Y^q-pY)=-p\ell(Y)$ at $Y=\pi$ gives $\ell'(\pi)=-M$. Thus the unsmoothed coordinates for (5) satisfy
$$
\begin{split}
 x(W)&=-{6\over M}\sum_{d=0}^4 p^d(2+dM)\beta_{2+dM}\pmod{p^5},\\
 y(W)&=-{6\over M}\phi\!\left(\sum_{d=0}^4
                    p^d(p+1+dM)\beta^*_{p+1+dM}\right)\pmod{p^5}.   \tag{7}
\end{split}
$$
This follows by projecting $D B=(dB/dY)/\ell'(Y)$ at $S$ and using $D\Omega(U)=p\,DH(U)-p^{-1}DH([-p]U)$. In the first row use the complete weights $\overline{c_{j,X}}$ of the cited wild $B_p$ when the first angle is the central $j$-array. The opposite orientation follows by taking the conjugate array and coefficient convention throughout.

For this actual central array $\beta_2=0$ in characteristic zero: $D^2H=1/x$, $[-p]X=X$, and $D^2 B(0)=(1+p)\sum_X\overline{c_{j,X}}/x(X)=0$ by the original complex central value. The $d=2$ term *inside the sum* of the first row is $2p^4\beta_{2q}$. This is $p^4 h_{3,j}/2$ modulo $p^5$, with the same wild scalar and sign as in the cited formula $h_{3,j}=4\bar\beta_{2q}$. If the whole usual primary group is infinite this term vanishes modulo $p^5$. The other wild test occurs at $2+(p+2)M=p(q+2p-1)$; its direct weight in (7)'s infinite sum is too deep to enter the displayed precision. The remaining coefficients in (7) have not been eliminated.

## All good inert rays after the actual character projection

Equations (1)–(6) and the pure tame test hold for every sufficiently large good inert $p>223$ here, including $p\equiv5\bmod222$. The following descent replaces the earlier pointwise fixed-mark hypothesis. Set $F_0=K(\mathfrak f p)$ and $F'_j=K(E_j[p])$. The fixed field of $H=\ker(\psi_j\bmod p)$ in $F_0$ is $F'_j$. The image has order $M$, attained already on $p$-inertia. Thus $|H|=7776/6=1296$. In the integral tensor, applying $e_H=|H|^{-1}\sum_{h\in H}h$ is the normalized **global** field norm, including all places in the semilocal transfer. The original $\operatorname{Teich}\psi_j$ projection factors through it. A global $p^3$ multiple stays a $p^3$ multiple after this norm. The completion of $F'_j$ at $p$ is the degree-$M$ totally ramified field $\Phi(\pi)$: the formal group of $E_j$ is Lubin–Tate for $-p$, with all of $E_j[p]$ formal. Equivalently the local isomorphism to $E_*$ exists over $\Phi$, since every rational $37$-unit has a sixth root in $\Phi$ at these primes (cubing is bijective on $\mathbf F_p^\times$ and its square root lies in $\mathbf F_q$). Consequently the integral coupled lattice used after projection is exactly (1).

For clarity the tame component in the original full ray need not already lie in $\Phi$. On the ray $p\equiv5\bmod222$ the Frobenius $[-p]$ on the $37$-coordinates has order $36$, while acting identically at $2$ and $\sqrt{-3}$. Indeed $5^9=6\bmod37$, $5^{18}=-1\bmod37$ and $5^{12}=10\bmod37$, so $-5$ generates $\mathbf F_{37}^\times$. The only CM unit equal to $1$ modulo $2\sqrt{-3}$ is $1$. Thus the unramified tame extension occurring in $F_{0,p}$ has degree $36$ on this ray. The local inertia has order $M$ and the projected field just described removes this extra unramified degree. Equivalently $F_{0,p}$ is the compositum of $\Phi(\pi)$ and this unramified field; the quotient modulo the $p$-inertia is the completion of $K(\mathfrak f)$.

The CRT decomposition of the original $1/(fp)$ now uses $T_*=(p^{-1}\bmod f)/f$ and the same $S=[f^{-1}\bmod p](1/p)$. Relabeling $b=a_f p^{-1}$ still gives $w_j(a_f)=-w_j(b)$ because $w_j(p)=-1$ at every good inert prime, by $\varphi_j((p))=-p$. Thus the two complete arrays and the factor $1/7776$ are exactly those in (5). Frobenius at $(p)$ acts on the prime-to-$p$ marks of $E_*$ as $[-p]$. Since $w_j(-p)=1$, $[-p]R=R$, and $[-p]$ permutes all original $X$ with their coefficients, both integer-coordinate products defining $W$ descend to $\Phi$. The norm of an individual $g_X$ in (6) now equals $g_{[-p]X}$. Summing the actual weights gives exactly the same norm identity and hence the same recurrence for the complete source. Apply $\phi$ in the second column after forming the corresponding complete sum; its value is independent of any extension of $\phi$ to the larger unramified field.

The analytic identity preceding (7) still holds with these complete arrays: the term $DH([-p](X+S))=DH([-p]X)$ is constant on the wild orbit. Likewise the central identity $\beta_2=0$ uses only the permuted complete array. The previously cited identification $4\bar\beta_{2q}=h_{3,j}$ was established there on the pointwise fixed-mark ray. We use it only under that hypothesis; the pure tame criteria (2)–(6) on the additional rays do not use it.