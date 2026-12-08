# R1373 — 原中央第三位在纯虚 CM 图上的完整二次迹

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-complete-quadratic-trace-on-purely-imaginary-cm-graphs-for-the-first-central-digit.md)。以下保留全部证明正文。

# The complete trace on purely imaginary CM graphs for the first surviving central digit

Put $K=\mathbf Q(\delta)$ with $\delta=i\sqrt3$, $D=E_{-648}$ and $f=72$. Fix the differential $dz=dx/(2y)$, $\Lambda=\Omega\mathcal O_K$ and $A=\sqrt3|\Omega|^2/(2\pi)$. The primitive conductor is $(72)$: the $K$-isomorphism between $E_{24}$ and $D$ preserves the CM character. [R1257](R1257-one-native-e24-weight-and-four-complete-partial-fourier-comparisons.md) gives its finite part as $\epsilon(b)=w(b)^{-1}$. Write $e(b)=w(b)$ on the units modulo $f$, extended by zero on nonunits. Thus $e(\bar b)=e(b)^{-1}$, $e(-1)=-1$, and the character is primitive at both bad primes. Put $T_b=\Omega b/f$ and
$$
 G(z,v)=\sum_{b\bmod f}e(b)\Theta_{T_b,0}(z,v),\qquad t_{i,j}=[z^iv^j]G.
$$
The sum omits the zero weights. The pole $1/v$ cancels and $t_{0,0}=0$ in characteristic zero by the central value of $D$. For a sufficiently large prime $p\equiv11,17\bmod24$, set $n=p+1$. [The two-slot reduction](../notes/2026-12-08-the-supersingular-two-slot-reduction-of-the-actual-high-central-hecke-values.md) and [the exact toric comparison](../notes/2026-12-08-the-exact-valuation-of-one-rank-two-central-value-in-the-original-first-toric-moment.md) give
$$
 H_{D,p}=(n!)^2t_{n,n},\qquad M_1\ne0\Longleftrightarrow v_p(t_{n,n})=0.
$$
We express this same digit by a single-curve trace with an explicit quadratic additive character and a paired edge contribution. All valuations use one embedding above $p$, extended to roots of unity prime to $p$ as needed.

## The only polar coefficient in the diagonal range

Take $s=x^{-1/2}$ with $s=z+O(z^2)$ at the origin, so
$$
 z=\int_0^s(1+d s^6)^{-1/2}ds,\qquad d=-648.
$$
Through degree $2p+5$ this series and its compositional inverse are $p$-integral for $p>11$. The only potential integration denominators divisible by $p$ are $p,2p$, neither congruent to $1$ modulo $6$. Thus all needed coefficients of $x(z)=s(z)^{-2}$ are integral. Write
$$
 S(z)=\log(\sigma(z)/z),\quad s_n=[z^n]S(z),\quad S_0(z)=S(z)-s_nz^n .
$$
In the indicated range $S$ is supported on positive multiples of six and has coefficient $-[z^{m-2}]x(z)/(m(m-1))$ at such $m$. Up to $2n+1$ the only possible denominator divisible by $p$ occurs at $m=n$. Hence $p s_n$ and the truncation of $S_0$ are integral. In fact $p s_n$ is a unit. The Cartier identity $\partial^{p-1}x=-\kappa$ of the two-slot reduction gives $[z^{p-1}]x(z)\equiv\kappa$: compute the constant term in $s$, using the integral logarithm through the needed order. The Laurent term $z^{-2}$ contributes $p! z^{-p-1}$, which reduces to zero, including its constant term, while $(p-1)!\equiv-1\bmod p$. It follows that $p s_n\equiv-\kappa\bmod p$.

The one-variable functions
$$
 q_T(z)=z e^{-z\bar T/A}\frac{\sigma(T+z)}{\sigma(T)\sigma(z)}
$$
have integral unit Taylor series through degree $2n+1$ after a fixed finite exclusion. Indeed the factor after $z$ has the constant period multipliers $\exp((T\bar\lambda-\bar T\lambda)/A)$ of order dividing $f$. Its $f$-th power is the rational function on the elliptic curve of divisor $f[-T]-f[O]$ normalized to leading coefficient $1$ at $O$. Thus $(s\,q_T/z)^f$ is an integral local unit with value $1$ for all sufficiently large $p$. Its $f$-th root with value $1$ is integral, and $z/s(z)$ is an integral unit in the required range. These statements also prove that the fixed marked series have algebraic coefficients. For example $a_T=q_T'(0)$ is in the fixed point field; directly a fixed smoothing integer $c_0>1$, $c_0\equiv1\bmod 6f$, gives $a_T=(\partial\log(\sigma^{c_0^2}/\sigma\circ[c_0]))(T)/(c_0(c_0-1))$.

Define $\Delta S_0=S_0(z+v)-S_0(z)-S_0(v)$ and $\Delta_n=(z+v)^n-z^n-v^n$. Then
$$
 vG(z,v)=B(z,v)\exp(s_n\Delta_n),\qquad
 B=\exp(\Delta S_0)\sum_b e(b)\frac{q_{T_b}(z+v)}{q_{T_b}(z)} .
 \tag{1}
$$
This follows from the actual sigma quotient on each translated mark. The exponential with $S_0$ has integral coefficients in our range since its argument starts in degree six, so all contributing factorials are units. The weight sum gives $B(z,0)=0$, and its degree-one part is $v\sum_b e(b)a_{T_b}=0$. Put $J=B/v$. It is integral through degree $2n$, has zero constant, and equals $G$ through total degree $n$. At total degree $2n$ the quadratic term of the polar exponential multiplies the exact zero constant. Hence every $t_{a,b}$ with $a+b=2n$ has valuation at least $-1$, and exactly
$$
 t_{n,n}=[z^nv^n]J+s_n\sum_{i=1}^{n-1}{n\choose i}\,t_{n-i,i}.     \tag{2}
$$
This retains the low degree-$n$ correction together with the degree-$2n$ coefficient of an integral two-variable series.

## Reciprocal Fourier exchange of the marked source

For $q\in\Lambda/f\Lambda$ put $\langle T,q\rangle=\exp((T\bar q-\bar Tq)/A)$ for $T\in E[f]$. This is a perfect pairing by unimodularity of the period-lattice alternating form. There is an identity of meromorphic functions
$$
 \sum_{T\in E[f]}\langle T,q\rangle\Theta_{T,0}(z,v)
                  =f\Theta_{q/f,0}(v/f,fz).
 \tag{3}
$$
Indeed as functions of $z$ the two sides have the same multiplier under $\Lambda$ and the same simple residues at $z=-T$. On the right use symmetry of the two untranslated variables and the shift by the period $-fT$ in the first variable. Its residue is $e^{-v\bar T/A}\langle T,q\rangle$. Their difference is a holomorphic section of the nontrivial degree-zero line with the given multiplier for generic $v$, hence zero. Meromorphic continuation gives (3) for all $v$.

Let $g_-(u)=\sum_b e(b)\langle T_b,\Omega u\rangle^{-1}$. For units the change of variables $b\mapsto b\bar u$ gives $g_-(u)=g_-(1)e(\bar u)^{-1}=g_-(1)e(u)$. At a nonunit $u$ the additive character loses at least the final conductor layer at a divisor of $f$; multiplication by a unit in that kernel with nontrivial $e$ makes the sum vanish. Finite Fourier inversion in (3) now gives $G(z,v)=g_-(1)G(v/f,fz)/f$. The constant is $+1$. Indeed [the fixed auxiliary-prime nonvanishing](../notes/2026-12-08-simultaneous-eventual-nonvanishing-of-the-two-moving-central-hecke-values-at-one-auxiliary-prime.md) gives one nonzero $t_{n,n}$, on which exchange acts without a power of $f$. Consequently
$$
       g_-(u)=f e(u),\qquad
       \sum_b e(b)\langle T_b,\Omega u\rangle=-f e(u),\qquad
       t_{i,j}=f^{\,i-j}t_{j,i}.                                      \tag{4}
$$
The negative sign in the middle identity is $e(-1)$. Lucas's congruence reduces the low sum in (2) modulo $p$ to $t_{p,1}+t_{1,p}$. Since $t_{n,n}$ is integral by the exact toric comparison and $p s_n$ is a unit, the low sum vanishes modulo $p$. Equation (4) and $f^{p-1}=1\bmod p$ imply $t_{p,1},t_{1,p}\in p\mathcal O$. Applying (1) at bidegree $(2p,2)$ shows $t_{2p,2}$ integral: the only nonzero Lucas term in its low polar contribution is $t_{p,1}$. The exchanged endpoint $t_{2,2p}$ is integral as well.

## Arithmetic residues on the CM graphs

For any positive integer $k$ divisible by $2f^2$ with $p\nmid k$, put $c=\delta k$. The germ $G_c(z)=G(z,cz)$ extends to an elliptic function on the original period torus. Under $z\mapsto z+\lambda$ the terms linear in $z$ in its factor of automorphy vanish because $c+\bar c=0$. For an individual mark the remaining factor is
$$
 \exp((c|\lambda|^2+T_b\overline{c\lambda}-c\lambda\bar T_b)/A)=1 .
$$
Here $\lambda=\Omega u$ and $f\mid k$. The first-slot simple pole at $-T_b$ contributes residue $e(b)\exp(c|T_b|^2/A)=e(b)$. The other possible poles are $W=\Omega u/c$, $u\bmod c$. At $cW=\Omega u$ the second-slot residue after pullback is
$$
 \frac1c\exp(W\overline{\Omega u}/A)
               \sum_b e(b)\langle T_b,\Omega u\rangle
       =-\frac f c\exp\!\left(-\frac{2\pi i N(u)}{3k}\right)e(u).
 \tag{5}
$$
These phases are independent of the representative of $u\bmod c$: the change in $N(u)$ is divisible by $3k$, using $\operatorname{Tr}(\delta\mathcal O_K)\subset3\mathbf Z$. Since $f\mid c$, the old weight is also well defined. At an intersection of the two pole sets the Kronecker principal part is $1/z'+1/v'$. The two simple residues add there. In fact $u=-cb/f$ is then a nonunit modulo $f$, so (5) vanishes. At $O$ the total second-slot residue is zero. Equality of residues expresses $G_c$ as a sum of translated zeta functions with these weights, up to a constant: its residues sum to zero by properness, so that zeta sum is elliptic. For $\partial=d/dz$ its exact $2n$ coefficient is therefore
$$
 [z^{2n}]G_c
 = [z^{2n}]\sum_b e(b)\zeta(z+T_b)
   +\frac f{c(2n)!}
     \sum_{\substack{u\bmod c\\(u,f)=1}}
       e(u)\exp\!\left(-\frac{2\pi i N(u)}{3k}\right)
                       \partial^{2n-1}x(-\Omega u/c).
 \tag{6}
$$
The constant in passing between zeta and reduced zeta has no influence here. Indeed the analytic derivative of zeta is $-x$. Formula (6) gives algebraic coefficients with their specified phases and with all moving points prime to the study prime.

For each Teichmüller unit $\tau\in\mu_{p-1}\subset\mathbf Z_p^\times$, choose any positive $k_\tau\equiv0\bmod 2f^2$, $k_\tau\equiv\tau\bmod p^3$. Let $A_p$ be the average of (6) for these $k_\tau$ with weights $\tau^{-2}/(p-1)$. The first, fixed old term cancels exactly. On the polynomial $[z^{2n}]G(z,\delta k z)$ the replacement of $k_\tau$ by $\tau$ costs $p^2$, since all coefficients have valuation at least $-1$ by (1). Finite character orthogonality then gives
$$
 A_p\equiv \delta^2t_{2p,2}+\delta^{p+1}t_{p+1,p+1}
                                 +\delta^{2p}t_{2,2p}\pmod {p^2}.
 \tag{7}
$$
All three terms are integral and $\delta$ is a unit. They are precisely the slots of the original local tame character: the exponent of the CM character of $t_{2n-j,j}$ on $\mathbf F_{p^2}^\times$ is $2n+1-(p+1)j$, which equals $1$ modulo $p^2-1$ exactly for these three values of $j$. Equations (4) and (7) recover $t_{n,n}$ modulo $p^2$ from the trace and the single endpoint $t_{2p,2}$. This keeps the endpoint with both of its indicated unit factors.

## The two residual Selmer bounds on the edge

In the period and polarization conventions of [R1267, (9)](R1267-all-fixed-native-cartier-windows-as-complete-kronecker-expressions.md), the heat identity gives
$$
 t_{lp,l}=\frac{(l(p-1))!}{(lp)!\,l!}\,\mathrm{GM}^{l} f_{l(p-1)},
 \qquad f_m=[z^m]\sum_b e(b)(\zeta(T_b+z)-\bar T_b/A).
 \tag{8}
$$
Here $l=1,2$. The period-pair expression is absolutely convergent for these $m\ge2$. We describe how the integral row of [R1266](R1266-integral-gauss-manin-rows-native-normal-jets-and-the-complete-second-square-compensation.md) applies at this conductor. Base change to a fine old level carrying the $72$-torsion labels and use the weighted product of the shifted $5$-smoothed division units in the external coefficient ring. These products mean linear combinations of units after tensoring the multiplicative group with the fixed finite character ring. For each degree-$p$ quotient $\varphi:E\to E/C$ in the marked deformation, the rigidified division-unit distribution is $\operatorname{Norm}_\varphi(\theta_5(T_b+P))=\theta_5(\varphi T_b+\varphi P)$, in either consistently chosen inverse convention. This follows also by multiplying over the kernel, comparing divisors of the $5$-smoothed units and using the canonical rigidification; the unique division unit with Kato's smoothing and norm distribution supplies the same scalar on both sides. Equivalently use its logarithmic derivative, for which a base-dependent constant disappears identically on the whole marked family. The old sections on the quotient are exactly $\varphi T_b$, so summation commutes with this distribution. Under Frobenius return the labels are permuted by $[-p]$ with $e(-p)=1$. This realizes the fixed family by Tsuji's uniqueness of the norm-compatible universal lift, as in R1266; multiplying by a norm-compatible family of base constants has zero positive fiber derivatives on every fiber.

On the CM fiber the first projector of the actual Kato unit has the indicated old weights. The CRT reindexing of the $p^{-1}/72$ mark gives $-w(b)$, with denominator $2592$, and the common $p$-mark changes by a unit, as in [the complete rational coupling, (1)–(3)](../notes/2026-12-07-the-complete-rational-e24-coupling-on-all-inert-primes.md). At general fibers the multiplication formula identifies $\partial^m$ of the smoothed logarithmic derivative with that of the unsmoothed marked zeta sum times $\pm(25+5^{m+1})$. Indeed $[5]T_b=T_{5b}$ and $e(5)=-1$ on the entire marked family. Any $z$-constant is killed for $m\ge2$. Thus their relative weight-$(m+1)$ forms, and therefore their covariant derivatives, agree up to that same factor. It is a unit for $m=l(p-1)$ and large $p$.

For the residual Selmer bound, on arbitrary local Coleman units on the deformation let $g=\partial\log U$, $I_m=\partial^m g|_O$ and $g_0=g(O)$. If $\mathcal A$ is the Hasse invariant, $\partial^p=\mathcal A\partial$ and the logarithmic identity give $I_{l(p-1)}=\mathcal A^l g_0-\mathcal A^{l-1}g_0^p$ modulo $p$. At the supersingular center $\mathrm{GM}^l I_{l(p-1)}$ on the physical tame $1$ projector is a scalar times $g_0$. The other scalar term has physical tame exponent $p$. Physical powers are taken before extending the row to external coefficients. The $g_0$ functional kills the residual finite Kummer subspace by the dual exponential in the integral unit normalization of [R1262](R1262-the-entire-selmer-determinant-and-both-integral-native-coefficient-windows.md). Covariance under old-trivial CM isogenies gives its exact character $\rho^{lp+1}\bar\rho^{-l}$. Its tame exponent is $lp+1-lp=1$. The CM de Rham splitting is integral at this unramified prime and $l<p$, so the row is integral on all local units. Residual invariants of the two dual lines at $p$ vanish. At $2,3$ nontrivial old inertia gives no extra invariants for large $p$. The Kato norm to $K(D[p])$ has prime-to-$p$ index $432$ and the rational $3$-isogeny identifies usual residual Selmer groups. The same entire-Selmer determinant argument of R1262 therefore gives $v_p(\mathrm{GM}^l (l(p-1))! f_{l(p-1)})\ge s$, with $s=\dim_{\mathbf F_p}\operatorname{Sel}_p(D/\mathbf Q)$. Since $v_p((lp)!)=l$,
$$
                 v_p(t_{p,1})\ge s-1,\qquad v_p(t_{2p,2})\ge s-2 .
 \tag{9}
$$
Only the two small horizontal orders enter. For an infinite usual primary group $s\ge4$ by usual Selmer corank parity and rational rank two. Equations (4), (7), (9) and the exact toric valuation force the complete quadratic trace $A_p$ into $p^2$ at such a prime; its failure is sufficient for finite usual primary group. Neither this trace nor its depth bound proves a frequency for that failure.