# R2140 — A fixed meromorphic section measure and the full two-variable Fourier kernel of the original ordinary logarithm

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-fixed-meromorphic-section-measure-and-the-full-two-variable-fourier-kernel-of-the-original-ordinary-logarithm.md)。以下保留全部证明正文。

# A fixed meromorphic section measure and the full two-variable Fourier kernel of the original ordinary logarithm

Write $E=E_1:y^2=x^3+1$, $L=\mathcal O_E(d[O])$, $d=90$, and $C=s_{225}$. Use the old Néron rigidification and the strong split ray. At a good prime write $F=[\pi]$, $V=[\bar\pi]$, and $e=\eta_C/\bar\pi$. The [opposite-ray cylinder theorem](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md), (2), (5) and (9), applies to *all* additive labels. In its notation
$$
 \mu_C(j+p^s\mathbf Z_p)=e^s C_{\rm op}([j]Q_s),\qquad
 VQ_{s+1}=FQ_s,\qquad
 [d]Q_s=-F^{2s} Y_{s,1}.                                               \tag{1}
$$
The opposite point $Y_{s,j}=[j]Y_{s,1}$ satisfies $e_{p^s}(P,Y_{s,j})=\iota(P)^{-j}$ on the connected group, where $\iota$ is the multiplicative Igusa marking. Put $T_{s,j}=F^{-s}[j]Q_s$ in the étale subgroup. Thus $VT_{s+1,j}=T_{s,j}$. The unit restriction of $\mu_C$ has mass zero. Take the completed maximal unramified integer ring $W_p$ at the selected place, and enlarge the old ground field once for its markings. Discard finitely many bad primes of the fixed data.

There is an integral bounded measure $\mathcal K_p$ on the full additive $\mathbf Z_p$, with values in the fixed rank-$92$ lattice $H^0(E,L(2[O]))_{W_p}$. Its coefficient of the double pole at $O$, in the Néron frame, is the original scalar measure $\mu_C$. Its total mass, as a section, is the same $xC$ for every $p$. The native integral
$$
 \mathcal H_p=\int_{\mathbf Z_p^\times}
     \frac{\log_p x}{\log_p(1+p)}\,d\mathcal K_p(x)
$$
satisfies
$$
 \#\Sha(E_{225}/\mathbf Q)[p^\infty]<\infty
       \quad\Longleftrightarrow\quad
                  \mathcal H_p\notin H^0(E,L)_{W_p}.                   \tag{2}
$$
The entire Amice transform of $\mathcal K_p$, expressed in the physical Néron logarithm $w=\Omega_p\log(1+T)$, is a single fixed two-variable germ. With $z$ the Néron logarithm on the *output* curve, and $\sigma,\zeta=\sigma'/\sigma$ the old reduced Weierstrass functions, it is
$$
 \boxed{\quad
 \mathscr B(z,w)=
  -C(z+w)\frac{\sigma(z-dw)}{\sigma(z)\sigma(-dw)}
                     \bigl(\zeta(z-dw)-\zeta(z)\bigr).
 \quad}                                                               \tag{3}
$$
At a generic $z$, the apparent singularity at $w=0$ is removable and $\mathscr B(z,0)=x(z)C(z)$. Its coefficient of $z^{-2}$ as a section at $O$ is $C(w)$. Equation (3) describes all 92 output coordinates simultaneously and in every order, before restricting to the units or taking logarithmic moments. For each finite additive character $\iota(P)^j$, $P\ne O$ connected of $p$-power order, the Fourier section vanishes along the whole divisor $t_P^*\operatorname{div}_0 C$, with all multiplicities. The remaining moving divisor has degree two. Here $t_P(Y)=Y+P$.

## A finite étale trace for the section measure

Use the old reference $S_*(0)=1$ of degree $d$ from the opposite-ray theorem and put $D_*=\operatorname{div}_0 S_*$. In complex uniformization $E=\mathbf C/\Lambda$, write $r=\pi^s$, $u=\bar\pi^s$, and use the rational function
$$
     f_s(X)=\frac{C(rz)}{S_*(uz)},\qquad X=z\bmod\Lambda.
$$
The degree and Gaussian multipliers cancel since $r\bar r=u\bar u$. In algebraic notation this is the quotient of $R_C(F^sX)\psi_r(X)^d$ by $R_*(V^sX)\psi_u(X)^d$, where $S=\sigma^dR_S$ and $\psi_b(z)=\sigma(bz)/\sigma(z)^{b\bar b}$. The even degree removes any sigma sign. These are the algebraic CM division functions with their Néron leading coefficients. The only poles of $f_s$ are bounded by $V^{s*}D_*$.

At opposite-ray torsion $X$, formula (5) of the cited theorem gives exactly the ratio $C_{\rm op}(F^s X)/S_{*,{\rm op}}(V^s X)$ wherever the denominator is nonzero. To see this simultaneously choose a lift $z=(\pi/\bar\pi)^h b\Omega_\infty$ for $X$. Both $rz$ and $uz$ are still of the form allowing (5) and their complex absolute values agree. At a lattice point the reduced value in this even frame is its value at zero. As a section with the above pole bound $f_s$ is integral on the good model. Indeed the uniform model-norm comparison of the opposite-ray theorem bounds its quotient by one at opposite-ray torsion whenever the reduced denominator is nonzero. These points have infinitely many distinct reductions even after the finitely many exclusions for fixed $s$. A negative vertical order would make the reduction after clearing it a nonzero rational function vanishing on all those reductions. This argument only concerns a fixed rational function at a time and gives the same integral bound for every $s$.

For every $m,h\ge0$ one has an identity of rational functions on the output of $V^h$,
$$
                 \operatorname{Tr}_{V^h} f_{m+h}=e^{-h} f_m.           \tag{4}
$$
On an opposite-ray torsion point $X$ the denominator throughout the fiber is $S_{*,{\rm op}}(V^m X)$. In the numerator $F^{m+h}$ maps that fiber bijectively to the $V^h$-fiber over $F^{m+h}X$. The sum of $C_{\rm op}$ there is $e^{-h}C_{\rm op}(F^m X)$: express $F^mX$ in a sufficiently high level of (1) and sum the actual cylinders refining its label. The compatibility in (1) specifies precisely the $F^h$ shift at the base of the fiber. Equality on infinitely many points proves (4).

Define the following cylinder section by a normalized trace; the functions inside the trace are on the source of $V^s$:
$$
 K_{s,j}(Y)
   = e^s u^{-2} S_*(Y)\,
             \operatorname{Tr}_{V^s}\big(x(X-T_{s,j}) f_s(X)\big)(Y).
                                                                         \tag{5}
$$
The function $x(X-T_{s,j})$ has its only pole at the indicated étale torsion point, of order two. The trace is integral as a section with poles bounded by $D_*+2[O]$, since $V^s$ is finite étale on the model and $\bar\pi,e$ are units. Multiplication by $S_*$ gives the asserted fixed lattice. In (5) the factor $S_*(Y)$ cancels its source pullback in $f_s$, so (5) is independent of the chosen reference.

For $a=\bar\pi^h$ one has
$$
       \sum_{U\in E[a]}x(Z-U)=a^2 x(aZ).
$$
The double principal parts agree, and the Laurent expansion of $x$ in the Néron variable has no simple pole. The remaining constant vanishes by the CM order-three automorphism, which acts on $x$ by a nontrivial scalar. The points $T_{m+h,j}$ for $j\equiv b\bmod p^m$ constitute the $V^h$-fiber of $T_{m,b}$. Summing (5) over these labels and using the identity followed by (4) and the trace projection formula gives exactly $K_{m,b}$. At level zero it is $xC$. This constructs the bounded section measure $\mathcal K_p$. In evaluating its double coefficient at $O$ only the branch at $T_{s,j}$ contributes, since $S_*(O)=1$. If $z$ is the output logarithm the local argument of $x$ there is $z/u$, explaining the factor $u^{-2}$. The coefficient is $e^s C_{\rm op}(F^sT_{s,j})=\mu_C(j+p^s\mathbf Z_p)$, including at $j=0$.

Negation sends $K_{s,j}$ to $K_{s,-j}$ under the old even trivialization. The invariant logarithmic weight thus makes $\mathcal H_p$ even, so its only possible polar term is the double coefficient $A_p/(p-1)$. This proves (2) by [the ordinary first-derivative equivalence](../notes/2026-12-11-the-ordinary-physical-first-derivative-detects-finiteness-in-both-directions-and-its-mixed-point-height-fixes-the-scale.md). The same evenness and the zero unit mass show that the full unit-mass section $K^\times=\int_{\mathbf Z_p^\times}d\mathcal K_p$ is holomorphic. In fact
$$
             K^\times=xC-e\bar\pi^{-2}S_*\operatorname{Tr}_V(x f_1).
$$
Frobenius $\phi$ at the strong marking fixes the rational constructions and sends $T_{s,j}$ to $T_{s,\alpha j}$ for the unit root $\alpha$ of $E_1$, so it fixes $K^\times$ and sends $\mathcal H_p$ to $\mathcal H_p-\ell_p(\alpha)K^\times$, where $\ell_p=\log_p/\log_p(1+p)$. Since $\phi\Omega_p=\alpha^{-1}\Omega_p$, one can equivalently test (2) on the $\mathbf Q_p$-rational section $\mathcal H_p-(\log_p\Omega_p/\log_p(1+p))K^\times$. Both terms are meaningful using the ordinary branch of the logarithm on unramified units.

## The Fourier factorization with its translation sign

Let $N=p^s$ and $P\ne O$ be connected $N$-torsion. Take $\delta\in E[r]$ with $[u]\delta=P$; the latter map is invertible on $E[r]$. In this paragraph write $v$ for a complex lift of $\delta$ with $rv\in\Lambda$, put $b=uv$ and let $\mathscr A=\operatorname{area}(\Lambda)/\pi_{\mathbf R}$. We use $z$ for the lift of the output $Y=[u]X$, and $z/u$ for a source lift. Put $g_\delta(X)=f_s(X+\delta)/f_s(X)$. Sigma quasi-periodicity and the even degree give the exact expression
$$
       g_\delta(X)=
       \exp\big(d(z\bar b+|b|^2/2)/\mathscr A\big)
               \frac{S_*(z)}{S_*(z+b)}.
$$
For $T\in E[u]$ this has multiplier
$$
 \chi_\delta(T)=g_\delta(X+T)/g_\delta(X)
      =\exp\big(d(uT\bar b-b\overline{uT})/\mathscr A\big)
      = e_N(T,\delta)^{-d}.
$$
These formulas use lifts in the exponent and the pairing convention of (1). Since $dT_{s,j}=-[r]Y_{s,j}$ and the adjoint of $[r]$ is $[u]$, they give
$$
            \chi_\delta(T_{s,j})=e_N(Y_{s,j},P)=\iota(P)^j .
$$
In particular the translated point in the divisor assertion is $+P$.

Apply (4) at $X+\delta$. This gives
$$
 e^s S_*(z)\sum_{T\in E[u]}\chi_\delta(T)f_s(X+T)
       =\exp\big(-d(z\bar b+|b|^2/2)/\mathscr A\big)\, C(z+b).
                                                                         \tag{6}
$$
On the other hand the meromorphic function on the covering plane
$$
 h_\chi(z)=u^{-2}\sum_{j\bmod N}\iota(P)^j x(z/u-T_{s,j})
$$
has the period multipliers $\chi_\delta(\lambda/u)$ for $\lambda\in\Lambda$. It has one double pole modulo $\Lambda$ with principal part $1/z^2$ in this flat frame. The same assertions hold for the function
$$
     -\frac{d}{dz}
         \left(\exp(dz\bar b/\mathscr A)
                  \frac{\sigma(z-db)}{\sigma(z)\sigma(-db)}\right).
$$
Here $db\notin\Lambda$ because $p\nmid d$ and $P\ne O$. The difference is a holomorphic section of the nontrivial degree-zero bundle of the character: the two functions have the same principal part and constant period multipliers. A nontrivial finite-order unitary character gives a nontrivial holomorphic bundle (a holomorphic lift has periodic norm and hence is constant). Thus the functions are equal.

Now sum (5) with the weights $\iota(P)^j$. In its trace the summed $x$-factor takes the value $\chi_\delta(T) h_\chi(z)$ on the branch $X+T$. Multiplying (6) by $h_\chi$ yields the exact complex Fourier formula
$$
 -e^{-d|b|^2/(2\mathscr A)} C(z+b)
       \frac{\sigma(z-db)}{\sigma(z)\sigma(-db)}
          \left(\zeta(z-db)-\zeta(z)+d\bar b/\mathscr A\right).
                                                                         \tag{7}
$$
This is the complex representative of the algebraic section, for the compatible embedding of the finite character values. The product description shows scheme-theoretic vanishing along $t_P^*\operatorname{div}_0 C$ as a section of $L(2[O])$: the character factor has at most the allowed double pole at $O$. Its residual zero divisor has degree two and is precisely that of the displayed derivative in its character bundle with the double pole allowed. Formula (6) is nonzero as a section.

## Passage from all torsion characters to one fixed germ

For completeness the bars and the real Gaussian in (7) must be converted in the two-variable identity. Put
$$
 A(z,w)=
   \frac{C(z+w)\sigma(z-dw)}
        {\sigma(z)^{d+1}\sigma(-dw)\sigma(w)^d}.
$$
This is an elliptic rational function in both points. Under either period translation the exponential multipliers cancel, including the terms mixing $z,w$, and the signs cancel since $d$ is even. The divisor is algebraic over the fixed old field by the addition maps, as is the normalization: the leading $w$-term is $-R_C(z)/(d w^{d+1})$ with $R_C=C/\sigma^d$. Equivalently this is the algebraic sigma addition quotient. Let $m(Y,-dP)$ denote the chord slope in the Néron cubic. The addition theorem gives $\zeta(z-dw)-\zeta(z)=m(Y,-dP)-\zeta(dw)$ away from removable exceptions.

Represent an output section in the meromorphic frame $\sigma(z)^d$. The fixed germ on the right of (3) in this frame is therefore
$$
          -\sigma(w)^d A(z,w)
                       \big(m(Y,-dP)-\zeta(dw)\big),\qquad P=w\bmod\Lambda.
                                                                         \tag{8}
$$
In the ordinary formal group the reduced sigma is exactly $\sigma_\pi$ in Néron logarithm and its logarithmic derivative is $\zeta_\pi$. The order-three symmetry eliminates a quadratic adjustment, as in the proof of the opposite-ray theorem. Use $\sigma_\pi(P)^d$ and $\zeta_\pi(dP)$ in (8), with the formal point $P=\iota^{-1}(1+T)$. This is a bounded power series in $T$ at a generic output $Y$. To check the bound, work over the Gauss completion of the good function field in $Y$ for the generic point of its special fiber. In the formal group parameter of $P$, both $\sigma_\pi(P)$ and the invariant derivative of this sigma are integral. The first is the parameter times a formal unit. The same holds after multiplication by $d$, a unit at $p$. In (8) the rational denominators on the formal neighborhood of $P=O$ have at most powers of its parameter to clear: the other possible poles lie at nonzero $d$-torsion or reduce to a relation $Y=\pm dP$, excluded over the generic point. One can also read the bound from the divisors in the definition of $A$. Clearing a fixed scalar for each integral local expression gives a bounded Laurent series. The expansion at zero of (3) cancels all negative powers, proving boundedness. The integral formal coordinate change $\iota^{-1}$ preserves it.

For each nonzero connected $p$-power torsion $P$ the lift $b=u v$ has the special form $(u/r)\lambda$. Formula (5) of the opposite-ray theorem with the two primes exchanged gives $\sigma_\pi(P)^d=e^{-d|b|^2/(2\mathscr A)}\sigma(b)^d$ after complex transport. The logarithmic-derivative formula of its (6) gives $\zeta_\pi(dP)=\zeta(db)-d\bar b/\mathscr A$. Thus the value of (8) agrees identically in $Y$ with (7), in the stated meromorphic frame. At $P=O$ both sides are $xC$.

Finally, the Amice series of (5) is bounded in the same Gauss field because its values lie in the integral fixed section lattice. A bounded series over a complete discretely valued field is determined by its values on all $p$-power roots of unity minus one: after rescaling a nonzero series to unit Gauss norm, its first unit coefficient dominates sufficiently near the boundary on the open disk. The Gauss field used above is discretely valued even over the completed maximal unramified base. Applying this uniqueness to the difference proves (3). It also proves the common-germ assertion coefficient by coefficient as a section, since the meromorphic frame at the generic point is faithful. In particular the infinitely many Fourier divisor conditions are interpolated by the fixed germ, with no choice of a new section depending on the level.

The equivalence (2) leaves an arithmetic nonvanishing issue: the integral of the unit logarithm against this fixed-kernel measure could belong to the holomorphic subspace. The pole criterion and the common germ identify precisely the subspace and the family whose incidence needs to be controlled across primes.
