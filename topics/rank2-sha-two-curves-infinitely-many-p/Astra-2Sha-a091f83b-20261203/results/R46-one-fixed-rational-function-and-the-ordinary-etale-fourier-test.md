# R46. One fixed rational function gives the ordinary full quadratic test by étale sums and finite Fourier transforms

**已证明（中间进展）。**

For $d=137,219$ on $E_1:y^2=x^3-x$, put $\omega=dx/(2y)$ and
$$
                 f_d=\frac{dR_d}{R_d\,\omega},\qquad
                 f=137^{-1} f_{137}+219^{-1} f_{219}.                  \tag{1}
$$
These are fixed characteristic-zero rational functions on the fixed curve. The two constituents of $f$ have nonempty disjoint pole sets, by [the original marked divisors](R28-original-integral-robert-system-and-quadratic-anticyclotomic-moment.md). We give finite Fourier formulas for *every* digit of the true anticyclotomic local coefficient in [R45](R45-the-full-ordinary-anticyclotomic-product-and-separated-linear-weights.md), commit `2ff0491f437d4edc8e24dbfdaad37cd571b989b3`. On a set of ordinary study primes of density $1/4$, a single formula on $f$ detects whether at least one original usual primary group is finite. It leaves a problem of horizontal nonvanishing for this explicit Fourier expression.

Use the primary factorization $p=\pi\bar\pi$ at a sufficiently large split prime, the local embedding at $\bar\pi$ ($\pi$ is a unit), and $\epsilon=\chi_d(p)$. Write $L_0=H^1(\mathbf Q_p,T_\pi E_d)$. Take compatible $P_r\in E_1[\bar\pi^r]$ under $[\bar\pi]$ and $Q_m\in E_1[\pi^m]$ under $[\pi]$, so that the CM generator at a rectangle $(r,m)$ is $[\pi^{-m}]P_r+[\bar\pi^{-r}]Q_m$, as in R44. First use the original $d$-dependent ray generator of R28. Use the unnormalized tame traces and the inverse Tate frame $t^*$ of R44, so $T_\pi E_d=\mathbf Z_p(1)\otimes\psi_{d,\bar\pi}^{-1}$. In R45's notation write $a,b,c\in L_0$ for the coefficients of $X^2,XY,Y^2$ of the full localization. Then $c=a$ and $\nu^-=2a-b$.

### The integral local Coates–Wiles coordinate

Let $B=\mathbf Q_p$ if $\epsilon=1$ and the unramified quadratic extension otherwise, let $\sigma$ be arithmetic residue Frobenius on unramified coefficients, and put $D_\epsilon=\{x\in\mathcal O_B:\sigma x=\epsilon x\}$. In the chosen frame there is an isomorphism of rank-one integral lattices
$$
                         {\rm CW}_d:L_0\longrightarrow D_\epsilon.     \tag{2}
$$
Here is its normalization and a proof of integral invertibility. Over a finite unramified $F$ containing $B$, one may restrict a formal principal-tower class to the full formal Lubin–Tate tower and untwist by $t^*$. The Tate character being untwisted factors through this tower over $F$; finite-coefficient twisting and inverse limit identify the result with the corresponding summand of the norm-compatible Kummer system. This is the twisting construction in AH, Proposition 2.3.1, applied locally. The tame eigensummand consists of units since the valuations have trivial tame action before the nontrivial inverse Tate twist. Their residue roots of unity disappear in pro-$p$ completion. Coleman interpolation supplies a unit series $H(w)$ over $\mathcal O_F$ for the untwisted system, with values $u_r=\sigma^{-r}H(P_r)$. It suffices to use the cofinal $r\equiv0\bmod [F:\mathbf Q_p]$ on which there is no Frobenius correction. The first Coates–Wiles homomorphism is $D_E\log H(0)$, $D_E=d/\omega$; see Wiles, printed p. 530, (4.11)–(4.12). Uniqueness gives compatibility on extending $F$. The norm relation for these series is $\mathcal N_{\bar\pi} H=\sigma H$, with the norm evaluated on all $[\bar\pi]$-preimages of the variable. It follows as well by evaluating on the compatible division points and using uniqueness.

The twisted multiplier $u$ acts on the untwisted series by $H([u]w)^{u^{-1}}$, in the completed unit module. Thus $D_E\log H(0)$ factors through the principal formal augmentation. This augmentation is the *actual* $H^1(F,T_\pi E_d)$: in the principal tower the residual dual Tate line retains its nontrivial tame inertia, so $H^2_{\rm Iw}=0$ by local duality, and the exact augmentation triangle gives $H^1_{\rm Iw}/Y=H^1(F,T_\pi E_d)$. The prime-to-$p$ tame transfer used to define the untwisting has integral inverse on its invariant part. Under $\sigma$ fixing the formal tower, the remaining inverse quadratic coefficient acts by $\epsilon$. Thus descent gives values in $D_\epsilon$. On an unnormalized tame sum of the orbit of an untwisted series $H$, the coordinate is $(p-1)D_E\log H(0)$, since all the $p-1$ tame substitutions have their multipliers canceled by the twist.

For a unit in the image, take the standard smoothed rational function $\Theta_\alpha$ for the Gaussian isogeny of norm $5$, as in R28. Write $f_0=D_E\log\Theta_\alpha$. Its two nonzero kernel $x$-coordinates are $r,-r$, each occurring twice because $[i]$ preserves the kernel. Hence $\Theta_\alpha$ is a nonzero scalar times $(x^2-r^2)^{-12}$, and $f_0=-48xy/(x^2-r^2)$ is a fixed nonconstant rational function. The norm $\mathcal N_{\bar\pi}\Theta_\alpha$ is a constant times $\Theta_\alpha$, by the divisor in R28; that constant cancels in every ratio below. For $\epsilon=1$, take $C=(i,1-i)$. It lies over $\mathbf Q(i)$, has $2C=(0,0)$ and $[\bar\pi]C=C$ by canonical CM lifting and its rationality over the split local base. With $H(w)=\Theta_\alpha(C+w)/\Theta_\alpha(-C+w)$, one has $\mathcal N_{\bar\pi}H=\sigma H$ and $D_E\log H(0)=2f_0(C)$, a unit for all sufficiently large $p$. For $\epsilon=-1$, choose $z\in E_1(\mathbf F_{p^2})$ with $f_0(z)\notin\mathbf F_p$, avoiding zeros or poles of $\Theta_\alpha$. This is possible by Hasse and the uniform bound $\deg(f_0)(p+1)$ for preimages of $\mathbf P^1(\mathbf F_p)$, after omitting the bounded support of $\operatorname{div}\Theta_\alpha$. Its canonical CM torsion lift $C$ satisfies $[\bar\pi]C=\sigma C$, including its étale $p$-primary part by R44. Use $H(w)=\Theta_\alpha(C+w)/\Theta_\alpha(\sigma C+w)$. Then $\mathcal N_{\bar\pi}H=\sigma H=H^{-1}$ and $f_0(C)-f_0(\sigma C)$ is an anti-invariant unit. In both cases tame summation gives the claimed unit, with its twist descending from $B$ by invariance (degree at most two). Since $L_0$ is free of rank one by R40, this proves (2). No independence assertion about an unknown period is needed.

### A bounded measure from the fixed rational function

Take $m=h+1$, $N=p^h$, $n=p^m$, $\ell(x)=\log_p\langle x\rangle/\log_p(1+p)$, and $J(j)=(j+2)(j+1)/2$. Let $F_m/\mathbf Q_p$ be finite unramified, containing the coefficient markings and all étale $\pi^m$-division points. Working over the completion of the maximal unramified integers, choose the Igusa isomorphism $\iota:\widehat{\mathbf G}_m\to\widehat E_1$ with
$$
                  \iota(\zeta_{p^r}-1)=[\pi^{-r}]P_r .
$$
The targets are compatible under $[p]$. Existence follows by Cartier duality of the connected height-one group with its constant dual étale line over the strictly henselian unramified ring; a compatible generating basis specifies the isomorphism. For $v\in(\mathbf Z/n)^\times$ let $\mu_{d,v,m}$ be the bounded additive measure on $\mathbf Z_p$ with Amice transform
$$
          f_d\big([v]Q_m+[\pi^{-m}]\iota(T)\big).
$$
This expansion is integral on the indicated formal disk: the reduction of its étale $p$-primary center is disjoint from the fixed prime-to-$p$ poles, and the invariant differential and the endomorphism by the local unit $\pi^{-m}$ are integral. Mahler–Amice duality identifies integral bounded power series with bounded measures, also over the completed unramified integers.

The following congruences are in the unramified integers modulo $p^h$. Reduction of the indicated weights modulo $p^h$ is sufficient, and the first sum even has an evident algebraic lift.
$$
\begin{split}
 {\rm CW}_d(a)
 &\equiv (p-1)(\epsilon/\pi)^m
       \sum_{v\in(\mathbf Z/n)^\times}J(\ell(v))f_d([v]Q_m),\\
 -(1-\epsilon/\pi){\rm CW}_d(b)
 &\equiv (p-1)(\epsilon/\pi)^m
       \sum_{v\in(\mathbf Z/n)^\times}\ell(v)
               \int_{\mathbf Z_p^\times}\ell(x)\,d\mu_{d,v,m}(x).
                                                                       \tag{3}
\end{split}
$$
In particular the pure coefficient is read entirely on the étale torsion, without formal evaluations. More explicitly $(\epsilon/\pi)^m f_d([v]Q_m)$ already defines a compatible bounded measure on the étale residue classes $v+p^m\mathbf Z_p$ inside $\mathbf Z_p^\times$: differentiating the $[\pi]$-norm of $R_d$ gives $\sum_{A\in E[\pi]}f_d(Z+A)=\epsilon\pi f_d([\pi]Z)$. Thus the first congruences are the digits of one actual integral.

For the proof, at fixed opposite level $m$ and primitive multiplier $v$, let the formal level $r$ vary. The true rectangular normalization, including the fixed cross multipliers, is
$$
 R_d([\pi^{-m}]P_r+[\bar\pi^{-r}][v]Q_m)^{\epsilon^{m+r}}.
$$
This equals $\sigma^{-r}H_{v,m}(P_r)$, for
$H_{v,m}(w)=R_d([\pi^{-m}]w+[v]Q_m)^{\epsilon^m}$; Frobenius here fixes $P_r$, acts by $[\bar\pi]$ on the étale points, and takes $R_d$ to $R_d^\epsilon$. The true Coates–Wiles function before specializing $w$ is consequently $(\epsilon/\pi)^m f_d([v]Q_m+[\pi^{-m}]w)$.

For an untwisted Coleman unit $H$ above a finite unramified field, define $\mu_H$ by its Amice transform $D_E\log H(\iota(T))$ (only the argument, not the differentiation parameter, is $\iota(T)$). Its primitive formal Mellin homomorphism is
$$
       \Phi(H)(s)=\int_{\mathbf Z_p^\times}(1+s)^{\ell(x)}\,d\mu_H(x).
$$
With the inverse Tate twist, the formal multiplier $u$ acts on $\mu_H$ by pushforward under $x\mapsto ux$. Consequently this is a $\mathbf Z_p[[Y]]$-linear homomorphism with $Y\mapsto s$ for the principal generator $1+p$. It is integral, and the unnormalized tame sum multiplies this Mellin function by $p-1$. At zero the omitted $p\mathbf Z_p$ is detected by averaging the Fourier transform at the $p$-th roots of unity:
$$
 \Phi(H)(0)=D_E\log H(0)-
           p^{-1}\sum_{P\in E_1[\bar\pi]}D_E\log H(P)
         =(1-\pi^{-1}\sigma)D_E\log H(0).
$$
The last equality comes from logarithmically differentiating $\mathcal N_{\bar\pi}H=\sigma H$. In particular this formula on the restriction of a class from $L_0$ is $1-\epsilon/\pi$ times its CW coordinate. This factor is a unit at all sufficiently large split study primes, by R44.

On the opposite principal quotient of order $N$ apply the weight $\sum_{k=0}^{N-1}J(k)\gamma_X^k$ to the full class. At formal augmentation $Y=0$, the cohomological specialized class modulo $N$, restricted to the opposite split layer, is $\mathrm{res}(a)$. The second backward difference of $J$ is $1$, higher differences are zero, and this constant array is the restriction–corestriction norm. On an unramified splitting field, the R28 ray construction unfolds this weighted class into all $v$, with their original $H_{v,m}$ and the unnormalized formal tame sum. Applying (2), using its compatibility with unramified restriction, gives the first congruence.

For the second congruence instead apply $\sum k\gamma_X^k$, retaining the full formal tower. Its first backward difference is $-1$ and its second is zero in $\mathbf Z/N$; periodicity holds at the endpoints. The full cohomology line is free. In its expansion in $X$, the constant term is divisible by $Y^2$, and the linear coefficient equals $Yb$ modulo $Y^2$, because (1) of R45 has no lower terms. Therefore modulo $(p^h,Y^2)$ the weighted class restricts to minus $Y$ times a lift of $\mathrm{res}(b)$. Norm on the opposite quotient is again restriction after corestriction. These assertions are semilocal if there are several primes above $\bar\pi$, and restriction to the chosen completion after the global orbit sum retains every $v$. Apply $\Phi$ and take its linear coefficient in $s$. The right side gives $-(1-\epsilon/\pi){\rm CW}_d(b)$; the left gives exactly the second sum of (3), as claimed.

The inner integral in (3) has the following finite algebraic calculation modulo $p^h$. Choose integer representatives $w(x)$ of $\ell(x)\bmod p^h$ for $x\in(\mathbf Z/n)^\times$. Then it is congruent to
$$
  \frac1n\sum_{j\bmod n}
  f_d([v]Q_m+[\pi^{-m}]\iota(\zeta_n^j-1))
      \ \sum_{x\in(\mathbf Z/n)^\times}w(x)\zeta_n^{-jx}.              \tag{4}
$$
Indeed Fourier inversion gives the measure of each residue ball $x+n\mathbf Z_p$ exactly: it is the $1/n$ average of the transforms at $\zeta_n^j$, multiplied by $\zeta_n^{-jx}$. The masses are integral, so changing any $w(x)$ by a multiple of $p^h$ leaves the reduction unchanged despite the Fourier denominator. In (4) all evaluation points are algebraic torsion, since the Igusa value at $\zeta_n^j$ was specified above. In particular the formal *logarithmic weight derivative* has been retained; replacing it by another ordinary derivative $D_E^2\log R_d$ would change the expression.

### One scalar for the pair on a density-$1/4$ set

Use the common frame from the $p$-part of $\beta/(\bar\lambda p^m)$ on the diagonal for both curves, with the same Igusa basis and the same basis of the untwisted CM line; put the inverse quadratic character in its evident sign frame. The $p$-part of the original $\beta/(d\bar\lambda p^m)$ is obtained from this common generator by $[d^{-1}]$ in both coordinates. Hence every original quadratic coefficient is $d^{-1}$ times the corresponding common-generator coefficient in the same twist frame. In fact the action on the original *unweighted* twisted system is $d^{-1}[\langle d^{-1}\rangle_X][\langle d^{-1}\rangle_Y]$, by equivariance of the twisted Kummer class (R28); the group translation drops out in degree two since the coefficients in lower degrees vanish. Equivalently in R45's raw $D_h^-$, substituting $u=d u',v=d v'$ fixes the logarithmic difference and introduces exactly $d^{-1}$ in the twist.

Now in (3) use common $P_r,Q_m,\iota$. Let $\sigma_c$ act only on the *coefficients* of the fixed functions over $K(\sqrt{137},\sqrt{219})$, by the selected unramified Frobenius at $\bar\pi$. Thus $\sigma_c f_d=\chi_d(p) f_d$; it does not move the argument when used in this notation. Write $H_m=\sigma_c^m f$. Define $\mu_{H_m,v,m}$ by the same Amice substitution as above with $H_m$ in place of $f_d$. For $\chi_{137}(p)\ne\chi_{219}(p)$, set
$$
 \begin{split}
 C_h=(p-1)\pi^{-m}\!
 \sum_{v\in(\mathbf Z/n)^\times}\Big[
 &2J(\ell(v))\,(H_m-\pi^{-1}H_{m+1})([v]Q_m)\$$-2pt]
 &+\ell(v)\!\int_{\mathbf Z_p^\times}\ell(x)\,d\mu_{H_m,v,m}(x)
 \Big]\pmod{p^h}.
                                                                        \tag{5}
 \end{split}
$$
Equations (2)–(3) give the exact identity in the fixed unramified quadratic coefficient ring
$$
       C_h=\sum_{d=137,219}(1-\chi_d(p)/\pi)
                    {\rm CW}_d(\nu_d^-)\pmod{p^h},                    \tag{6}
$$
where each $\nu_d^-$ on the right is the *original* Robert normalization. For this equation both coordinate maps (2) use the common formal generator $P_r$. The inverse Tate frame is held fixed while changing the raw ray generator; this specifies the common comparison even if those two frames had originally been chosen together. In particular the residues are compatible. The indices vary in the enlarged unramified and formal fields used to compute (5); (6) puts the result in the same rank-two integral ring at all depths. Its two terms belong to the two complementary integral Frobenius sign lines. The factors $1-\chi_d(p)/\pi$ are units and both maps (2) are integral isomorphisms. R45 now gives
$$
  (\exists h\ge1,\ C_h\ne0)
     \quad\Longleftrightarrow\quad
       \Sha(E_{137}/\mathbf Q)[p^\infty]\text{ or }
       \Sha(E_{219}/\mathbf Q)[p^\infty]\text{ is finite}.               \tag{7}
$$
The study primes with these opposite signs are exactly primes split in $K$ and inert in the independent $\mathbf Q(\sqrt{30003})$, up to the omitted finite set. Their density in all primes is $1/4$. This proves (7) on that set; it does not assert nonvanishing for infinitely many members of the set. Algebraic nonvanishing of a lifted sum before reduction, or nonconstancy of the fixed rational function (1), does not by itself establish (7)'s left condition.

Wiles, *Modular elliptic curves and Fermat's last theorem*, Ann. of Math. 141 (1995), pp. 529–531, especially (4.11)–(4.12), [article text](https://www.wstein.org/edu/Spring2003/21n/papers/Wiles%2CModular_Elliptic_Curves_and_Fermats_Last_Theorem.pdf#page=88). Agboola–Howard, *Anticyclotomic Iwasawa theory of CM elliptic curves*, Ann. Inst. Fourier 56 (2006), [§§2.2–2.3](https://doi.org/10.5802/aif.2206).

