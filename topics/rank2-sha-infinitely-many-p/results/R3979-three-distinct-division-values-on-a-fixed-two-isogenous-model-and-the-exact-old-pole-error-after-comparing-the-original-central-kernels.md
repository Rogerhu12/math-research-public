# R3979 — Three distinct division values on a fixed two-isogenous model and the exact old-pole error after comparing the original central kernels

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-three-distinct-division-values-on-a-fixed-two-isogenous-model-and-the-exact-old-pole-error-after-comparing-the-original-central-kernels.md)。以下保留全部证明正文。

# Three distinct division values on a fixed two-isogenous model and the exact old-pole error after comparing the original central kernels

Let $E:y^2=x^3+225$ and keep the genuine untranslated elliptic function $G$. Take the fixed quotient $E'$ by a nonzero two-torsion point of $E$, and let $\varphi:E'\to E$ be the dual isogeny. Use $\varphi^*\omega$ and $G'=\varphi^*G$ on $E'$. Its additive uniformizer at the chosen origin therefore gives exactly the same Taylor coefficients as the original $G$. Enlarge the fixed old field to contain the two-torsion of both models. We work at sufficiently large ordinary primes splitting this field, with geometric connected endomorphism $\pi$ preserving the chosen kernel and inducing the identity on the two-torsion of $E'$. For instance one may impose the fixed full four-torsion splitting condition on the original curve. Set $e=p-1$ and $m=e/2$.

## Three genuine scalars and their separation depths

If $d^3=-225$, a model before scaling the invariant differential is
$$
             v^2=s^3-6ds^2-3d^2s .
$$
Indeed translating the chosen two-torsion point to zero gives $y^2=u^3+3du^2+3d^2u$ on $E$. The displayed curve is its quotient by $(0,0)$. The three branch values on the new model are $b_0=0$ and $b_\pm=d(3\pm2\sqrt3)$, up to a common fixed nonzero scaling when normalizing the invariant differential. Write $x$ for the normalized coordinate, $D_i=\prod_{k\ne i}(b_i-b_k)$, and
$$
  \psi(X)=\prod_{T\in(E'[\pi]\setminus O)/\{\pm1\}}(X-x(T)),\qquad
                          q_i=\psi(b_i).
$$
For an endomorphism $\alpha$ of odd degree $N\alpha$, let $f_\alpha$ have divisor $[\alpha]^*[O]-N\alpha[O]$ and leading term $\alpha z^{1-N\alpha}$. The divisor is principal because its kernel classes sum to zero in opposite pairs. Uniqueness and leading terms give
$$
       f_{\alpha\gamma}=(f_\alpha\circ[\gamma])f_\gamma^{N\alpha}.
$$
This algebraic normalization also works on the new lattice, independently of any choice of sigma quasiperiod. In particular $f_\pi=\pi\psi(x)$. At a two-torsion point $B_i=(b_i,0)$ one has $f_3(B_i)=-D_i^2$: translate $B_i$ to zero in an equation $y^2=x^3+Ax^2+D_i x$, where the monic-normalized third division function has constant term $-D_i^2$ and leading term $3x^4$. Commuting $3$ and $\pi$ at $B_i$ gives
$$
                    (\pi q_i)^8=D_i^{2e}.                              \tag{1}
$$
At a real embedding the three $|D_i|$ are distinct. Apart from the common factor $|d^2|$ their values are $3$, $24-12\sqrt3$, and $24+12\sqrt3$; the middle one exceeds $3$ since $49>48$. Consequently all three $q_i$ are distinct in characteristic zero for every prime under consideration.

Normalize $v_\pi(p)=1$. Each $x(T)$ in the product has valuation $-2/e$. The coefficients of $\pi\psi$ are unramified integers, with constant term a unit and all higher coefficients divisible by $p$. This follows by taking valuations of elementary symmetric products, using that every product with fewer than $m$ factors has valuation strictly greater than $-1$. Thus $q_i/q_k\equiv1\bmod p$. Since raising a principal unit to the eighth or second power preserves its distance from one, (1) gives the exact finite depths
$$
 \begin{aligned}
 v_\pi(q_i/q_k-1)&=v_\pi((D_i/D_k)^e-1) &&(i\ne k),\\
 v_\pi(q_+/q_--1)&=v_\pi((2+\sqrt3)^e-1),\\
 v_\pi(q_+q_-/q_0^2-1)&=v_\pi(2^e-1).
 \end{aligned}                                                         \tag{2}
$$
Here $D_+/D_-=(2+\sqrt3)^2$ and $D_+D_-/D_0^2=16$. The relevant old units are nontorsion, so arbitrarily deep interpolation at a fixed $p$ can absorb the finite losses in (2).

## Comparison with the native origin residue

For each $i$ let $w_i=(x-b_i)^{-1/2}$ on the pointed étale double cover, with leading coefficient one at the chosen origin. Its formal group maps isomorphically to that of $E'$. The [double-cover kernel identity](../notes/2026-12-14-one-fixed-etale-double-cover-and-the-exact-common-division-polynomial-of-the-three-original-four-digit-hermite-kernels.md) gives the depth-$r$ form
$$
            w_i^{-p}dw_i\big[1-(1-q_i/\psi(x))^r\big].
$$
For every $i$, $w_i^{-p}dw_i=-(x-b_i)^{m-1}dx/2$. Multiply this form by $((x-b_0)/(x-b_i))^{m-1}$, a regular formal unit with leading coefficient one. The numerator differentials now agree on the whole disc. Pair with the same integral tame average
$$
        H(Q)=e^{-1}\sum_{u\in\mathbf F_p^\times}G'([\widehat u]Q),
$$
where hats denote formal Teichmüller multiplication. This has zero constant and no additive weight between zero and $e$, so each uncorrected or corrected bare residue is $[z^e]G$. Put $\eta=H w_0^{-p}dw_0$, $C=q_0/\psi(x)$, and write
$$
           S_r(\lambda)=\operatorname{res}_{\rm tube}
                       \eta\big[1-(1-\lambda C)^r\big].
$$
The residue is the Laurent boundary coefficient, equivalently the sum of enclosed residues when the integrand is rational. On this integral outer Laurent ring $C\equiv1\bmod p$, by the monic connected-kernel identity in the $w_0$ chart. For $\lambda\in 1+p\mathcal O$, the factor $1-\lambda C$ is divisible by $p$ there. Hence $S_r(\lambda)$ tends uniformly to $[z^e]G$.

More precisely, at any $j+1$ distinct such labels and $1\le j\le r$,
$$
                 [\lambda_0,\ldots,\lambda_j]S_r\in p^{r-j}\mathcal O. \tag{3}
$$
Indeed the $j$th divided difference of $(1-\lambda C)^r$ is $(-C)^j$ times the complete homogeneous polynomial of degree $r-j$ in the $j+1$ values $1-\lambda_i C$. This polynomial identity has integral coefficients and requires no division in the estimate. Thus (3) applies at the three genuine $\lambda_i=q_i/q_0$ even when their separation is deep. Every positive-order divided difference has limit zero. For an arbitrary fixed characteristic-zero linear combination of these three normalized kernels the limit is exactly the sum of its coefficients times the same original residue.

## The error at its natural scale

There is an entirely algebraic formula for the information left after dividing the error by $p^r$. On $E'$ put $\mathcal F_e=D^{e-2}x/(e-1)!$, with the normalized invariant derivative. Its only negative term at the origin is $z^{-e}$, since all remaining terms in $x$ are regular. The differential $\eta_e=\mathcal F_e\,dG'$ has origin residue $e[z^e]G$. Let $\Sigma'$ be the fixed set of old poles of $G'$, with residues $r_U$ relative to the pulled-back differential. For $q/q_0\in1+p\mathcal O$ put $A_q=(1-q/\psi(x))/p$. Then
$$
 \begin{aligned}
 p^{-r}\operatorname{res}_{\rm tube}\eta_e(1-q/\psi(x))^r
   =\sum_{U\in\Sigma'} r_U\left(
     (D\mathcal F_e)(U)A_q(U)^r
      +r\,\mathcal F_e(U)(DA_q)(U)A_q(U)^{r-1}\right).                \tag{4}
 \end{aligned}
$$
The other poles of the integrand are exactly among $\Sigma'$, because the complete connected division kernel lies in the origin tube. There $dG'$ has double principal part $-r_U dz_U/z_U^2$. Summing residues on the complete curve gives (4). For $r=0$ the second summand is omitted. Each $A_q$ is regular at the old points, and $A_q=\lambda A_{q_0}+(1-\lambda)/p$ with $\lambda=q/q_0$. Thus the scaled errors at the three actual scalars are affine changes of one finite list of old exponential moments with their first derivatives. Formula (4) retains the nonconstant part of the finite-precision comparison explicitly. Neither separation in (2) nor division by its exact finite depth produces an independent nonzero central value from the limiting three-kernel comparison.
