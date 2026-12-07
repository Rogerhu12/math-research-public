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
