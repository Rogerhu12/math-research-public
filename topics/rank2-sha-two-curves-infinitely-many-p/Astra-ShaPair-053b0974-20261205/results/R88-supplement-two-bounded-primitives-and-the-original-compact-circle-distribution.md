# The two bounded first primitives and the Archimedean distribution of their trace-zero values

Use the notation of R43, R45, R85, R87 and [R88](R88-the-original-trace-zero-primitive-and-its-exact-two-prime-integrality.md). Thus $g=1+p,\ q=p^j,\ Q=p^{j-1},\ B_{a,j}=C\bar\pi^j m_{a,j}$, $A_{r,j}=\sum_{\ell(a)=r}B_{a,j}$ on unit classes, and $X_{r,j}$ is the canonical trace-zero solution of $X_{r+1,j}-X_{r,j}=A_{r,j}$. All primes below are sufficiently large split study primes. The following gives a bounded-order Archimedean distribution on a single fixed compact circle bundle whose finite Abel readings are exactly these $X$. It also determines the boundary oscillations on each of the original tame fibres.

## Both finite-place first primitives with all constants

At either connected ordinary embedding let $\nu=(p-1)^{-1}\sum_{\epsilon\in\mu_{p-1}}[\epsilon]_*\mu_d$, and use its integral principal series $M(T)$. Put $m=M'(0)$. In this paragraph $u=\varepsilon_d/\beta$, where $\beta$ is the local CM unit root ($\bar\pi$ at the chosen original embedding), and $s=p/\beta^2$. The original R45 scaling is $\nu|_{p\mathbf Z_p}=u[s]_*\nu$. There is a unique bounded integral tame-invariant measure $\eta$ with
$$
       ([g]_* -1)\eta=\nu,\qquad \eta|_{p\mathbf Z_p}=u[s]_*\eta .
$$
On units its principal series is $M(T)/T$, so its unit mass is $m$. Use the second formula for each successive annulus. The total mass must be $m/(1-u)$; here $1-u$ is a unit since the CM elliptic trace is even and $|a_p|\le2\sqrt p$, so the unit root reduces to neither $1$ nor $-1$ for all sufficiently large $p$. To glue the annuli, integrate $f-f(0)$ on each annulus and sum the convergent series, then add $m f(0)/(1-u)$. The identities hold annulus by annulus and on the total mass, proving them on all of $\mathbf Z_p$. Uniqueness follows from multiplicative Iwasawa translation on the unit annulus, and the total mass condition at zero. In particular $\eta(p^j\mathbf Z_p)=u^j m/(1-u)$.

For $a$ a unit with $\ell(a)=r\bmod Q$, the original embedding gives
$$
       X_{r,j}=-C\bar\pi^j(p-1)\eta(g^{-1}a+q\mathbf Z_p)+ C\bar\pi^j m/Q.             \tag{1}
$$
Indeed $\nu(a+q\mathbf Z_p)=\eta(g^{-1}a+q\mathbf Z_p)-\eta(a+q\mathbf Z_p)$. The first term in (1) has the required first difference; its average over $r$ is $-C\bar\pi^j m/Q$. On the opposite connected embedding write $m_*,u_*,\widehat\eta_*$ for the corresponding derivative, scalar and bounded Amice transform. R87 gives
$$
 X_{r,j}=C c_{d,p,j}(p-1)\left\{\widehat\eta_*(aS_j)-
    u_*^{j-1}m_*\, {p u_*-1\over (1-u_*)(p-1)}\right\}.                          \tag{2}
$$
Here evaluation is in the smooth connected multiplicative frame at the actual division point. The first term has the required first difference by R87. Its average before multiplying by $C c_{d,p,j}(p-1)$ is the mean over all primitive $q$-th roots, because $\eta_*$ is tame invariant. The normalized Ramanujan sum at $x$ is $1$ for $x\in p^j\mathbf Z_p$, $-1/(p-1)$ for $v_p(x)=j-1$, and zero elsewhere. The integral of this function gives exactly the subtracted term in (2).

The real algebraic tangent and rational Hurwitz series of $P_d$ identify the conjugate formal models over the two completions; one can transport the multiplicative frame by conjugation. Any further ordinary frame change scales the additive measure argument by a unit $b\in\mathbf Z_p^\times$, since the endomorphisms of the multiplicative formal group are the $[b]$. It multiplies $M(T)$ by $(1+T)^{\ell(b)}$ (or its inverse under the opposite convention), and preserves the vanishing of its derivative since $M(0)=0$. Thus $m=0$ implies $m_*=0$. In that case (1) and (2) yield the genuine two-place reciprocal equality
$$
         \bar\pi^j\eta(g^{-1}a+p^j\mathbf Z_p)
                     =-c_{d,p,j}\widehat\eta_*(aS_j)                              \tag{3}
$$
on units, via the common algebraic value $-X_{r,j}/(C(p-1))$. It extends to the nonunits by the exact R45 scaling proven above for $\eta$, $pS_{j+1}=[\bar\pi_\pi^2]S_j$ and $c_{j+1}=\varepsilon_d c_j$. At zero its two values vanish by the total and inner-disk mass formulas. This distinction between a raw primitive and its trace-zero normalization is relevant even though (1), (2) hold without a vanishing assumption.

## One compact space and a uniform distribution order

Write $\Lambda=\mathbf Z[i],\ D=4d,\ F(w)=P_d(2\Omega w)$, and
$$
 {\cal C}_D=(\mathbf C\times S^1)/\{(w,t)\sim(w+h,t e^{-i\pi D\operatorname{Im}(\bar h w)}),\ h\in\Lambda\}.
$$
The lattice action is consistent as $D$ is even. The smooth function
$\Phi([w,t])=t\,e^{-\pi D |w|^2/2}F(w)$ is well defined by the doubled-lattice theta multiplier. Give the bundle its product area/Haar probability measure. The finite covering
$\delta_g[w,t]=[gw,t^{g^2}]$ for positive integer $g=1+p$ is well defined by exactly the same multiplier and preserves this probability measure. Put $U_g f=f\circ\delta_g$. In a complex embedding let $v=1/\alpha,\ N\alpha=q$ for the opposite Gaussian division group. If its actual generator $S_j$ is $k v\bmod\Lambda$, $k\bmod q$ a unit, let
$$
              x_{a,j}=[ka/\alpha,e_q(c k^2 a^2)],\qquad e_q(t)=e^{2\pi i t/q}.
$$
The opposite chirp $c$ is exactly that in the R85 house formula, applied to $\alpha$ ($4c\,\operatorname{Re}\alpha=D\operatorname{Im}\alpha\bmod q$). The definition depends only on $ka\bmod q$: changing by $q$ translates along the collinear lattice vector $\bar\alpha$ and leaves the phase unchanged. With $K_j^0=C\iota(c_{d,p,j})$, R87 therefore gives $\iota B_{a,j}=K_j^0\Phi(x_{a,j})$ and $\delta_g x_{a,j}=x_{ga,j}$. This uses the actual arithmetic phase of every signed value.

Define ${\cal Z}_g(\rho)=-\sum_{m\ge0}\rho^m U_g^m\Phi$ for $0<\rho<1$, where the convergence is uniform. In the Fourier decomposition under vertical circle rotation, the terms $U_g^m\Phi$ have pairwise distinct central characters $g^{2m}$ and the same $L^2$ norm. For every $s>0$ give the completion the norm
$\|V\|_{-s,\mathrm{vert}}^2=\sum_{n\in\mathbf Z}(1+n^2)^{-s}\|V_n\|_2^2$. The limit ${\cal Z}_g=\lim_{\rho\uparrow1}{\cal Z}_g(\rho)$ exists in each such space, uniformly bounded in every $g\ge2$; these spaces define distributions by testing against smooth functions. We have $(U_g-1){\cal Z}_g=\Phi$. Furthermore, any distributional solution has component $-\Phi$ at frequency $1$ and $-U_g^m\Phi$ at every $g^{2m}$: pullback multiplies a central character by $g^2$, and so coefficient comparison inducts from $1$. No $L^2$ solution or solution in finitely many fixed theta degrees exists. This is a statement about the actual expanding multiplication on the old Hodge bundle.

The exact finite reading of this distribution uses Abel regularization. For every $j,r$, with $\ell(a)=r$,
$$
     \iota X_{r,j} = K_j^0\lim_{\rho\uparrow1}
          \sum_{\epsilon\in\mu_{p-1}} {\cal Z}_g(\rho)(x_{\epsilon a,j}).               \tag{4}
$$
Indeed the right-hand side before its limit is $-\sum_{m\ge0}\rho^m \iota A_{r+m,j}$. Sum over one period $Q$; the numerator has sum zero, and its derivative divided by $Q$ gives $Q^{-1}\sum_{m=0}^{Q-1}m\,\iota A_{r+m,j}$. This proves (4) for the same finite FFT and layer traces without applying a pointwise evaluation map to a Sobolev distribution.

## What happens on the genuine vertical radial approach

At a fixed $j$ suppress $\iota,j$ in $A,X$ and put $b=g^2$. The holomorphic filling of the central Fourier series inside the unit circle, evaluated on the actual tame fibre at vertical modulus $e^{-y}$, is, with the same normalization,
$$
                        -\sum_{m\ge0} A_{r+m} e^{-y b^m}.
$$
For $y=t b^{-nQ}\to0,\ t>0$, it tends to the convergent expression
$$
     L_r(t)=-\sum_{m\in\mathbf Z}A_{r+m}\big(e^{-t b^m}-{\bf 1}_{m<0}\big).
$$
This follows by reindexing and subtracting $n$ complete zero-sum periods. The convergence is uniform on compact intervals of $t>0$; $L_r$ is periodic in $\log t$ of period $Q\log b$. Since $L_{r+1}(t)=L_r(t/b)+A_r$ and $\sum_r L_r(t)=0$, its mean in one logarithmic period is exactly $X_r$.

Put $\widetilde A(k)=Q^{-1}\sum_r A_r e^{-2\pi i k r/Q}$, and use the same convention for $X$. For integer $h\ne0,\ \omega_h=2\pi h/(Q\log b)$, the Fourier coefficient of $L_r(e^x)$ at frequency $\omega_h$ equals
$$
          {\Gamma(1-i\omega_h)\over i\omega_h\log b}\,
                         e^{-2\pi i h r/Q}\widetilde A(-h).                         \tag{5}
$$
To verify it, differentiate the convergent lattice sum in $x$, group $m$ modulo $Q$, and integrate the derivative against $e^{-i\omega_h x}$ on one period. The translates of that interval tile the real line, and $u=e^x b^m$ gives $\int_0^\infty e^{-u}u^{-i\omega_h}\,du=\Gamma(1-i\omega_h)$. Integration by parts gives (5).

Since $\widetilde A(k)=(e^{2\pi i k/Q}-1)\widetilde X(k)$, Parseval in $x$ gives absolute constants $c>0$ and $1$ satisfying
$$
 c\,{1\over Q}\sum_v|X_v|^2
   \ \le\ {1\over Q\log b}\int_0^{Q\log b}|L_r(e^x)-X_r|^2\,dx
   \ \le\ {1\over Q}\sum_v|X_v|^2 .                                                    \tag{6}
$$
Indeed for each class $k/Q=\theta\bmod1,\ k\ne0$, the multiplier squared after aggregation of lifts is
$\sum_{m\in\mathbf Z}|\Gamma(1-2\pi i(m+\theta)/\log b)|^2(\sin(\pi\theta)/(\pi(m+\theta)))^2$. The gamma factor has modulus at most one by its integral; the remaining squares sum to one by Fourier series Parseval for $e^{2\pi i\theta x}$ on $[0,1]$. For the lower bound take the lift nearest zero. Its sinc factor is at least $2/\pi$ in absolute value, and $\Gamma$ is zero-free with a positive minimum in modulus on this fixed compact segment, as $b\ge4$. These estimates do not discard any tame sign. The [companion Archimedean estimate](R88-supplement-the-two-sided-archimedean-spectral-budget-of-the-original-primitive.md) gives $Q^{-1}\sum|X_v|^2\gg_{p,d}j$ at each fixed $p$. Thus each full tame fibre at sufficiently deep levels has actual persistent radial oscillations, with the logarithmic average (4) as its centre.

The conditional finite-place conclusion (3) and the unconditional compact-distribution calculation refer to the same signed algebraic values. Integrality of these Abel averages at every level has not been shown to contradict the unbounded Archimedean energy or the lacunary central character support.

## Verification

The complete source draft is immutable blob `b177c885f3a953f310805af0ccc360655dbb5c60`. The dedicated overall reviewer and the root independently checked the full proof, including the inverse-$g$ cell in (1), the complete Ramanujan mean in (2), the exact circle-bundle multiplier and arithmetic chirp, the finite full-tame Abel limit, and the Mellin–Gamma multiplier and aggregation of every frequency in (5)–(6). The distributions have controlled order on one fixed compact space; they are not asserted to lie in a fixed finite-dimensional theta space. Their exact regularized readings do not give ordinary point evaluations on distributions or a contradiction to global integrality.
