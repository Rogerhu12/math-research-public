# The deep cancellation shell at one fixed two-torsion mark

Date: 2026-12-07 (Asia/Taipei). On the study-prime tower the part of the original product with $p^n\mid x+y$ but not both $p^n\mid x,y$ is an explicit sum of Kronecker kernels. Its principal logarithmic derivative can be read from any one of the three nonzero points of $E[2]$. The moving pole divisor and the first-order contribution of this part can be computed.

## Returning levels and the actual measures

Take $E:y^2=x^3+17$, $K=\mathbf Q(\sqrt{-3})$, the original $S$ of R295, $t=-x/y$ and $F=S/t$. Take a good split prime $p>35$ and write $\pi b=p$, $v_p(\pi)=1$, $\kappa=\pi/b$. The degree-34 $F$ has rotation character $5\bmod6$. Its possible poles at the zeros of $t$ cancel because $S$ vanishes there. In the notation $X=x^3$, R295 has $S=\sigma^{34}x^2 P(X)$ for a quartic $P$, so $F=-\sigma^{34}xyP(X)$ lies in the reflected five-dimensional space. For any bounded measure write $J(\mu)=\int_{\mathbf Z_p^\times}\log_p(x)d\mu/\log_p(1+p)$; a section in this notation denotes its physical formal-group measure. Take $n$ a multiple of a period of the normalized degree-34 ordinary theta operator. Its finite order and true powers follow from the even-degree return in R295 §14.3, with the original kernel normalization as in §§12–13. At these levels
$$
 \nu_F|_{p^n\mathbf Z_p}=b^{-n}[\kappa^n]_*\nu_F,\qquad
 \nu_S|_{p^n\mathbf Z_p}=b^{-n}[\kappa^n]_*\nu_S .
$$
For the individual $S$ the latter identity actually holds at all $n$ by R300. The formal parameter $t$ itself is integral and regular on the formal disk. Its only poles on $E$ are the three nonzero two-torsion points $T$. Their residues with respect to $dz=dx/(2y)$ are
$$
 r_T=-1/(3x_T).
$$
Indeed $Dy=3x^2$ and $y(T)=0$. Choose $u\in\mu_3$ with $\pi\equiv u\bmod2$. The meromorphic functions $\sum_{P\in E[\pi^n]}t(z+P)$ and $\pi^n u^{-2n}t(\pi^n z)$ have equal residues at every pole since $r_{uT}=u^2r_T$. Both are odd and their difference is an elliptic function without poles. It is zero. After division by $p^n$ the finite Fourier projection onto the zero cylinder gives
$$
 \nu_t|_{p^n\mathbf Z_p}=c^n[\pi^n]_*\nu_t,\qquad c=b^{-1}u^{-2}.
$$

On $(x,y)$ with product measure $\nu_F(x)\nu_t(y)$ retain $x+y\in p^n\mathbf Z_p$, excluding pairs with both entries in $p^n\mathbf Z_p$. Push the resulting measure forward by $(x+y)/\kappa^n$ and multiply by $b^n$; call it $\mathcal D_n$. The full convolution before excluding the pairs is the actual $\nu_S$ because the Amice transforms multiply. The three core identities therefore give exactly
$$
 \mathcal D_n=\nu_S-c^n\nu_{F(z)t(b^nz)}.                                      \tag{1}
$$
In the second term the power $b^n$ is a $p$-adic unit, acting by dilation of the $t$ measure. In the complex formula it is the actual CM endomorphism. The latter source can have poles outside the formal disk.

## Individual nonzero labels

Let $E(\mathbf C)=\mathbf C/\Lambda$, write $\eta$ for the real-linear quasi-period extension, and put
$$
 B(\lambda,h)=\eta(\lambda)h-\eta(h)\lambda,\qquad
 K(z,R)=\frac{\sigma(z+R)}{\sigma(z)\sigma(R)}\,e^{-\eta(R)z}.
$$
This $K$ is independent of the lift of $R$ and has simple pole with residue $1$ at $z=0$. Translation by $\lambda\in\Lambda$ multiplies it by $\exp B(\lambda,R)$. Label the connected points $P_\zeta\in E[\pi^n]$ by the true formal isomorphism on $\mu_{p^n}$, with complex representatives $h$. For each nonzero cylinder $i\bmod p^n$, choose $\lambda\in\Lambda/b^n\Lambda$ such that
$$
 \exp(34 B(\lambda,h))=\zeta^{-i}\quad\text{for every }P_\zeta .
$$
Existence and uniqueness follow from the perfect alternating pairing, $p\nmid34$, and adjointness of $\pi,b$. Put
$$
 Q_i=\kappa^n\lambda\bmod\Lambda,\qquad
 R_i=-34\lambda/b^n\bmod\Lambda=-34\pi^{-n}Q_i .
$$
The inverse of $\pi^n$ in the last expression acts on $E[b^n]$. The complementary Fourier cylinder of $t$ has the explicit expression
$$
 t_{-i,n}(z)=p^{-n}\sum_{\zeta^{p^n}=1}\zeta^i\,t(z+P_\zeta)
     =b^{-n}\sum_{T\in E[2]\setminus\{O\}}r_T K(\pi^n(z-T),R_i).               \tag{2}
$$
Indeed the left side transforms under $z\mapsto z+P_\zeta$ by $\zeta^{-i}$. The right side has the same character since $B(\pi^n h,R)=-B(b^nR,h)$. Its values are independent of the lift of each $T$ since $R\in E[b^n]$. At $z=T$ the residues on both sides are $p^{-n}r_T$; translation by the connected kernel matches the rest. The difference is an elliptic entire function with nontrivial kernel character and hence vanishes. The $t$ values at the algebraic connected points and their invariant jets enter without an auxiliary sigma normalization.

For clarity the degree-34 cylinder on a returning level satisfies $F_{i,n}(z)=b^{-n}F[Q_i](\kappa^n z)$ in the exact cubist normalization of the [whole orbit formula](2026-12-07-the-original-whole-derivative-as-one-etale-orbit-of-logarithms-and-higher-moments.md). Its derivation translates the zero cylinder by the period $\lambda$ and removes the common degree-34 multiplier. The character inserted is precisely $\exp(34 B(\lambda,h))$. The residual phase depends on the degree, the period and the cubist rigidification alone. Apply the same transformation to $S$ (also returning), whose cylinder masses are nonzero unramified units at every exact level: its tame rational coordinate has divisor disjoint from these nonzero étale points, and the normalized theta mass is a unit by the algebraic torsion-root formula. The phase is both a $p$-power root of unity and unramified by this mass comparison, so it is one. This treats labels of smaller exact order as well, using their compatible lower-level theta lifts. For $F$ the same phase then applies regardless of whether an individual $F$-mass vanishes.

The exclusion defining $\mathcal D_n$ pairs precisely $i$ with $-i$ for $i\ne0$. Write its rescaled additive-coordinate transform as $\sum_T C_{n,T}(z)$. Equations (1)–(2) give
$$
 C_{n,T}(z)=b^{-n}r_T\sum_{i\ne0}F[Q_i](z)
                         K(b^n z-\pi^nT,R_i),\qquad
 \sum_T C_{n,T}(z)=S(z)-c^n F(z)t(b^nz).                                      \tag{3}
$$
Each summand in $C_{n,T}$ is a genuine meromorphic degree-34 section. The extra multiplier of $F[Q_i]$ under a period $\ell$ is $\exp(34B(\ell,Q_i))$, and the Kronecker multiplier is $\exp B(\ell,\pi^nR_i)$, its inverse. The poles of $C_{n,T}$ can occur on the coset $b^{-n}(\pi^nT)+E[b^n]$ (here $b^{-n}(\pi^nT)$ denotes any one preimage). The other two cosets are disjoint. From (3), its residue at a point $P$ in this coset is the residue of $-c^n F(z)t(b^nz)$ there, namely $-c^n b^{-n}r_{\pi^nT}F(P)$ in the same local section frame, with period multipliers on changing lifts.

For a primitive cube root $w$ one has $F[wQ](wz)=w^5F[Q](z)$, $K(wz,wR)=w^{-1}K(z,R)$ and $r_{wT}=w^2r_T$. The first identity is immediate from the cubist translation or the sigma formula and $\Theta(wQ)=w\Theta(Q)$. It follows that $C_{n,wT}(wz)=C_{n,T}(z)$. In particular the rotation average $\tfrac13\sum_{j=0}^2 C_{n,T}(w^jz)$ is the bounded transform $\mathcal D_n/3$. Its principal unit moment is consequently $J(\mathcal D_n)/3$. This reads the principal component from any one fixed $T$ without requiring a bound for any of the three unaveraged transforms separately.

## The principal slope of the deep shell

Choose a fixed multiple $L$ of the return period, of $3$ and of $p-1$. Put $n=Lp^j$. Then $b^n\to1$, $c^n=b^{-n}$ and the $p$-adic logarithm of $b$ is nonzero. For $a$ near $1$ set $A(a)=J(F(z)t(az))$. On $a\equiv1\bmod p$ the condition $x+ay\in\mathbf Z_p^\times$ is independent of $a$. The logarithm has a uniformly convergent power series in $a-1$ on this disk, providing
$$
 A'(1)=\frac{\Omega_p}{\log_p(1+p)}N_p(FDt).
$$
This follows by differentiating under the integral: $y\,d\nu_t(y)$ represents $\Omega_p Dt$ and $(x+y)^{-1}$ gives the indicated inverse unit moment. In the formal parameter disk, $F Dt$ is a nonzero global holomorphic section of rotation character $5$: at each pole of $t$, $F=S/t$ has order at least three (the factors $\sigma(2z),\sigma(2\delta z)$ already give two zeros of $S$). It lies in the [five-dimensional injectivity theorem](2026-12-07-five-reflected-logarithms-and-a-marked-derivative-of-the-original-source.md). By (1),
$$
 \lim_{j\to\infty}\frac{J(\mathcal D_{Lp^j})}{Lp^j\log_p b}
      = J(S)-\frac{\Omega_p}{\log_p(1+p)}N_p(FDt).                              \tag{4}
$$
Thus if the original derivative vanishes, the stated normalized deep shell has a nonzero limit and each rotated single-mark reader gives one third of it. Its residue formula still carries the translated $F(P)$ on an étale coset of growing cardinality. Formula (4) does not determine $J(S)$ without another evaluation of this shell.

## A finite seventeen-torsion projector separates both full-depth slopes

The geometric inversion on the sections will be denoted by $\iota$, with $\iota H(z)=H(-z)$. Choose a symplectic basis of $E[17]$ for the commutator pairing of the degree-34 theta group. It is nondegenerate there since $34/17=2$ is prime to $17$. Choose lifts $X,Y$ with $X^{17}=Y^{17}=1$ and $XY=\zeta YX$ for a primitive $\zeta\in\mu_{17}$. They can be chosen to satisfy $\iota X\iota=X^{-1}$, $\iota Y\iota=Y^{-1}$: after the order normalization any discrepancy is in $\mu_{17}$ and can be removed by rescaling the lift by its inverse square root in that group. These are algebraic theta operators and use only the fixed prime-to-$p$ level. Define
$$
 U_{a,b}=\zeta^{-ab/2}X^aY^b,\qquad
 W=\frac1{17}\sum_{a,b\bmod17}U_{a,b},\qquad
 C=\iota W,\qquad \Pi_\pm=(1\pm C)/2 .
$$
The $1/2$ in the exponent is taken modulo $17$. With the Weyl convention just specified, inversion sends $U_{a,b}$ to $U_{-a,-b}$ by conjugation. On the 17-dimensional Schrödinger representation with $Xv_j=v_{j+1},\,Yv_j=\zeta^{-j}v_j$, summation in $b$ gives $Wv_j=v_{-j}$. A representation with this central character is a sum of copies of this model: decompose into $Y$ eigenspaces and use $X$ to carry a basis around the seventeen distinct characters. In particular $W^2=1$ and $W$ implements inversion on the finite group, also on all meromorphic sections. The operators in the display are genuine idempotents after taking $\Pi_\pm$.

On $H^0(E,\mathcal O(34O))$ there are two copies of the 17-dimensional representation. Hence $\iota W$ acts on the two-dimensional multiplicity space. The geometric $\iota$ has trace $18-16=2$: the even basis is $\sigma^{34}x^j$ for $0\le j\le17$ and the odd basis is $\sigma^{34}yx^j$ for $0\le j\le15$. The trace of $W$ on the Schrödinger factor is $1$. The multiplicity involution therefore has trace $2$ in dimension two and is the identity. Thus $C=+1$ on the whole holomorphic degree-34 space. A germ $\log_E(P)H(P)$ has the opposite sign if $H$ is holomorphic of that degree: the local elliptic logarithm is unchanged under translation by a torsion point, and inversion negates it. The following evaluation uses these signs through actual tame translates on the relevant ordinary disks.

Enlarge $L$ above so that $b^{L}=1$ on $E[17]$. For each fixed tame magnetic translate by $T\in E[17]$, the second term of (1) is then the translate of $F$ in its fixed frame times $t(b^nz+T)$. The translates of $t$ are regular on the whole formal disk at $T$: the three polar points have exact order two and reduce distinctly from $E[17]$ at these primes. Their formal series are bounded there, using the good model and integral affine coordinate at a nonzero tame point (at $O$ use $t$ itself). The translated $F$ is likewise a bounded ordinary measure: its tame theta translation is an algebraic holomorphic section of the same degree and R295's integral ordinary sigma applied to a fixed pole-order basis gives bounded coefficients, after a fixed scalar. This applies to every one of the finitely many translates.

Consequently their individual ordinary principal moments can be differentiated at $b^n\to1$ directly as in (4). For $\mathcal D_n$ the additive germ of the normalized derivative is
$$
                  S(z)-zH(z),\qquad H(z)=F(z)Dt(z).
$$
At the $T$ translate it is the true translate of $S$ minus $z$ times the true translate of $H$. Indeed on the returning sequence $b^nT=T$ as a marked point; the derivative of $t(b^nz+T)$ in $b^n$ contributes $zDt(z+T)$. At an additional inversion the sign of $z$ is reversed. In this calculation the inverse unit moment of the translated $H$ is defined by differentiating the product of the two bounded measures, so there is no assumption that $zH$ is itself a bounded measure. Linearity of the finite weighted sum now gives the exact two limits
$$
 \begin{aligned}
 \lim_{j\to\infty}\frac{J(\Pi_+\mathcal D_{Lp^j})}{Lp^j\log_p b}
    &=J(S),\\
 \lim_{j\to\infty}\frac{J(\Pi_-\mathcal D_{Lp^j})}{Lp^j\log_p b}
    &=-\frac{\Omega_p}{\log_p(1+p)}N_p(FDt)\ne0 .
 \end{aligned}
$$
In particular the second finite tame projection of the actual deep shell is nonzero for every sufficiently large $j$, unconditionally at each of these split primes.

There is a direct check on the remaining moving poles. The original $\mathcal D_n$ is even, so $\iota W\mathcal D_n=W\mathcal D_n$. On a coset with $b^nP\in E[2]\setminus\{O\}$, every nonidentity $U_{a,b}$ moves its pole support to a disjoint $E[17]$-translate: equality of two such translated cosets would put a nonzero point of $E[17]$ in $E[2]$ after multiplication by $b^n$. Thus the coefficient of the original residue on this coset in $\Pi_+\mathcal D_n$ is $(1+1/17)/2=9/17$, and in $\Pi_-\mathcal D_n$ it is $8/17$. For all sufficiently large $n$ there are genuine nonzero residues there since $F$ has just $34$ zeros counted with multiplicity while each coset has $p^n$ points. The two projections separate the full-depth derivatives while retaining these moving poles at each finite returning level.

## The one shell supplies the entire reflected five-dimensional space

In fact the negative projection just obtained, together with fixed seventeen-torsion magnetic translates, supplies all five reflected inverse moments. This uses an explicit third-order jet of the marked source. Let $B=17$ and write
$$
 H=F Dt=-\sigma^{34}xy\,Q(X),\qquad
 Q(X)=(X-2B)(X-8B)(X^2-4BX/7+16B^2/7).
$$
Indeed $Dt=(X-2B)/(X+B)$ and the factor $X+B$ occurs in the actual quartic of $S$. At each nonzero $T=(a,0)\in E[2]$ one has $a^3=-B$ and $\zeta(T)=\eta(T)$ for a half-period representative. Up to its constant, the translated degree-34 sigma factor starts with $1-17az^2+O(z^4)$ by its second logarithmic derivative. The equations $Dx=2y$, $Dy=3x^2$ give
$$
 xy(T+z)=3a^3 z(1+5az^2+O(z^4)),\qquad
 X(T+z)=-B+9a^4z^2+O(z^4).
$$
Here $xy(T+z)$ means $(xy)(T+z)$. Logarithmic differentiation of the displayed factorization gives $Q'(-B)/Q(-B)=-10/(9B)$ with $Q(-B)\ne0$. It follows that any fixed magnetic lift of this translation has
$$
                     U_T H(z)=c_T z(1-2a z^2+O(z^4)),\qquad c_T\ne0 .
$$

The span of the dyadic magnetic translates of $H$ is stable under cubic rotation: $H$ is an eigenvector and rotation permutes the translation points, up to scalars of the lifts. The $z$ and $z^3$ terms give nonzero cubic rotation components of exponents $1$ and $0$. Together with $H$ of exponent $5\equiv2\bmod3$, the span has dimension at least three. The two- and seventeen-torsion Heisenberg groups commute since their commutators have coprime orders. On this space they furnish the two full matrix algebras in the tensor decomposition $V_{17}\otimes V_2$: the first factor and its multiplicity two were proved above; two independent dyadic lifts anticommute by the actual degree-34 pairing and hence generate the full matrix algebra on that multiplicity space. If a tensor has rank $r$ across these two factors, its orbit span under the dyadic matrix algebra has dimension $2r$ (expand in $r$ independent first-factor columns). It follows that the specific $H$ has rank two. The seventeen-torsion matrix algebra alone therefore carries $H$ to a spanning set of all $V_{17}\otimes V_2$. Every statement here holds over $\overline{\mathbf Q}$ with the algebraic magnetic lifts.

For any one of these seventeen-torsion operators $U$ the same termwise marked derivative computation gives
$$
 \lim_{j\to\infty}\frac{J(U\Pi_-\mathcal D_{Lp^j})}{Lp^j\log_p b}
      =-\frac{\Omega_p}{\log_p(1+p)}N_p(UH).
$$
Composition uses only seventeen-torsion translations, all regular for the $t$ factor on their formal disks. For the inverse moment, rotation by $\xi\in\mu_6$ multiplies the value by $\xi^{-1}$, as follows by the unit substitution. Thus only the rotation-$5$ component of $UH$ contributes. Since the $UH$ span the entire degree-34 space, these projections span its complete rotation-$5$ subspace. The reflected injectivity theorem now says that the displayed limits of a single actual deep shell span a space of dimension **five** over $\overline{\mathbf Q}$, for every prime in scope. This rank statement uses the genuine $H$ above and the negative finite projection. The positive projection continues to read the separate central value $J(S)$.

## All nonzero seventeen-torsion translates of the positive source have nonzero principal derivative

Use the inversion-normalized order-17 Weyl operators from the finite projector and write $S_T=U_T S$, $s_T=S_T(0)$. The evenness of $S$ and $WS=\iota S=S$ give the fixed exact identity
$$
                 16 J(S)=\sum_{T\in E[17]\setminus\{O\}}J(S_T).
$$
These are marked derivatives of the same positive projected source. Every term on the right is nonzero for every split prime in scope.

Indeed the normalized degree-34 theta transfer on the zero $p$-cylinder is $H_p=\pi U_\pi^\dagger U_b$ in R295's pullback notation. It preserves geometric inversion and sends the translation point $T$ to $\kappa T$: pullback by $b$ lifts it to $b^{-1}T$, and descent along $\pi$ sends that point to $\pi b^{-1}T$ on $E[17]$. There is no residual scalar in the conjugation $H_p U_T H_p^{-1}=U_{\kappa T}$. Both sides are order-17 lifts of the same translation and are taken to their inverses by $\iota$. A scalar discrepancy would have its square and seventeenth power equal to one. Since $H_p S=S$ by the actual core, the zero and total cylinder masses give
$$
          m_T=\int_{\mathbf Z_p^\times}d\nu_{S_T}
                 =s_T-b^{-1}s_{\kappa T}.
$$

For $T\ne O$, $s_T$ is a unit at every place over either $\pi$ or $b$. To see this, use $\mathcal O(34O)$ on the good elliptic model after an extension splitting the finite tame marks. An isomorphism with its translate by such a $T$ on the generic fiber extends after a vertical-fiber adjustment to an integral line-bundle isomorphism: a divisor supported on the single smooth special fiber is a multiple of that fiber. Its seventeenth power is then an integral automorphism, a unit scalar. Normalizing this power to one only rescales by a unit, and the remaining Weyl phase is a root of unity. In the standard $\sigma^{34}$ frame the section $S$ corresponds to $x^2P_4(X)$ on $\mathcal O(34O)$. Its divisor consists of the six tame kernels counted by the sigma factors. The section has no vertical component, as seen from its leading coefficient $1$ in the parameter at $O$. Its value at the reduction of $T\ne O$ is nonzero, since $17$ is coprime to each of the six norms and reduction is injective on the combined prime-to-$p$ torsion. This proves the unit assertion, also for $\kappa T$. At a place over $b$ the two terms in $m_T$ thus have valuations $0,-1$, proving $m_T\ne0$.

Finally take a power $\phi^f$ of the arithmetic Frobenius lift at $\pi$ fixing the algebraic coefficients of $S_T$ in its pole-order basis. As in the [positive principal-weight calculation](2026-12-07-simultaneous-nonvanishing-at-positive-principal-weights-for-almost-every-split-prime.md), the actual period transforms by $\phi^f\Omega=b^{-f}\Omega$. For the unnormalized derivative used here this yields
$$
        \phi^f J(S_T)=J(S_T)-f\,m_T\log_p b/\log_p(1+p).
$$
The difference is nonzero. The finite trace above retains zero total mass, $\sum_{T\ne O}m_T=16m_O=0$, so its periodic drift cancels exactly. The individual nonvanishing and the rank-five result for the other projection do not yet determine the value of this positive trace.
