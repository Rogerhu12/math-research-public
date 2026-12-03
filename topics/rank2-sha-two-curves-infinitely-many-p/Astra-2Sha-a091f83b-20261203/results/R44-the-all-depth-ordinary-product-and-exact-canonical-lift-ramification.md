# All depths of the original ordinary quadratic product are one canonical-lift logarithm, with exact Swan jumps

Use both original Robert functions $R_d,G=R_{d'}$, $\{d,d'\}=\{137,219\}$, and the split ordinary marking of [R40](R40-the-ordinary-whole-curve-robert-character-and-its-etale-isogeny-eigencondition.md). Work at the completion at $\bar\pi$, $p=\pi\bar\pi$; thus $[\bar\pi]$ is formal, its reduction on $E_1$ is arithmetic $p$-power Frobenius on points, and $[\pi]$ is étale of degree $p$. All sufficiently large split study primes are allowed. Write $\epsilon=\chi_d(p),\,\epsilon'=\chi_{d'}(p)$. Let $T=T_\pi E_d$ be the unramified local line. Its arithmetic Frobenius eigenvalue is denoted by $\eta\in\mathbf Z_p^\times$; modulo $p$ it is $\epsilon a_p(E_1)\ne1$, by the even trace and Hasse bound. Use the Hilbert convention $(A,x)_{p^h}=\operatorname{rec}(x)(A^{1/p^h})/A^{1/p^h}$ and the same reciprocity on local characters throughout. For Frobenius of residue **points** below we always mean $x\mapsto x^p$.

### The raw local lattice and the finite quadratic weights

Choose compatible generators $P_m\in E_1[\bar\pi^m]$ under $[\bar\pi]$, an inverse Tate basis $t^*=(t_h^*)_h$ for the twist $\psi_{d,\bar\pi}^{-1}$, and compatible $\zeta_{p^h}$. The resulting basis $t_h=\zeta_{p^h}\otimes t_h^*$ is for $T/p^h$. On the ramified tower, a unit $v\in\mathbf Z_p^\times$ acts on $P_m$ by $[v]$ and on $t^*$ by $v^{-1}$. Use the full, **unnormalized** sum on $\mu_{p-1}$ when descending to the principal tower, and use restriction when descending from the unramified field of the quadratic coefficient marking. Restriction from the latter field detects the class, since its degree divides two. The system before twisting is precisely
$$
                   u_m=R_d(P_m)^{\epsilon^m}.
$$
It is norm compatible, since the $[\bar\pi]$-norm of $R_d$ is $R_d^\epsilon$. Arithmetic residue Frobenius fixing the formal tower acts on $R_d$ by $\epsilon$, canceling the coefficient sign of the inverse Tate basis. Twist the Kummer system, take the indicated tame sum, and descend in this convention; denote the actual local Iwasawa class by $Z_d^{\rm pure}$. This is the usual finite-coefficient twist on each sufficiently high division layer, followed by corestriction, as in [R34](R34-the-original-two-variable-cofactor-and-one-prime-quadratic-product.md). Fix $1+Y=\gamma=1+p$ for the principal action.

For precision on the omitted Euler factor, take a compatible generating point in a rectangle of levels $(m,n)$ with formal coordinate $[\pi^{-m}]P_n$ and opposite coordinate $[\bar\pi^{-n}]P'_m$, $P'_m$ primitive under $\pi$. For the ray generator that uses the fixed tame denominator one incorporates its unit into the choices of $P_n,P'_m$. Normalize this rectangle by $\epsilon^{m+n}$, which makes the two one-prime norm maps compatible and is one on the original diagonal $m=n$. Taking the full norm over primitive opposite coordinates gives, by the two consecutive kernel norms,
$$
      R_d(P_n)^{\epsilon^n}\,
      R_d([\pi]^{-1}P_n)^{-\epsilon^{n+1}} .
$$
Thus in the above twist the omitted factor on the pure class is $1-\epsilon c_\pi^{-1}[\langle c_\pi\rangle]^{-1}$, $c_\pi=\pi\in\mathbf Z_p^\times$ in the formal-place embedding; the scalar $c_\pi^{-1}$ restores the untwisted substitution from the twisted group action. Its augmentation $1-\epsilon/c_\pi$ is a $p$-unit by R40. Replacing the tame sum by its normalized idempotent changes the entire class only by $p-1$; a different primitive compatible frame changes it by a unit and the indicated group translation. We keep the displayed raw normalization for every exact formula below. Hence R40 (3) gives $Z_d^{\rm pure}\in Y^{2+\delta}H^1_{\rm Iw,loc}$, where $\delta$ is the usual corank. The local module is a free integral line with ordinary augmentation $H^1(\mathbf Q_p,T)$, by the two residual local invariant vanishings of R40. Define
$$
                  \nu_d=\left.(Z_d^{\rm pure}/Y^2)\right|_{Y=0}
                                  \in H^1(\mathbf Q_p,T).                \tag{1}
$$
This is a single integral rank-one lattice. Write $v=\operatorname{ord}_p(\nu_d)$, with $v=\infty$ if it is zero. A finite $v$ implies usual $\Sha(E_d/\mathbf Q)[p^\infty]$ finite by (3) of R40, with no unit hypothesis.

For $h\ge1$ put $N=p^h,\ m=h+1$, and set $\ell(u)=\log_p\langle u\rangle/\log_p(1+p)\bmod p^h$. Define the original raw product
$$
        D_h=\prod_{u\in(\mathbf Z/p^{h+1})^\times}
        R_d([u]P_{h+1})^{\,u^{-1}\binom{\ell(u)+2}{2}}
                     \pmod{(\,\cdot\,)^{p^h}}.                           \tag{2}
$$
Use a finite unramified $K_h/\mathbf Q_p$ containing the tame markings and support, and such that $T/p^h$ and all étale $E_1[\pi^h]$ are constant over it. Arrange the residue fields $k_h$ in a tower. Set $L_h=K_h(E_1[\bar\pi^{h+1}])$, which contains $\mu_{p^h}$. Then in the frame $t_h$, the Kummer character of (2) on $L_h$ equals $\epsilon^{h+1}\operatorname{res}(\nu_d\bmod p^h)$.

Indeed in $(\mathbf Z/p^h)[\gamma]/(\gamma^N-1)$, the operator $W=\sum_{j=0}^{N-1}\binom{j+2}{2}\gamma^j$ satisfies $Y^2W=\sum_j\gamma^j$: the second finite difference is one, including across the endpoints since the polynomial is periodic mod $p^h$. Apply this identity to $Z_d^{\rm pure}/Y^2$ in residual finite-layer cohomology. The sum on the right is restriction after corestriction down to $\mathbf Q_p$, giving (1). On the left the tame sum and principal action in the twist give exactly $u^{-1}\binom{\ell(u)+2}{2}$ on restriction to $L_h$, and the norm-compatible normalization is $\epsilon^{h+1}$. This proves the formula. No extraction of roots from a group-algebra augmentation ideal is used.

Restriction $H^1(\mathbf Q_p,T/p^h)\to H^1(L_h,T/p^h)$ is injective even though $[K_h:\mathbf Q_p]$ may contain $p$. In fact the extension is abelian, including its unramified and totally ramified factors. A central lift of residue Frobenius fixing the formal tower acts on $T/p^h$ by $\eta$ with $\eta-1$ invertible. The kernel of restriction is $H^1(\operatorname{Gal}(L_h/\mathbf Q_p),T/p^h)$, and this vanishes by the central-element argument: on any cocycle the operator $\eta-1$ is the coboundary of its value at that central element. Thus $D_h$ is a $p^h$-th power locally if and only if $h\le v$.

### An exact logarithmic formula on all closed points

On $K_h$, $\nu_d\bmod p^h$ in the fixed basis is the additive class-field character that kills the uniformizer $p$ and sends a unit $x$ to
$$
        \operatorname{Tr}_{\mathcal O_{K_h}/\mathbf Z_p}
                    \left(\beta_h \log_p x/p\right)\pmod {p^h},
        \qquad \beta_h\in \mathcal O_{K_h}/p^h,\quad
                    \sigma\beta_h=\eta^{-1}\beta_h .                     \tag{3}
$$
Here $\sigma$ is the unramified $p$-power Frobenius. Indeed it fixes $p$ but the coefficient eigenvalue differs from one modulo $p$, so the value at $p$ vanishes. The logarithm kills the residue multiplicative units and maps $1+p\mathcal O_{K_h}$ isomorphically to $p\mathcal O_{K_h}$; the integral trace pairing is perfect. Frobenius equivariance gives the asserted eigencondition and determines $\beta_h$ uniquely. On extending the unramified field one uses the same $\beta_h$ by composition of norms and traces. The $\beta_h$ are compatible after reduction in the tower. If $h>v$, their exact valuation is $v$: injectivity of the preceding central-element argument at every precision, together with $H^1(\mathbf Q_p,T)/p^j=H^1(\mathbf Q_p,T/p^j)$ from vanishing of $H^2(\mathbf Q_p,T)$, gives the assertion. If $h\le v$, $\beta_h=0$.

Let $z\in U(k_{h,s})$ for any degree $s$ residue extension, with $K_{h,s}$ its unramified local lift and $L_{h,s}=K_{h,s}L_h$. There is a canonical torsion lift $\widetilde z\in E_1(K_{h,s})$, equivariant for Frobenius and for CM. For prime-to-$p$ torsion this is étale lifting. For the $p$-primary part the two integral CM idempotents split the ordinary $p$-divisible group, and reduction on its étale part is an isomorphism on geometric points, equivariant for the unramified Galois group. Combining the two unique lifts gives the assertion, including points of mixed order. Since $[\bar\pi]$ reduces to $p$-Frobenius and preserves these two lift subgroups, $[\bar\pi]\widetilde z=\sigma\widetilde z$.

The curve character coming from $\rho_h(x)=\log_{\zeta_{p^h}}(D_h,x)_{L_h,p^h}$ evaluated on $G(\widetilde z+P_{h+1})$ has the exact arithmetic-Frobenius value
$$
 \boxed{\quad
 \epsilon^{h+1}\eta^h(\eta-1)
 \operatorname{Tr}_{\mathcal O_{K_{h,s}}/\mathbf Z_p}
        \left(\beta_h\frac{\log_p G(\widetilde z)}p\right)\pmod {p^h}.
 \quad}                                                                 \tag{4}
$$
Indeed the ramified norm in this expression is
$$
 \begin{split}
 N_{L_{h,s}/K_{h,s}}G(\widetilde z+P_{h+1})
 &=\frac{G([\bar\pi^{h+1}]\widetilde z)^{(\epsilon')^{h+1}}}
         {G([\bar\pi^h]\widetilde z)^{(\epsilon')^h}}\\
 &=\frac{\sigma^{h+1}G(\widetilde z)}{\sigma^hG(\widetilde z)} .
 \end{split}
$$
The first identity is the difference of the two consecutive kernel norms; the second uses $\sigma G=G^{\epsilon'}$ and the canonical-lift equality. Apply (3), the Kummer formula (2), and the trace identity $\operatorname{Tr}(\beta_h\sigma b)=\eta\operatorname{Tr}(\beta_h b)$. This proves (4). After division by the explicit unit $\epsilon^{h+1}\eta^h(\eta-1)$, the characters at all depths agree under reduction and unramified base change. The function $G$ has not changed with $h$ or $p$; $\beta_h$ represents the original class (1).

### Exact ramification and ordinary étale trace

If $h>v$, let $r=h-v$. The additive character (3) over $K_h$ has upper break $r$: it kills $1+p^{r+1}\mathcal O_{K_h}$ and is nonzero on $1+p^r\mathcal O_{K_h}$. Its restriction to $L_h$ has break exactly
$$
                                  p^r-1 .                                \tag{5}
$$
For the upper bound, the Herbrand function of the level-$(h+1)$ Lubin–Tate extension at an integer $1\le r\le h$ is $\psi(r)=(p-1)(1+p+\cdots+p^{r-1})=p^r-1$. This follows from local reciprocity on units, whose successive principal groups have index $p$ after the tame index $p-1$, and is unchanged by unramified base extension.

For equality write $\beta_h=p^v b_0$. Its residue after division is nonzero and does not belong to $\mathbf F_p$, by $\sigma b_0=\eta^{-1}b_0$ modulo $p$. Hence there exists $\bar b\in k_h$ with $\operatorname{Tr}(\bar b)=0$ but $\operatorname{Tr}(\bar b_0\bar b)\ne0$, by nondegeneracy of the finite-field trace. Lift to $b\in\mathcal O_{K_h}$ of exactly zero trace: the integral trace of an unramified extension is surjective, so correct an arbitrary lift by a multiple of $p$. The element $x=\exp(p^r b)$ has norm one to $\mathbf Q_p$. By compatibility of the local Artin map, its image in $\operatorname{Gal}(L_h/K_h)$ is trivial, because the formal tower descends from $\mathbf Q_p$. Yet (3) is nonzero on $x$. In the compositum of $L_h$ and the finite character extension of (3), the Artin element of $x$ belongs both to the $r$-th upper group and to the subgroup fixing $L_h$. Herbrand's subgroup formula identifies that intersection with the $\psi(r)$-th upper group over $L_h$. This proves (5).

The character kills the units at depth $e=p^h(p-1)>p^r-1$, so it factors through units of $\mathcal O_{L_h}/p=k_h[\varpi]/\varpi^{e}$, using the parameter $\varpi=w(P_{h+1})$ of R40. As there, the curve morphism is $z\mapsto\bar G(z+P(\varpi))$ into this truncated unit group. Its pullback of the Lang torsor pushed out by $\rho_h$ is finite étale on $U$; the norm projection formula identifies every closed-point Frobenius with (4). This includes unramified degrees divisible by $p$.

At any marked point $T$ of $G$, factoring the translated parameter as a unit times $1-\varpi/j(x)$ times a constant-field scalar (with $j$ formal inversion and $x$ any compatible local parameter of the source) reduces the geometric inertia to $s_T=\pm2$ times the character of $1-Z\varpi$ at $Z=\infty$. Indeed the remaining units extend across the mark as invertible truncated series, by the formal factor theorem and the equality of the marked divisor on the integral model, and hence give unramified pullbacks of the Lang torsor. Constant multiplicative units have order prime to $p$. The coordinate $1/j(x)$ has a simple pole. For this precise principal-unit group and map, Katz's published Lemma 1.1 identifies the resulting Swan conductor at infinity with the largest unit-filtration index on which $\rho_h$ is nontrivial. One may embed the cyclic image into roots of unity of an auxiliary characteristic different from $p$ to use the rank-one-sheaf convention; the ramification groups of the finite character are unchanged. From (5) the curve break at *every* original mark is exactly $p^{h-v}-1$. The lower-order character reductions give in succession $p-1,p^2-1,\ldots,p^{h-v}-1$ as upper jumps of the ramified cyclic character. It is trivial for $h\le v$. In particular any finite valuation of the genuine local coefficient is witnessed at a finite depth on every marked inertia group.

The étale $[\pi]$-trace of R40 still acts by $\epsilon'$ on these characters at all precisions. On the open isogeny correspondence, extending unramified fields if necessary, the canonical lifts of all preimages of any $z$ are exactly the $[\pi]$-preimages of its canonical lift: the kernel is the ordinary étale line and lies among the canonical torsion lifts. In (4), sum over the finite Frobenius orbits of these preimages using trace from each residue field. This is the logarithm of the full isogeny norm $G(\widetilde z)^{\epsilon'}$, proving the eigencondition by closed-point Chebotarev. On constant $H^1$ this trace is $p$; on geometric proper $H^1_{\rm et}(E_{\bar k},\mathbf Z/p^h)$ it is multiplication by $p/\pi_{\rm et}=\bar\pi_{\rm et}$, as in R40. Both differ from $\epsilon'$ by units. Thus proper characters, including the actual ordinary étale line, introduce no ambiguity in these ramification readings.

The values of the fixed tame cross-unit alone cannot establish nonzero $\nu_d$: the two signs of a quadratic unit under $\sigma$ differ by units from $\eta$ at these primes, and its logarithm pairs to zero with the Frobenius eigenline in (3) after taking the full unramified trace. Establishing a finite $v$ for one of the two original classes at infinitely many study primes is still required; (4)–(5) remove any need to prove a unit first digit.

N. M. Katz, *Witt vectors and a question of Keating and Rudnick*, IMRN 2013, 3613–3638, [Lemma 1.1](https://doi.org/10.1093/imrn/rns144), [author's text](https://web.math.princeton.edu/~nmk/wittchar25.pdf). The local reciprocity and Herbrand conventions above are the usual upper-numbering ones from Serre, *Local Fields*, Chapters IV–V and XV.
