# R2075 — The entire ordinary quotient on the Serre–Tate disk of two fixed weight-two forms and its primitive horizontal CM sums

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-entire-ordinary-quotient-on-the-serre-tate-disk-of-two-fixed-weight-two-forms-and-its-primitive-horizontal-cm-sums.md)。以下保留全部证明正文。

# The entire ordinary quotient on the Serre–Tate disk of two fixed weight-two forms and its primitive horizontal CM sums

Retain the strongly split ray and the fixed fine marked point $P_0$ of [the horizontal norm-weight computation](../notes/2026-12-11-the-ordinary-tangent-as-the-norm-logarithm-of-one-fixed-weight-two-form-at-its-marked-cm-point.md). Write $g_C,g_V$ for its two actual fixed weight-two forms obtained from $C=s_{225}$ and $V=s_{5625}/s_{5625}(0)$ and the same odd section $D$. The weights, $\Theta=e\theta_q$, $e=270$, and the common old Hermitian scaling are as in that note. The Katz comparison there took place on the ordinary disk $d\in\mathbf Z_p$ of weight exponents. Here we obtain a quotient of two bounded measures and so reach all finite-order weights as well.

## Two bounded horizontal measures in the same frame

Over the unramified Witt ring $W$ containing the old data, choose compatible connected and étale Tate generators at the underlying ordinary elliptic curve. On the corresponding Igusa deformation disk use the multiplicative Serre–Tate parameter $t$ with canonical CM lift $t=1$. Let $\omega_{\rm Ig}$ be its canonical Hodge generator. We use a compatible polarized pair of generators, so that in the Igusa frame $\theta_q=t\,d/dt$. Equivalently this is the usual normalization $\mathrm{KS}(\omega_{\rm Ig}^2)=dt/t$ of the one-dimensional Serre–Tate coordinate. A change of generators gives the same common unit powers for both weight-two forms and does not change their projective comparison. The ordinary CM point of the fixed maximal order is the canonical lift: its two CM idempotents split the connected–étale sequence. The integral $t$-expansion of a fixed old integral weight-two form in this frame belongs to $W[[t-1]]$. The precise differential and translated evaluations are [Brakočević, equation (7.2), Proposition 7.3 and Lemma 8.2](https://arxiv.org/abs/1007.5124).

Let $\mu_S$ be the bounded measure on $\mathbf Z_p$ whose Amice transform is
$$
          \int_{\mathbf Z_p} t^x\,d\mu_S(x)=g_S(P_t,\omega_{\rm Ig})
                         \quad(S=C,V).
$$
Existence and uniqueness follow from the integral power series by the Mahler binomial basis. In particular the two measures come from evaluation of fixed holomorphic differentials along the actual ordinary deformation space. Define, with $L=p-1$,
$$
 \ell_p(x)=\frac{\log(x^L)}{\log(1+p)}
       \quad(x\in\mathbf Z_p^\times),\qquad
 H_S(T)=\int_{\mathbf Z_p^\times}(1+T)^{\ell_p(x)}d\mu_S(x)
                                                 \in W[[T]].          \tag{1}
$$
The function $\ell_p$ takes values in $\mathbf Z_p$ and is a surjection onto it. The native pushforward is the trivial tame one.

Here is the exact ordinary depletion in this construction. For $n\ge0$, $(t\,d/dt)^n g_S$ at $t=1$ is $\int x^n d\mu_S$. Passing to $n+Lp^j$ in the ordinary completed space, the multiplier on units tends to $x^n$, and the nonunit part tends to zero. Equivalently the measure of each unit disc is obtained by the integral difference $1-V_pU_p$ on $q$-expansions. The factors $e^{Lp^j}$ tend to one. Thus $\int_{\mathbf Z_p^\times} x^n d\mu_S$ is the marked value of $\theta_q^n g_S^{[p]}$ in the corresponding Igusa frame. In particular, if $T_d=(1+p)^d-1$ for $d$ a nonnegative integer, $H_S(T_d)$ is the value of $\theta_q^{dL}g_S^{[p]}$ at the original point. In the notation of (10)–(13) of the norm-weight calculation, the ratio of these values is exactly $\Phi_C(d,d)/\Phi_V(d,d)$. The change from $\theta_q$ to $e\theta_q$, the change from the Igusa generator to the specified Néron generator in total weight $2+2dL$, and the factor $A(P_0)^{-2d}$ are all common and nonzero. In weight zero parameter these frame changes are units. Thus (12) of that calculation and $u_0(V)\overline{u_1(D)}=-1$ show $H_V(0)\in W^\times$. Its proof uses $\rho=\bar\pi\not\equiv1\bmod p$, from the rational two-torsion of $E_1$ on this ray. In particular $H_V$ is a unit of the *full bounded Iwasawa algebra*.

Let $\nu_C,\nu_V$ be the actual ordinary elliptic theta measures of the exact ordinary logarithm, with the stated physical scaling, and set
$$
     I_S(T)=\int_{\mathbf Z_p^\times}(1+T)^{\ell_p(x)}d\nu_S(x).
$$
The reference mass in this normalization is a unit, by the same marked comparison with $H_V(0)$, or by its actual Euler factor. From the equality of the diagonal quotient at the integer weights and the $p$-adic identity principle we obtain
$$
                    H_C(T)I_V(T)=H_V(T)I_C(T),\qquad
                    \frac{H_C(T)}{H_V(T)}=\frac{I_C(T)}{I_V(T)}
                              \quad\hbox{in }W[[T]].                 \tag{2}
$$
Indeed take $d=p^j$ tending to zero. The values $T_d$ are distinct and tend to zero inside the disk. Both sides of the cross product are bounded analytic functions on the entire open disk. Thus the potentially nonintegral binomial interpolation of a varying Hasse frame coefficient plays no role in (2). Each numerator and denominator in (1) has been separately produced in the bounded algebra.

## Primitive finite characters and the true quasi-canonical points

For $N=p^n$ and a residue $a\bmod N$, integral Fourier inversion of the Amice transform gives
$$
    \mu_S(a+N\mathbf Z_p)=
       \frac1N\sum_{\zeta^N=1}\zeta^{-a}\,
                                  g_S(P_\zeta,\omega_{\rm Ig}).       \tag{3}
$$
The integrality here is literal: the sum of the characters before integration equals $N$ times the indicator of the given disc. Let $\chi$ be a character of the additive weight group $\mathbf Z_p$ of exact order $p^b$, $b\ge1$. Write $n=b+1$, choose $\zeta_N$ primitive and put $\eta(a)=\chi(\ell_p(a))$. This is a primitive multiplicative Dirichlet character modulo $N$, trivial on the full Teichmüller subgroup. Its primitivity follows since $\ell_p(1+p^b)$ has valuation $b-1$. Sum (3) with the weight $\eta(a)$ over all units: the finite inner sum $\sum_{a\bmod N} \eta(a)\zeta_N^{-aj}$ is zero for nonunit $j$ and equals $\eta(-j)^{-1}\tau(\eta)$ at unit $j$, with $\tau(\eta)=\sum_a\eta(a)\zeta_N^a\ne0$. Therefore, at $T_\chi=\chi(1)-1$,
$$
 \boxed{\ 
 \frac{I_C(T_\chi)}{I_V(T_\chi)}
 =\frac{\displaystyle\sum_{j\in(\mathbf Z/N)^\times}
       \eta(-j)^{-1}g_C(P_{\zeta_N^j},\omega_{\rm Ig})}
       {\displaystyle\sum_{j\in(\mathbf Z/N)^\times}
       \eta(-j)^{-1}g_V(P_{\zeta_N^j},\omega_{\rm Ig})}. \ }         \tag{4}
$$
The common factor $\tau(\eta)/N$ cancels exactly. The denominator sum is nonzero for every such primitive character, by the unit property of $H_V$ in (1). There are no imprimitive points in either sum. This is an equality of the physically marked ratio and ratios of periods of two fixed weight-two forms, and retains the same odd reference in both.

For completeness these $P_{\zeta_N^j}$ do have CM by the order of conductor $N$ in $K$. On the split local CM algebra, an endomorphism with actions $(a,b)\in\mathbf Z_p\times\mathbf Z_p$ on the two Tate factors extends to the Serre–Tate lift exactly when $(\zeta_N^j)^{a-b}=1$. At primitive $j$ this means $a\equiv b\bmod N$. All prime-to-$p$ endomorphisms of the old maximal order satisfying this condition lift, which gives the order $\mathbf Z+N\mathcal O_K$; conversely a characteristic-zero endomorphism specializes injectively into the ordinary maximal CM algebra and must meet the same condition. The old full level transports uniquely by finite étaleness. The canonical connected quotient of degree $N$ carries this lift to the canonical lift of the Frobenius twist of the original special fiber; the marked maximal-order base and its fixed tame frame are recovered here because $p$ is on the completely split old ray. Equivalently use $N^{-1}\varphi^*\omega_0$ on each source, with $\varphi$ this degree-$N$ quotient and $\omega_0$ the target Néron generator. In the canonical Igusa coordinates its ratio with $\omega_{\rm Ig}$ is independent of $j$: the map sends the chosen connected coordinate to its $N$th power, so $\varphi^*(d\log u)=N\,d\log u$ in that normalization. Thus (4) can equally use the algebraic differential normalized by this common quotient. The special fiber is fixed throughout; passing to unrelated $p$-level points would not give (3).

In particular (2) retains the actual order of the ordinary physical zero at the augmentation. A nonzero numerator in a primitive sum of (4) alone does not imply nonzero of its first derivative there.