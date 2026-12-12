# One split Steinberg place with any prescribed even product of principal types

**Theorem (proved).** Let $M>1$ be odd and squarefree. For each $r\mid M$ choose a character $\alpha_r$ of $\mathbf F_r^\times$ with $\alpha_r^2\ne1$. Suppose $\prod_{r\mid M}\alpha_r(-1)=1$. Let $s$ be any prime not dividing $M$, including $2$ or $3$. For $sM$ sufficiently large there exists a weight-two normalized newform $g$ of exact level $sM^2$, trivial character, with
$$
  L(g,1)\ne0,\qquad W_s(g)=-g,
$$
and with principal inertial pairs $\alpha_r,\alpha_r^{-1}$ at all $r\mid M$. There is no lower bound on either factor separately beyond the given assumptions.

The sign at the auxiliary prime is the essential point. At level $M^2$ all these pairs together would give negative global sign. We use that vanishing to eliminate the oldspace, so no newspace trace formula is needed.

## 1. One series at two cusps

Set $\alpha=\prod\alpha_r$, $\omega=\alpha^{-2}$. Use the scalar weight-two Poincaré series $H$ of level $sM$ with character $\omega$ and seed $e(z)$, $e(x)=\exp(2\pi i x)$. Use the convergence argument of [the real quadratic relation theorem, §3.1](R2119-an-absolute-bound-for-the-support-of-all-real-nonsplit-quadratic-relations.md) at both cusps, here with right period $sM$, and the twisted Kloosterman estimates of [R2059 §1](R2059-uniform-independence-of-original-rotation-fields-and-intersections-of-division-towers.md). Write
$$
 H=\sum_{m\ge1}A_m e(mz),\qquad
 H|_2\sigma=\sum_{m\ge1}B_m e(mz/s),\qquad
 \sigma=\begin{pmatrix}1&0\\ M&1\end{pmatrix}.
$$
The second expansion has period $s$ by conjugation. For $(m,M)=1$ we claim
$$
 |A_m-\mathbf1_{m=1}|\ll\frac{2^{\nu(M)}m}{(sM)^{3/2}},
 \qquad |B_m|\ll\frac{2^{\nu(M)}m}{s^2 M^{3/2}},                  \tag{1}
$$
with $\nu(M)$ the number of prime factors.

The first estimate follows from the ordinary coefficient formula with $sM\mid c$, since the twist has squarefree conductor $M$ and the first additive parameter is a unit everywhere. The classical untwisted factor at $s$ allows $s\mid m$. For the second expansion the bottom rows $(c,d)$ of $\gamma\sigma$ for $\gamma\in\Gamma_0(sM)$ are exactly the primitive pairs with
$$
                  M\mid c,\qquad d\equiv c/M\bmod s.
$$
There is no $c=0$ term, and $s\nmid c$. Take $c>0$. Right translations by $s$ give $d$ modulo $sc$, with one lift of every unit class modulo $c$. The character in the Poincaré series is still $\bar\omega(d)$. If $a$ is inverse to $d$ modulo $c$, the finite sum is
$$
             K_c(m)=\sum_d\bar\omega(d)e\left(\frac ac+\frac{md}{sc}\right).
$$
The phase at $s$ is fixed by the congruence, and at $c$ the two parameters are $1$ and $ms^{-1}$ modulo $c$. Hence $|K_c(m)|\le\tau(c)\sqrt c$. Taking the Fourier integral with period $s$ gives
$$
 B_m=-\frac{2\pi}{s}\sqrt{\frac ms}
    \sum_{\substack{M\mid c,\ c>0\\s\nmid c}}
              \frac{K_c(m)}{c}\,J_1\left(\frac{4\pi\sqrt{m/s}}c\right).
$$
Here $1/s$ is the Fourier coefficient normalization, and both occurrences of $m/s$ come from the actual frequency in the integral. This follows by expanding the seed at $a/c-1/(c^2(z+d/c))$ as in the cited weight-two calculation. Now $|J_1(x)|\le x/2$ and $\sum_{M\mid c}\tau(c)c^{-3/2}\le2^{\nu(M)}\zeta(3/2)^2/M^{3/2}$ prove (1).

## 2. Direct Mellin calculation

Let $X=M\sqrt{s}$. By primitivity of $\alpha$, the inverse Gauss normalization of
$\sum_{a\bmod M}^{*}\bar\alpha(a) H(a/M+it)$ is $(H\otimes\alpha)(it)$. For each such $a$ choose $d\equiv a^{-1}\bmod M$ with $d\equiv1\bmod s$, and set
$$
      \sigma_a=\begin{pmatrix}a&(ad-1)/M\\M&d\end{pmatrix}.
$$
Then $\sigma_a\sigma^{-1}$ belongs to $\Gamma_0(sM)$ with bottom right entry $d$, so $H|_2\sigma_a=\omega(d)H|_2\sigma$. At $z=a/M+it$ the inverse substitution is $-d/M+i/(M^2t)$. Thus
$$
 H(a/M+it)=-\frac{\omega(d)}{M^2t^2}
           \sum_{m\ge1} B_m e(-md/(Ms))\exp(-2\pi m/(sM^2t)).
$$
In the Gauss summation the weight becomes $\bar\alpha(a)\omega(d)=\bar\alpha(d)$. By CRT the part of the phase at $s$ is independent of $d$. At $M$ one obtains the same Gauss sum times $\alpha(-ms^{-1})$, extended by zero at nonunits. Consequently
$$
 L(H\otimes\alpha,1)=
     \sum_{m\ge1}\frac{\alpha(m) A_m}{m} e^{-2\pi m/X}
       -s\sum_{m\ge1}\frac{\eta_m B_m}{m} e^{-2\pi m/X},
$$
where $\eta_m=e(-mM^{-1}/s)\alpha(-ms^{-1})$ with inverses in their respective residue rings. Indeed integrate $2\pi(H\otimes\alpha)(it)$ first over $t\ge1/X$, and on $0<t<1/X$ substitute $u=1/(sM^2t)$, producing the factor $s$. Formula (1) gives
$$
 L(H\otimes\alpha,1)=e^{-2\pi/X}
   +O\left(2^{\nu(M)}X\left((sM)^{-3/2}+s^{-1}M^{-3/2}\right)\right)
   =e^{-2\pi/X}+O_\epsilon((sM)^{-1/2+\epsilon}).
$$
In particular this value is nonzero uniformly for $sM$ large.

## 3. The exact newspace

As $\omega$ is primitive at $M$, the only oldforms come from level $M$. For each of their newforms $f$ the twist $f\otimes\alpha$ has exact level $M^2$ with the given principal pairs and trivial central character, by the conductor calculation of [the prescribed-type theorem, §1](R2119-rank-zero-with-any-prescribed-regular-types-at-squarefree-level.md). Its global sign is $-\prod_{r\mid M}\alpha_r(-1)=-1$, so its central value vanishes. The same is true of the old translate $f(sz)$ after twisting, since the Mellin transform at one is multiplied by $\alpha(s)/s$. Hence the nonzero value in §2 has a nonzero contribution from a newform at $sM$. Its twist $g$ has the asserted types and level, with a Steinberg local component up to unramified twist at $s$. Its global sign is $-1$ times the local sign at $s$, forcing that local sign to be $-1$. For trivial central character and conductor exponent one this is the eigenvalue of $W_s$, equivalently the split Steinberg choice. This proves the theorem.
