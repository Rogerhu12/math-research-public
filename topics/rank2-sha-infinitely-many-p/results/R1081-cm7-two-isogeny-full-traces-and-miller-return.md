# R1081: Two integral isogeny traces and the complete translated Miller terms

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-29。

**已证明的是以下完整恒等式及其所明示的后果。** 固定曲线输入见[CM−7原曲线、角色与旧上同调](../notes/2026-11-29-cm7-real-characters-and-old-cohomology-line.md)。坏通常 Sha 到原完整双杯积消失的包含仍未证明，主目标未完成。

The fixed physical objects are those in the published note 2026-11-29-cm7-real-characters-and-old-cohomology-line. Here $K=\mathbf Q(\sqrt{-7})$, $B=X_0(49)^{(5)}$, $E=B^{(2)}$, $\mathfrak f_B=5\sqrt{-7}\mathcal O_K$, $\epsilon(t)=(t/7)(\chi_5\circ N)(t)$, and $\theta=\chi_8\circ N$. On $B$ choose the three physical CRT generators of $B[\mathfrak f_B]$, $B[\mathfrak t^3]$ and $B[\bar{\mathfrak t}^3]$. The full primitive points are $T\in B[\mathfrak f_B]$ and $S=iC_++jC_-$ for odd $i,j\bmod 8$. The normalized units $V,F,U$ have divisors $\sum_T\epsilon(T)[T]$, $\sum_S\theta(S)[S]$, and $\sum_{T,S}\epsilon(T)\theta(S)[T+S]$, and each has value one at $O$. The last two functions have Galois character $\theta$. Additive notation for multiplication of units is used throughout. Thus $V,U$ invert under $P\mapsto-P$, while $F$ is even. Comparison of divisors followed by evaluation at $O$ gives $U(P)=\sum_S\theta(S)V(P+S)=\sum_T\epsilon(T)F(P-T)$. All Tate frames and the prime-to-$p$ twist transport are the physical ones. The two fixed curves have arithmetic ranks at least two and zero, respectively for $E$ and $B$. This proof uses the latter as a reference. The final identities are conclusions about the full two-slot reader. They do not assert the unresolved vanishing of that reader.

## The two finite Fourier decompositions and the separated beta slot

Use the notation of the real 78400v1/analytic-rank-zero 1225 pair above. (The reference is $X_0(49)^{(5)}$, regardless of label.) Choose $p$ split completely in the ray field of modulus $8\mathfrak f_B$ over $K$; the modulus is stable under conjugation. Then the physical generators $\pi,\beta$ are $1$ modulo $8\mathfrak f_B$, and $p\equiv1\bmod8$. This is a fixed positive-density family. Let $A_1\in B[\pi]$, $B_1\in B[\beta]$ be primitive. Fix a square root of $-1$ in $\mathbf Z_p$. Fix $C=C_++C_-$, $H=B[4]=\langle2C_+,2C_-\rangle$. Choose an additive character $\kappa$ of $H$ with $u=\kappa(2C_+),v=\kappa(2C_-)\in\{\pm i\}$. Set
$$
 \operatorname{div}F_\kappa=\sum_{h\in H}\kappa(h)[C+h],\quad F_\kappa(O)=1,\qquad
 Y_\kappa=16^{-1}\sum_{h\in H}\kappa(h)t_hV .
$$
These are genuine functions in the multiplicative group tensored with $\mathbf Z_p$; for instance each $8[C+h]-8[O]$ is principal and $8$ is invertible. Translation gives $t_hY_\kappa=\kappa(h)^{-1}Y_\kappa$. The group $G=(\mathbf Z/8)^{\times 2}$ acts in full even after adjoining $B[\mathfrak f_Bp]$, by the ray CRT with generators $z\equiv1\bmod\mathfrak f_Bp$; one can also keep the prime-to-$8$ auxiliary torsions fixed. Write $e_\eta$ for its normalized idempotents. Its subgroup $G^+=\{1,5\}^2$ fixes $\kappa$, acts on $Y_\kappa$ trivially and on $F_\kappa$ by $\vartheta$ (moving $C$ by $4C_\pm$ has value $-1$). The four characters trivial on $G^+$ are $1,\delta_+,\delta_-,\delta=\delta_+\delta_-$, where $\delta_\pm=\chi_{-4}$ on one coordinate and $\delta=\chi_{-4}\circ N$. The one-dimensional Fourier sum over $1,3,5,7$ is $(1-u)/2$, yielding
$$
 c_\kappa=(1-u)(1-v)/4,\quad e_\vartheta F_\kappa=c_\kappa F,\qquad
 e_\vartheta(t_CY_\kappa)=(c_\kappa/16)U.
$$
The last function is normalized since the odd $V$'s opposite evaluations cancel after projection. Other harmless constants disappear after the inverse $a$-weight. Globally
$$
 e_1 Y_\kappa=(1-t_{4C_+})(1-t_{4C_-})V/16 .
$$
For $T_\pm=4C_\pm$ and $\tau=(1+\sqrt{-7})/2$ the complete $\ker\tau$, $\ker\bar\tau$ and $B[2]$ norms of $V$ have Euler scalars $\epsilon_B(\tau)^{-1}=-1$, $\epsilon_B(\bar\tau)^{-1}=-1$, $\epsilon_B(2)^{-1}=1$. In the $a^{-1}$-weighted global first layer the corresponding scalar multipliers are $-\tau_\pi,-\bar\tau_\pi,2$. Thus the four-sign numerator has base value $[4-2(-\tau_\pi)-2(-\bar\tau_\pi)+2]x=8x$. In particular $X_1=x/2$. For one-sided $\delta_\pm$, $e_{\delta_\pm}Y_\kappa$ is an even function up to a constant: negating all $h$ acts by $\delta_\pm(-1)=-1$, whereas $V$ is odd. Its inverse $a$-weight vanishes exactly. The last $X_\delta$ is a fixed unit multiple of the genuine primitive $\pi$ value of $B^{(-1)}$: in each $\mathbf Z/4$ coordinate the antisymmetrization $\kappa(j)-\kappa(-j)$ vanishes at even $j$ and is a nonzero scalar times $\chi_{-4}(j)$ on odd $j$.

For each $\lambda$ in the old split finite–singular construction, take the associate $\alpha=-\psi_B(\lambda)\equiv1\bmod 8p$ and $\vartheta(\lambda)=1$, with $p\parallel N\lambda-1$. It has $\epsilon_B(\alpha)=-1$. Use the first $\lambda$-ray derivative $Z_\lambda$ of the $\beta$-quadratic $W(F_\kappa)=\sum_{b\ne0}b^{-2}F_\kappa(bB_1)$ and the rank-zero slot $[\beta]^*Y_\kappa$. The latter pullback multiplies its base $\pi$-Kummer value by $\beta_\pi\in\mathbf F_p^\times$; it commutes with $\alpha$ and all the $8$-translations. Hasse norm, Kummer transfer and the derived class are $G$-equivariant with the $\lambda$ labels held fixed. Therefore $e_\vartheta$ on the exact full pairing keeps precisely
$$
 \beta_\pi\Big({c_\kappa\over2} Z_\lambda(W)\cup x
       +Z_\lambda(W_\delta)\cup X_\delta\Big),
 \qquad W_\delta=W(e_{\vartheta\delta}F_\kappa).
$$
The omitted two terms have the identically zero base $X_{\delta_\pm}$ just proved. Integer lifts must use Teich coefficients and then reduce; the complete $\beta$ sum of an inverse-square weight is zero. A field extension of $p$-power degree has nowhere been used to cancel a class; the initial derivative is descended before use of the projection formula.

The multiplication angles of $W,W_\delta$ differ by the nontrivial $\delta$. Thus at $\lambda$ the Kummer-linear singular value of $W_\delta$ can be made zero while that of $W$ is nonzero, by the same Chebotarev choice on inequivalent semisimple lines (if $W_\delta=0$, its singular value is already zero). The coefficient $L\delta$ also has old $H^1$ dimension one. Indeed use the CM form $\psi_B\nu'$ with $\nu'((z))=\chi_{-8}(z\bmod\mathfrak t^3)\epsilon_7(z)$; the two odd values on $-1$ cancel, and $\nu'/\nu'^c=\vartheta\delta$. The $p$ and Weston checks are the preceding ones including the parity of $a_p(B)$. With both strict old cups annihilated by a test $P$ and the original central commutator varied, the first term can therefore still be detected if the usual corank $s\ge4$ and the old reduction/strict comparison is made. At that dimension the strict test space has dimension at least three; only two fixed old functionals need be annihilated. This applies to the real curve with its own global Poitou–Tate and CM comparison, not by identifying its old classes with those of 89.


# The two full isogeny traces on the real CM curve 78400v1

Use the fixed objects and positive-density primes of the CM−7 real-character note. The conventions here are additive for multiplication of units, and $\{f,g\}$ is the ordered Kummer cup. Write $\theta=\chi_8\circ N$; $\epsilon=\epsilon_B$ is the finite character of $B=X_0(49)^{(5)}$. In the split ordinary $p=\pi\beta$, the distinguished generators are both $1$ modulo $8\mathfrak f_B$. Let $A,B_p$ generate the physical kernels of $[\pi],[\beta]$; these notations denote points, the letter $B$ without a subscript denotes the curve. Identify the one-dimensional $p$-kernels with the additive group of $\mathbf F_p$. In subscripts $T$ ranges over the actual primitive $\mathfrak f_B$-marks and $\epsilon(T)=\epsilon(t)$ for its physical label $t$. Let $C_8=C_++C_-$, $T_0=4C_8$, $H=B[4]$. Choose $\kappa$ as in the finite Fourier calculation, $\kappa(2C_\pm)=u_\pm\in\{i,-i\}$ and $c_\kappa=(1-u_+)(1-u_-)/4$. Thus
$$
\operatorname{div}F_\kappa=\sum_{h\in H}\kappa(h)[C_8+h],\qquad
Y_\kappa=16^{-1}\sum_{h\in H}\kappa(h)t_hV,\quad (t_hD)(P)=D(P+h).
$$
We have $e_\theta F_\kappa=c_\kappa F$, $e_\theta(t_{C_8}Y_\kappa)=c_\kappa U/16$, with harmless constants killed by the inverse $a$-weight. Exact normalized functions also satisfy $U(P)=\sum_T\epsilon(T)F(P-T)$: compare divisors, then pair $T,-T$ and use evenness of $F$ at $O$.

Take the actual split auxiliary $\lambda$ of residual degree one, $q=N\lambda$, $\alpha=-\psi_B(\lambda)\equiv1\bmod 8p$, with $p\parallel q-1$ and $\epsilon(\alpha)=-1$. On the original large prime-to-$p$ frame field $M$ the nonzero $\lambda$-points are one orbit $vC$, $v\in\mathbf F_q^\times$, with full Galois group $\mathbf F_q^\times$. All below transfers are along this actual field $M(C)/M$; $e_\theta$ is the normalized $8$-label projection with these auxiliary and research labels held fixed. Let $\ell:\mathbf F_q^\times\to\mathbf F_p$ be its additive discrete logarithm. Let $r_a\equiv a^{-1}$ and $m_b\equiv b^{-2}$ for $a,b\ne0$ in $\mathbf F_p$. For formulas modulo $p$ choose integer lifts $r_{-a}=-r_a$, $m_{-b}=m_b$, $\sum_{b/\pm}m_b=0$ (possible by an integer multiple of $p$ in one pair). Equivalently keep the Teichmüller coefficients in the $p$-adic tensor and reduce at the end.

Take both physical isogeny pullbacks
$$
 f(P)=\sum_b m_b F_\kappa(\pi(P+bB_p)),\qquad
 g(P)=\sum_a r_a Y_\kappa(\beta(P+aA)).
$$
The first is invariant under $A$-translation, the second under $B_p$-translation. Write $\psi_{vC}$ for the Miller function of divisor $q[vC]-q[O]$ with fixed monic tangent, and $\psi_0=1$ (zero in additive notation). Define for $v\in\mathbf F_q$
$$
 K(v)=e_\theta\operatorname{Cor}\{f(vC),g(C)\},
$$
$$
 A(v)=e_\theta\sum_s\operatorname{ord}_s(f)\operatorname{Cor}\{g(s+C),\psi_{vC}(s)\},\qquad
 B(v)=e_\theta\sum_u\operatorname{ord}_u(g)\operatorname{Cor}\{f(u+C),\psi_{vC}(u)\}.
$$
The sum identities have values in the integral cohomology of the ring of integers with $2,5,7,p,q$ inverted, modulo $p$ and in the indicated original Tate frame. To see this, on the good proper elliptic model take the triple Kummer cup on the complement of its disjoint groups of finite étale supports. Absolute purity and localization give the indicated double cups on those supports; their proper Gysin pushforward and then the elliptic structure pushforward have zero sum. The distinct primitive odd/8 labels ensure disjoint groups of supports even when the auxiliary $q$ points specialize together away from this ring. Normalized Miller functions have no further vertical divisors on it. Over the original $K$-coefficient $d=d_B\theta$, adding the two primes above $q$ kills no old class: both have $d(\mathrm{Fr})=-1$, $\chi(\mathrm{Fr})=q=1\bmod p$, so $H^0(k_\nu,d(-1))=0$ at both. This reasoning retains the Picard part.

For $k,l\in\mathbf F_q$ with $l\ne k$ apply this localization to the triple
$$f(P+(k-1)C),\quad g(P+(l-1)C),\quad\psi_C(P).$$
The $C,O$ terms are $qK(k/l)-qK((k-1)/(l-1))$ for $l,l-1\ne0$. On the $f$-support use $\psi_C(s-(k-1)C)=\psi_{kC}(s)-\psi_{(k-1)C}(s)+\mathrm{const}$. This follows by comparing all divisors; it includes $k=0,1$ with $\psi_0=1$. The constant contributes zero since $g$ is invariant under $B_p$ and $\sum_b m_b=0$. On the $g$-support the corresponding constant vanishes by $A$-invariance of $f$ and $\sum_a r_a=0$. Rescaling $C$ by $1/(l-k)$ and $-1/(l-k)$, respectively, leaves the complete transfer unchanged. Set $X=k/(l-k)$, $Y=(k-1)/(l-k)$. The resulting equality says that the following expression is independent of $X\in\mathbf F_q\setminus\{-1\}$:
$$
 qK(X/(1+X))+A(X)-B(-1-X).
 \tag{1}
$$
Every distinct pair $X,Y$ is achieved by $l-k=1/(X-Y)$. At $X=0$ the common value is $qK(0)-B(-1)$.

Define the actual functions
$$
 h_\beta(Z)=\prod_{b/\pm}\bigl(x(Z)-x(4bB_p)\bigr)^{m_b},
 \qquad h_{\pi\beta}(Z)=\prod_a h_\beta(Z+4aA)^{r_a}.
$$
Both have value $1$ at $O$ by zero total degree and opposite-point symmetry. The first is even, the second inverts at $-Z$. Their divisors are, respectively, $\sum_b m_b[-4bB_p]$ and $\sum_{a,b}r_am_b[-4aA-4bB_p]$. For any disjoint base $D$, Weil reciprocity with $h_{\pi\beta}(P-D)$ gives the exact equality
$$
 \sum_{a,b}r_am_b\psi_{4vC}(D-4aA-4bB_p)
 =q\bigl(h_{\pi\beta}(4vC-D)-h_{\pi\beta}(-D)\bigr).
 \tag{2}
$$
There is no division by $p$.

At an $f$-support $s=C_8+h+jA-bB_p$ the eigenvalue $\kappa(h)^{-1}$ from $g(s+C)$ cancels its multiplicity $\kappa(h)$. The complete $H$-sum in the other slot is the true $[4]$-norm of $\psi_{vC}$ evaluated at $4s$, hence $\psi_{4vC}(4s)$ up to a scalar killed by $\sum_b m_b=0$. Put $e=a+j$. The first slot now has no $a,b$; the $\theta$-projection on $t_{C_8}Y_\kappa$ gives $c_\kappa U/16$. Equation (2), at $D=T_0+4eA$, yields
$$
 A(v)=\frac{q c_\kappa}{16}\sum_{e\in\mathbf F_p}
 \operatorname{Cor}\left\{U\bigl(\beta(eA+C)\bigr),\
 \frac{h_{\pi\beta}(4vC-T_0-4eA)}
      {h_{\pi\beta}(-T_0-4eA)}\right\}.
 \tag{3}
$$
The denominator cannot meet the $p$-support because $T_0$ is a nonzero two-torsion point.

At a $g$-support $u=T-h-aA+jB_p$ the first slot is a sum of $F_\kappa(T-h+\pi((j+b)B_p+C))$. Translation by $-h$ multiplies the nonconstant part by $\kappa(h)^{-1}$, and its constant disappears in $\sum_bm_b$. This cancels the divisor coefficient $\kappa(h)$ of $Y_\kappa$. The full $H$-norm on the other slot is again $\psi_{4vC}$ modulo the canceled scalar. Put $d=j+b$; now the first slot is also independent of $a,b$, since $\pi A=0$, and its $\theta$-projection is $c_\kappa F$. Applying (2) at $D=4T+4dB_p$ gives
$$
 B(v)=\frac{q c_\kappa}{16}\sum_{d\in\mathbf F_p,T}\epsilon(T)
 \operatorname{Cor}\left\{F(T+\pi(dB_p+C)),\
 \frac{h_{\pi\beta}(4vC-4T-4dB_p)}
      {h_{\pi\beta}(-4T-4dB_p)}\right\}.
 \tag{4}
$$
Here the primitive odd $\mathfrak f_B$-part ensures disjoint denominators. Equations (1)–(4) are unconditional identities on the admissible ray. In (3) the full original $U$ appears on a $\pi$ fiber. In (4) the $\beta$ fiber is complete, and the same $T$ appears on both sides of its cup. Multiplying a fixed unit by constants before those fiber sums would change the formulas unless the relevant total-weight cancellation is shown.

The original weighted reader is $\sum_{v\ne0}\ell(v)K(v)$. The residual derivative of $f(C)$ is the previous one times the nonzero $\pi_\beta^2$: indeed $f(C)=\pi_\beta^2W_\kappa(\pi C)$ after reindexing $b$, and changing $v$ to $\pi v$ in the logarithm only adds $\ell(\pi)N W_\kappa(C)=0$. Similarly $g(0)=\beta_\pi X_\kappa$ and $Ng(C)=-2g(0)$ from the actual $\alpha$-norm with its $O$-constants canceled by the inverse $a$-weight. The result is $-2e_\theta(z_\lambda(f)\cup g(0))$ using the derivative convention $\operatorname{res}z_\lambda=\sum\ell(v)f(vC)$. In the preceding separated-angle test a strict old $P$ annihilates the two old fixed-return lines and one chooses the auxiliary singular/central characters so that this detects $z_\lambda(w)\cup x$ when the usual corank is at least four. The present identities preserve that reader. Proving that the old usual condition annihilates the *whole* difference of (3) and (4) with the weights in (1) still requires an additional argument.

### Removing the marked translation of the mixed division function
In the notation of (1)–(4), put $k_0=qc_\kappa/16$, $P_{ab}=4aA+4bB_p$, $h=h_{\pi\beta}$. Fix a positive integer $m$ killing $B[\mathfrak f_B]$ with $p\nmid m$. For each primitive $T$ let $\psi_{4T,m}$ have divisor $m[4T]-m[O]$. Let $L_0=x-x(T_0)$, with divisor $2[T_0]-2[O]$. Additive notation for products makes
$$
 m\big(h(Z-4T)-h(Z)\big)-\sum_{a,b} r_am_b\,\psi_{4T,m}(Z+P_{ab})
$$
constant by comparing every divisor. The analogous equality with $T_0,2,L_0$ holds. At two inputs take the difference before using these formulas, so no choice of constant enters. The integral weight lifts have zero total mass and $a,b$ are nonzero. Even when an unshifted input lies on a single $p$-axis, none of its points $Z+P_{ab}$ at auxiliary input zero meets $O$ in the original sum after the changes of indices below. At every other input the nonzero $q$-part or distinct prime-to-$p$ part gives disjointness.

For $v\ne0$, or by taking the zero difference for $v=0$, write
$$
 A(v)/k_0=\sum_e\operatorname {Cor}
 \{U(\beta(eA+C)),h(4vC-4eA)-h(-4eA)\}
 +\tfrac12\sum_e\operatorname {Cor}
 \left\{\sum_a r_a U(\beta((e+a)A+C)),
 \sum_b m_b\big(L_0(4(vC-eA+bB_p))-L_0(4(-eA+bB_p))\big)\right\}.
$$
Indeed in the correction replace $e_{\rm old}=e+a$ after the mixed divisor expansion. Similarly
$$
 B(v)/k_0=-\sum_d\operatorname {Cor}
 \{U(\pi(dB_p+C)),h(4vC-4dB_p)-h(-4dB_p)\}
 +\tfrac1m\sum_{d,T}\epsilon(T)\operatorname {Cor}
 \left\{\sum_b m_b F(T+\pi((d+b)B_p+C)),
 \sum_a r_a\big(\psi_{4T,m}(4(vC+aA-dB_p))-\psi_{4T,m}(4(aA-dB_p))\big)\right\}.
$$
Here $d_{\rm old}=d+b$ and $\sum_T\epsilon(T)F(T+Z)=-U(Z)$, including the normalized constant. The original $U$ occurs on both *complete* axes without divisions by $p$. The correction in $A$ is the inverse-one $U$ paired with the actual even rational two-torsion Miller function; the correction in $B$ retains the *same* $T$ in the quadratic $F$ and the odd-conductor Miller slot. The translations $eA,dB_p$ remain. The corestrictions are the original integral transfers.

On the subray $\alpha T=-T$ for all original odd marks one can also compute the constant endpoint in (1). Let $S(Z)=\{F(\pi Z),h(-4Z)\}$. All its support belongs to $B[8p]$ and is pointwise fixed by $\alpha$. Thus $([\alpha]_* -1)S$ has zero residues there and lifts to the cohomology of the compact elliptic curve over the good integral base with $q$ inverted. For each $d$ the cycle $\sum_T\epsilon(T)[T+dB_p]$ is the principal divisor of a translated unit. Evaluation of a compact lift on it vanishes by the projection formula. Base change at $\alpha(T+dB_p)$ and $\alpha C=0$ gives
$$\sum_{d,T}\epsilon(T)\operatorname {Cor} S(T+dB_p+C)
 =-2\sum_{d,T}\epsilon(T) S(T+dB_p).$$
The simple $\lambda$-norm of $F(\pi(T+dB_p+C))$ is its value at $\pi\alpha(T+dB_p)$ minus its value at $\pi(T+dB_p)$ up to a constant. The constant is killed because $[\beta]_*h$ is constant (all $\beta$ labels collapse with zero total mass) and $\sum_T\epsilon(T)=0$. Hence
$$ B(-1)/k_0=\sum_{T,d}\epsilon(T)
 \{F(T+\pi dB_p)+F(T-\pi dB_p),h(4T+4dB_p)\}.$$
Choose the normalized multiplicatively odd function $G_T$ of divisor $m[-4T]-m[4T]$ with $G_T(O)=1$. Comparing divisors gives $m(h(Z+4T)-h(Z-4T))=\sum_{a,b}r_am_bG_T(Z+P_{ab})+\mathrm{const}$. At $O$, Weil reciprocity between $h$ and $G_T$ shows the constant is zero. Pair $d,-d$ in the endpoint, use oddness of $h$, and change $d_{\rm old}=d-b$ to obtain
$$
 {2m\over k_0}B(-1)=
 \sum_{T,d}\epsilon(T)\left\{
 \sum_bm_b\big(F(T+\pi(d-b)B_p)+F(T-\pi(d-b)B_p)\big),
 \sum_a r_a G_T(4dB_p+4aA)\right\}.
$$
In the original logarithmically weighted sum the constant term of (1) drops by $\sum_{t\ne0,1}\ell(t)=0$. The endpoint is a check, while the preceding two identities are valid across the whole varying argument. No vanishing of their coupled corrections follows from the ordinary condition on $U$ alone.
