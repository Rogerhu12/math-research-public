# The second projective character, its ordinary mirror, and the cubic own-prime depth

Status: **Proved**.

Assume the integral $J$, full nonsplit-normalizer and nonquadratic own-prime hypotheses of [the ordinary-unit theorem](R2119-local-saturation-of-the-neighboring-units-and-the-type-character-on-all-ordinary-units.md), with defect three or six, $p>37$. Thus $p=5\bmod6$. Use the marked cubic entry of [the all-depth regulator bounds](R2119-bounds-at-every-nonquadratic-own-prime-depth-from-two-ordinary-unit-logarithms.md). Throughout, $L=\mathbf Q(E[p])$, $F=\mathbf Q(\mathbf P E[p])$, and $F_2$ is the subfield of **this** $F$ fixed by the central half-turn of its projective dihedral group. Write $N=p^2-1$, $k=\mathbf F_{p^2}$, $K_0=\mathbf Q_{p^2}$, $M=K_0(\pi)$, $\pi^N=p$. Here $v(p)=1$. The full linear Cartan is marked by $r\in k^\times$, rotations by $k^\times/\mathbf F_p^\times$; the angular characters below use the Teichmüller lifts. The good equation is $E_T:y^2=x^3+Tx+b_0$ with $b_0\in\mathbf Z_p^\times$ fixed by the local entry. The actual $T$ belongs to $\pi^{\theta N}K_0$, $t=v(T)=\nu+\theta$, $\nu\ge1$, $\theta=1/3$ or $2/3$. All embeddings and line labels are those of this one entry.

Let $W_2$ have the pair of Cartan characters $r^{\pm2(p-1)}$, and $W_2'=W_2^\vee(1)$ have the pair $r^{3p-1},r^{3-p}$, since the determinant on the linear Cartan is $r^{p+1}$. They are absolutely irreducible and distinct; the central scalars have characters $1$ and $a^2$, respectively. Write $r_2$ for the multiplicity of $W_2$ in $\mathrm{Cl}(F_2)[p]$ and $r'_2$ for that of $W'_2$ in $\mathrm{Cl}(L)[p]$.

1. Choose $A_{2,+},A_{2,-}$ from the ordinary units of the marked $F_2$ by [the ordinary regulator construction](R2119-the-ordinary-unit-regulator-and-the-exact-possible-deep-own-prime-valuation.md), indexing them by the angular exponents $+2(p-1),-2(p-1)$ in the expansion on $M$. The sign of the Fourier projector is the inverse of the selected angular character. With $b_F$ from the cubic all-depth bound at the **same** embedding and the compatible full-field marking,
$$
 2-\theta-\frac4{p+1}-v(A_{2,-}/A_{2,+})
       =:a_{2,F}\ \in\mathbf Z,\qquad a_{2,F}\le\nu\le b_F.       \tag{1}
$$
In particular $a_{2,F}>b_F$ excludes this marked entry at every own-prime depth. The field $F_2$ is obtained by quotienting the full marking, not chosen independently of $F$.

2. At $\nu=1,\ \theta=1/3$ both the ordinary $W_2$-units of $F_2$ and the ordinary $W_2'$-units of $L$ have nonzero localization modulo $p$. Their joint localizations over all places above $p$ each contain a copy of the indicated irreducible representation. In this actual branch
$$
                         r_2=r'_2 .                                 \tag{2}
$$
Together with the first mirror theorem this gives $r_1=r'_1$ and $r_2=r'_2$ on the same original curve (the global depth satisfies $1\le h\le\nu=1$). The two pairs have different rotation characters. No one-place surjectivity or nonzero class number is required.

## The two variations of a marked torsion point

At the good CM center take the integral Lubin–Tate coordinate $Z$, with $\mu_N$ acting by $Z\mapsto[r]Z$, and $w=x^{-1/2}$ with the formal sign at the origin. Write $w=H(Z)$ at the CM center, an integral invertible change of parameter with unit linear term. The labeling of the center sends $u\in k^\times$ to $Z_u=[u]\pi$, compatibly with addition and Frobenius on the residue labels. The logarithm in $w$, up to a fixed harmless sign of the invariant differential, is
$$
 F_T(w)=\int_0^w(1+Ts^4+b_0s^6)^{-1/2}ds
 =F_0(w)+T D_1(w)+T^2D_2(w)+\cdots .
$$
Set $h=F_0'$, $D_1=-\frac12\int w^4(1+b_0w^6)^{-3/2}dw$ and $D_2=\frac38\int w^8(1+b_0w^6)^{-5/2}dw$, with zero constants. The true matched torsion section satisfies $F_T(w(T))=0$. Its first three coefficients $w_0=H([u]\pi),w_1,w_2$ obey
$$
 h w_1=-D_1,\quad
 h w_2=-D_2-D_1'w_1-\tfrac12 h'w_1^2 ,                            \tag{3}
$$
all terms on the right evaluated at $w_0$. Formal logarithms converge at each of these points; the analytic torsion sections on the working disk are those of the all-depth bound. Equation (3) follows by differentiation at zero, without inverting the formal logarithm on its whole convergence disk.

There is a common $c\in\mathcal O_{K_0}^\times$ with
$$
           -pD_1(H([u]\pi))\equiv c[u]^p\pi^p\pmod{\pi^{4p}}.      \tag{4}
$$
Indeed the integral for $D_1$ has degrees $n=5+6a$, coefficient integral divided by $n$. Terms with $p\nmid n$ in $p D_1$ have valuation at least one. For $v_p(n)=b\ge2$, their $\pi$-orders are at least $n-(b-1)N$: for $b=2$ one has $n\ge5p^2$ by $p^2=1\bmod6$; for $b\ge3$, $p^b-(b-1)N>4p$. These estimates remain valid after the integral substitution. Terms with $v_p(n)=1$ reduce modulo $p$ to series in $Z^p$. The CM action of $\mu_6$ on $w$ is by its tangent scalar, so $H$ is homogeneous of degree one modulo six and the surviving degrees are $5\bmod6$. Below $4p$ the only such multiple of $p$ is $p$. Its unit coefficient uses $\binom{-3/2}{(p-5)/6}$, whose numerator and denominator are prime to $p$. Here $N>4p$ and the small-degree reduction is legitimate. This argument estimates values at $\pi$, including the terms with nonintegral coefficients.

The $x$-coordinate as a function of $w$ has no $T$ dependence. For a single difference or a cross-ratio $U$ in distinct Kummer points, write $f=\log U$ for its logarithmic derivatives with respect to those $w$-variables; no branch choice is needed for these derivatives. Since $w_i$ and $w_i\pm w_j$ have order exactly one in $\pi$, the first and second ordinary logarithmic derivatives have $\pi$-orders at least $-1,-2$. The same bounds hold with $D_u=h(w_u)^{-1}\partial_{w_u}$, the invariant derivation. With coefficients $b_u=-pD_1(w_u)$ held **constant** during differentiation, (3) gives
$$
 p^2[T^2]\log U(T)
     =\tfrac12\Big(\sum b_uD_u\Big)^2 f
       +\sum_u \left(-\frac{p^2D_2+p^2 D_1'w_1}{h}\right)_u
                       \partial_{w_u} f .                         \tag{5}
$$
The derivative of $h^{-1}$ in the square contributes exactly $-p^2 h'w_1^2/(2h)$ to the coefficient of $\partial_{w_u} f$. Every $D_2$ term of degree $n=9+6a$ has valuation at least $n/N-v_p(n)\ge-1$ (for $v_p(n)\ge2$ use $n\ge p^{v_p(n)}$). Also $D_1'$ is integral and (4) gives $v(w_1)>-1$. Thus the error sum in (5) has $\pi$-order at least $N-1>3p$. Replacing $b_u$ by $c[u]^p\pi^p$ in the square gives another error of order $>3p$ by (4) and the derivative bound. These estimates include the inverse-coordinate and the second variation of the moving point.

For a pair $P,Q$ the invariant second derivative of $\log(x(P)-x(Q))$ in constant directions $b_P,b_Q$ is
$$
 -(b_P+b_Q)^2x(P+Q)-(b_P-b_Q)^2x(P-Q)
                         +2b_P^2x(P)+2b_Q^2x(Q).                   \tag{6}
$$
This follows directly from the chord formulas. Put $\Delta=x(P)-x(Q)$ and $a=y(P),b=y(Q)$. Then $x(P\pm Q)=(a\mp b)^2/\Delta^2-x(P)-x(Q)$. The mixed derivative in the left side of (6), before multiplying by $2b_Pb_Q$, is $4ab/\Delta^2$, and the pure $P$ derivative is $6x(P)^2/\Delta-4a^2/\Delta^2$ using $Dx=2y$, $D^2x=6x^2$ at the cubic center. The formula for $Q$ follows by interchange; substitution and $a^2-b^2=x(P)^3-x(Q)^3$ yield (6). A simultaneous sign change of $D$ has no effect. Thus (6) can be evaluated directly at the CM torsion points.

Put $\mathcal X(Z)=H(Z)^{-2}\in Z^{-2}\mathcal O_{K_0}[[Z]]$. Use the cross-ratio with numerator pairs $(u,v),(r,s)$ and denominator pairs $(u,r),(v,s)$ and let $\delta$ denote the sign of a pair. Singleton terms cancel in (6). Since $[u]^p\pm[v]^p\equiv[u\pm v]^p\bmod p$ and the CM labels of sums and differences are the field sums and differences, (5) yields
$$
 p^2[T^2]\log U(T)\equiv-\frac{c^2\pi^{2p}}2
  \sum_{\text{pairs } (i,j),\,\pm}\delta [i\pm j]^{2p}
                        \mathcal X([i\pm j]\pi)\pmod{\pi^{3p}}.    \tag{7}
$$
The coefficient $[Z^{-2}]\mathcal X$ is a unit. Also $[Z^{p-1}]\mathcal X$ is a unit. To check the second assertion use $\omega=h(w)dw$ and reduce modulo $p$. In $w$, $x\omega=w^{-2}(1+b_0w^6)^{-1/2}dw$. Its residue is zero and its coefficient at $w^{p-1}dw$ is the nonzero $\binom{-1/2}{(p+1)/6}b_0^{(p+1)/6}$. The coefficient at $Z^{p-1}dZ$ is the residue of $x\omega/Z^p$. Under change of parameter $Z(w)^{-p}$ is a unit constant times $w^{-p}$ times a series in $w^p$ of constant one. Only the first term contributes to the residue, since $\operatorname{Res}x\omega=0$ and the pole has order two. In $Z$ the invariant differential is a unit constant times $(1+O(Z^N))dZ$ by the full Teichmüller action on the LT differential. Thus its product with $\mathcal X$ at $Z^{p-1}$ proves the assertion, including the coordinate change.

## Angular projections and all higher terms

For a function of the four labels let the angular projector of index $j$ sum its values at simultaneous multiples by $r\in k^\times$ with coefficient $[r]^{-j}/N$. Under $\pi\mapsto[r]\pi$ its Taylor coefficients belong to $K_0\pi^j$. Scaling by a CM automorphism $z\in\mu_6$ sends $w\mapsto zw$ and the equation parameter to $z^{-4}T$ (so $T$ pulls back to $z^4T$ when the labels at the old parameter are scaled). Thus a projected coefficient of degree $n$ is zero unless $4n\equiv j\bmod6$. The series under consideration have zero projected constant, since each character is nontrivial on $\mu_6$ and the CM cross-ratio is invariant under simultaneous CM scaling. Put $j_0=2(p-1)$, $j_1=3p-1$. Then these two series start in degrees $2\bmod3$, and the conjugate indices $-2(p-1),3-p$ in degrees $1\bmod3$.

In (7) the Fourier projection retains only $2p+a\equiv j\bmod N$ from a monomial $Z^a$ of $\mathcal X$. In $[2p-2,3p)$ there is precisely the degree $2p-2$ for $j_0$ and the degree $3p-1$ for $j_1$. The corresponding coefficients are both units by the preceding calculation. Choose the same tuple $(1,z,d,dz)$ with $z\ne0,\ z^p=-z$ and $d\in\mathbf F_p^\times$ satisfying $d^2\ne1,-1$. Its four Kummer labels are distinct. Writing $a=(1-z)/(1+z)$ gives
$$
 \sum\delta(i\pm j)^{2(p-1)}=2(a-a^{-1})^2\ne0,\qquad
 \sum\delta(i\pm j)^{3p-1}=\frac{16(1+d^2)z^2}{1-z^2}\ne0 .
$$
Indeed the numerator pairs contribute $(1+d^2)((1-z)^3/(1+z)+(1+z)^3/(1-z))$ at the second index, while the denominator pairs contribute $2(1+d^2)(1-z^2)$. The corresponding first-index calculation uses that $d,1\pm d$ are nonzero rational residue scalars. Consequently for the angular cross-ratio logs $Y^U_j$,
$$
                v([T^2]Y^U_j)=-2+j/N,\quad j=j_0,j_1 .            \tag{8}
$$

The analytic estimate of the all-depth bound gives $v([T^n]Y^U_j)\ge S-nD_0$, $S=(p+1)/N$ and $D_0=1+2/N$. This estimate is first on the normalized cross-ratios $U(T)/U(0)$ and their logarithms on $T=p\pi^2X$, then on the projections since $N$ is a unit. At $t\ge4/3$ every possible $n\ge5$ gives $S+n(t-D_0)>2(t-1)+(3p-1)/N$: at $n=5$ the difference is $3(t-1)-(2p+8)/N>0$, and it increases with $n$. Thus the quadratic value has **exact** valuation $2(t-1)+j/N$ for $j=j_0,j_1$.

For either conjugate exponent $-k$, with $k=2(p-1)$ or $k=p-3$, the angular congruence improves the coefficient estimate to
$$
 v([T^n]Y^U_{-k})\ge -n+\left\lceil\frac{p+1+k-2n}{N}\right\rceil-k/N .
$$
This gives $\ge-k/N$ at $n=1$. For $n\ge4$ the raw bound at $n=4$ exceeds $t-k/N$ if $3(t-1)-1+(p+1+k-8)/N>0$, true also at $t=4/3$. The raw bound increases thereafter. Hence
$$
 v(Y^U_{-2(p-1)}(T))\ge t-2/(p+1),\qquad
 v(Y^U_{3-p}(T))\ge t-(p-3)/N .                                  \tag{9}
$$

## Descent to the same marked fields

For the projective weights use the marked line permutation map $H\mapsto v_H$ of the earlier regulator theorem, the discriminant with the pulled-back differential. Taking the scalar norm of the cross-ratio gives, after the fixed twelfth power, its image of the integral line vector
$\sum\delta([i+j]+[i-j])$ by the neighboring-discriminant identity of the saturation theorem. Here brackets denote lines. Signs/inversion of the common line map or fixed factors dividing $12(p-1)$ do not affect either valuation. More explicitly the two eigencomponents of this vector have unit coefficients in the corresponding normalized Fourier sums of the basis line: the two reductions are conjugate, and the first is the nonzero sum just computed at $j_0$. The scalar norm multiplies the projective projection by $p-1$. Thus (8), its exact evaluated valuation, and (9) at $j_0,-j_0$ give the identical valuations or lower bound for the canonical line Fourier sums $Y_{2,+},Y_{2,-}$ used with $A_{2,+},A_{2,-}$. This argument only divides by units at $p$.

All neighbor ratios are ordinary units of $F$ under integral $J$, including at the own prime. Projection to $W_2$ factors through the half-turn invariant part of the line permutation module and of the ordinary units of $F$. On units that part is precisely the ordinary units of $F_2$ after tensoring by $\mathbf Z_p$ (apply the order-two norm and divide by two). On lines one can take the pairs under the half-turn, with the same descended reflection stabilizer of a pair in the quotient. Consequently the unit evaluation on $W_2$ and the auxiliary reflection-fixed ordinary unit evaluation used for $A_{2,\pm}$ act on the same single permutation copy. Dirichlet gives multiplicity one in the target; the all-depth regulator argument with Brumer's theorem gives $A_{2,+},A_{2,-}\ne0$ and a common scalar for both evaluations. The former evaluation is nonzero by (8). Therefore
$$
 \frac{A_{2,-}}{A_{2,+}}=\frac{Y_{2,-}(T)}{Y_{2,+}(T)},\qquad
 v(A_{2,-}/A_{2,+})\ge 2-t-\frac4{p+1}.
$$
The quotient lies in $\pi^{-4(p-1)-\theta N}K_0^\times$: the numerator terms have index $-2(p-1)$ and $T$-degrees $1\bmod3$, the denominator index $+2(p-1)$ and degrees $2\bmod3$. This proves the integrality and the lower bound in (1); the upper bound is the preceding $W_1$ theorem on the original $F$. No comparison of freely chosen regulators from unrelated fields occurs.

For the full linear mirror use the genuine cross-ratio in $L$, without taking the central scalar norm. At each finite prime away from $p$ potential good reduction specializes distinct prime-to-residue-characteristic $p$-torsion Kummer points distinctly; the cross-ratio is a unit. At $p$ in the good coordinates every $w_i,w_i\pm w_j$ has valuation $1/N$ for the distinct signed residues, so the four differences give the same valuation in each completion. The same assertion at conjugate places follows by permuting the labels and transporting the chosen models. Thus the cross-ratio is globally an ordinary unit. The rational integral projector to the pair of conjugate angular characters is the sum of the two Fourier projectors; it belongs to $\mathbf Z_p[\operatorname{Gal}(L/\mathbf Q)]$ and is represented to any finite precision by products of conjugate ordinary units. On both weight pairs the CM constant is killed even multiplicatively on completed principal units, by the simultaneous $\mu_6$ symmetry. The actual ratios to their CM constants are inside the exponential disk: the positive-degree normalized multiplicative variations have order at least $S+(t-D_0)>1/(p-1)$ by the same working-disk bound. Thus the depths found from logarithms equal the depths of the resulting projected principal units. This avoids drawing divisibility conclusions from the logarithm of an arbitrary shallow local unit.

At $\nu=1,\theta=1/3$ the valuations of the two positive-index terms in the independent projections are
$$
       \frac23+\frac{2(p-1)}N,\qquad \frac23+\frac{3p-1}N .
$$
In each projection (9) puts the conjugate term strictly deeper. The two resulting $\pi$-orders are $2N/3+2(p-1)$ and $2N/3+3p-1$, below $Np/(p-1)$ and nonzero modulo $p$ (respectively $-8/3,-5/3\bmod p$). A principal $p$-th power in $M$ strictly below that threshold has order divisible by $p$, by the binomial formula. The projected global units therefore give nonzero classes already at the specified place after base extension to $M$, hence before extension as well. The prime-to-$p$ scalar and half-turn norms preserve the projective assertion over $F_2$. This argument makes no assertion at $\theta=2/3$ about primitivity modulo $p$ from the quadratic term.

Finally take all $p$-places in the global localization. Its nonzero restriction to each of the two ordinary planes gives multiplicity at least one, by equivariance. The ordinary virtual-unit/class sequence and $p$-split Kummer argument of [the mirror class theorem](R2119-ordinary-mirror-class-ranks-giving-a-nonzero-virtual-type-value.md) apply in both directions. Indeed the local rotation subgroup has projective order at least $(p+1)/3>2$, so $W_2$ has no trivial local character, and local central scalars of index at most three have nontrivial square, so neither does $W_2'$. The same tests exclude local cyclotomic constituents by duality. Complex conjugation is a reflection with one fixed line on either plane. Norm and restriction identify the $W_2$ parts of the ordinary class groups of $F_2$ and $L$, as the extension has prime-to-$p$ degree. Consequently the multiplicities in the localized virtual units for $W_2,W_2'$ are $1+r_2-r_2'$ and $1+r_2'-r_2$, respectively. Each is at least one, proving (2). This gives two independent class-component conditions at a specified original prime. It supplies neither a bound for all isolated primes nor nonvanishing of either class group.

