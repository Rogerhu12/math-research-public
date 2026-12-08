# The complete quadratic unit Mellin digit as a logarithmic trace on the original old marks

**Status: proved.** This is an exact expression for the complete original quadratic coefficient; no horizontal nonvanishing or usual-primary finiteness is asserted.

Use the actual two rows of [R6](R6-first-division-moment-formula.md), proof 5d6dee71ae6b10db023076615340280e5d6102c5, on $E:y^2=x^3-x$ with $\omega=dz=dx/(2y)$. Put $w=y/x$. For $d=137,219$ let $P_b$ and $\chi_b=(N(1+\bar\lambda b)/d)$ be precisely the dyadic and odd CRT marking of R6, so

$$

 f_d(Z)=2\sum_{b\bmod d}\chi_b w(P_b+Z),\qquad \sum_b\chi_b w(P_b)=0.

$$

The last equality is $f_d(O)=0$. Sums below omit the terms with zero weight. Retain the single ordinary Igusa chart $\theta^*\omega=\lambda_I\,dX/(1+X)$, the original bounded additive measure $\mu_d$ whose Amice transform is $f_d\circ\theta$, and the original unit Mellin series $\mathscr F_d(T)=\int_{\mathbb Z_p^\times}(1+T)^{\ell_b(x)}d\mu_d(x)$ of R123(3) and R133, proof blobs 5424800e909e14e44e161ea79da82e8112b19010 and 70c752c994740df3a2df955bcfc34934529d96a2. Here $b$ in $\ell_b$ denotes a generator of $\mathbb Z_p^\times$ and is separate from the old marking index in the finite sum. Write $\delta=b^{p-1}-1$, $\ell_b(x)=\log(x^{p-1})/\log(1+\delta)$, $M_{2,d}=[T^2]\mathscr F_d(T)$. Every ordinary $p$ considered is sufficiently large, excludes all fixed bad places, and has $p=4e+1$.

## One complete classical moment

There is an equality modulo $p$ in the common unramified ordinary coefficient ring

$$

 M_{2,d}\equiv{\lambda_I^{p-1}D_z^{p-1}f_d(O)\over\delta^2}.                 \tag{1}

$$

The quotient is integral. Indeed $x^{p-1}=(1+\delta)^{\ell_b(x)}$ on units and $v_p(\delta)=1$. The unconditional divisibility $\mathscr F_d(T)\in T^2\mathcal O[[T]]$ of R123 gives $\int_{\mathbb Z_p^\times}x^{p-1}d\mu_d=\mathscr F_d(\delta)\equiv\delta^2 M_{2,d}\pmod {p^3}$. The complementary integral over $p\mathbb Z_p$ belongs to $p^{p-1}\mathcal O$ by bounded integrality. Differentiating the actual Amice transform with $((1+X)d/dX)^{p-1}$ gives the numerator on the full domain. In particular both lower Mellin coefficients are used in (1). Under the original usual-primary infinity hypothesis for both curves, R123 gives $\mathscr F_d\in T^4\mathcal O[[T]]$ for both, so the two numerators in (1) belong to $p^4\mathcal O$.

## The same two fixed rows on the dyadic quotient

Let $u=1/x$, $V=u^2$, $F_d(V)=(f_d(u)+f_d(-u))/2$ as in [R135](R57-one-hundred-thirty-fifth-supplement-the-complete-tame-moments-and-the-joint-native-coefficient-gcd.md), commit 14ff735de780373343816fa9b2569e588c484140. Use the rational functions

$$

 W={-4V\over(1-V)^2},\qquad S_d(W)={1-V\over1+V}F_d(V).

$$

The right side is invariant under $V\mapsto1/V$, because $F_d(1/V)=-F_d(V)$, hence defines the displayed rational function of $W$. Its full coefficient sequence is

$$

 [W^j]S_d(W)=2(-4)^{-j}\sum_b\chi_b w(P_b)^{4j+1}\qquad(j\ge0).           \tag{2}

$$

Indeed $dW/W=((1+V)/(1-V))dV/V$, so the left side equals $(-4)^{-j}[V^j](1-V)^{2j}F_d(V)$. On the $V$-line the differential $F_d(V)((1-V)^2/V)^j dV/V$ is invariant under inversion, and its residues at zero and infinity agree. At each remaining pole $t$, take its unique representative $-P_b$ with the original dyadic component, as in R135. Before projection the $z$-residue is $-2\chi_b$ from $w(z)=-1/z+O(z^3)$. The other translate in the projection is regular there, so the projected $z$-residue is $-\chi_b$. If $r_t$ denotes the $V$-residue of the function $F_d$, then $D_zV=-4w V$ implies $r_t/t=4\chi_b w(-P_b)=-4\chi_b w(P_b)$. Finally $(1-t)^2/t=w(P_b)^4$. The residue theorem gives (2), including the zero constant. The identity uses each physical pole once, with no rotation or absolute-value factor.

## A fixed logarithmic system and the two complete traces

Define

$$

 Z(s)=\sum_{j\ge0}{\binom{2j}{j}\over4^j(4j+1)}s^j,\quad L(s)=\log Z(s),\quad
 L_1(s)=[L(s)]_{<e},\quad L_2(s)=[L(s)^2]_{<e}.

$$

Both truncations are polynomials integral at $p$: their coefficients only use $4j+1<p$ and power-series logarithm divisors $1,\ldots,e-1$. Write $\eta_b=-4/w(P_b)^4$. These points and their weights are fixed independently of $p$. They are units at every good study place: both poles and zeros of $w$ have 2-primary support, while the old points have nonzero prime-to-$p$ odd component at such a place. Then (1) and (2) give the full congruence

$$

 {\delta^2 M_{2,d}\over 2(p-1)!\lambda_I^{p-1}}
 \equiv
 \sum_b\chi_b w(P_b)^p
       \left(1-pL_1(\eta_b)+\tfrac{p^2}{2}L_2(\eta_b)\right)
 \pmod {p^3}.                                                               \tag{3}

$$

Thus the entire right side divided by $p^2$ reads the original quadratic digit up to the displayed explicit unit. Both rows use the same $L$.

For the proof let $r=\sqrt u=z+\cdots$. The identity $(D_z u)^2=4u(1-u^2)$ gives $z(r)=\int_0^r(1-v^4)^{-1/2}\,dv=r Z(r^4)$. The Gaussian isogeny $[1+i]$ has $x([1+i]P)=-i w(P)^2/2$ by the chord formula. It sends $r$ to $(1+i)r/\sqrt{1-r^4}$ and $z$ to $(1+i)z$; in particular $Z(W)=\sqrt{1-V}\,Z(V)$. For any $n\ge1$, formal residue substitution gives

$$

 [z^{4n}]f_d(z)=[V^n]F_d(V)(1-V)^{-1/2} Z(V)^{-4n-1}
              =(-4)^n[W^n] S_d(W)Z(W)^{-4n-1}.

$$

The first step uses the $\mu_4$ projection at the invariant weight $4n$, and $dz/dr=(1-r^4)^{-1/2}$. The second uses the preceding isogeny relation and the exact $dW/W$. At $n=e$ the exponent is $-p$. Since $S_d(0)=0$, the coefficient sought only uses the powers through $e-1$ of $Z^{-p}$. In degree $<e$, the exponential of $-pL$ is congruent to $1-pL+p^2 L^2/2$ modulo $p^3$. Indeed every contributing divisor from the exponential has order below $e<p$. Substitution of the entire coefficient row (2) now gives (3). In particular $L_2$ is formed by truncating after squaring. Under the simultaneous usual-primary infinity hypothesis, (3) has the stronger right side $0\bmod p^4$ when one also retains the term $-p^3[L^3]_{<e}(\eta_b)/6$ inside the sum. For this assertion use the stronger $p^4$ divisibility after (1), and expand the same exponential one term further.

On the opposite-sign old ray of R135 there is a fully rational residue-field version. Frobenius acts on each primitive $P_b=\tau+U$ either as the identity or as $\tau-U=-P_b+T_0$, where $2\tau=T_0$. Both actions fix the value of $w$: negation and translation by $T_0$ separately negate it. Thus $w(P_b)^{p-1}\equiv1\bmod p$ for both entire physical orbits at the chosen place. Each $\eta_b^e=1\bmod p$ too, since $(-4)^e=(-1)^e(2/p)=1\bmod p$ by Euler's criterion. Put $Q_b=(w(P_b)^{p-1}-1)/p$ in the unramified local ring and write $w_b=w(P_b)$. Using $\sum_b\chi_b w_b=0$ and $w_b^p=w_b(1+pQ_b)$ gives

$$

 \sum_b\chi_b w_b\bigl(Q_b-L_1(\eta_b)\bigr)\in p\mathcal O,\qquad
 {\delta^2 M_{2,d}\over2p^2(p-1)!\lambda_I^{p-1}}
 \equiv {1\over p}\sum_b\chi_b w_b\bigl(Q_b-L_1(\eta_b)\bigr)
       +\sum_b\chi_b w_b\bigl(L_2(\eta_b)/2-Q_bL_1(\eta_b)\bigr)
 \pmod p.                                                                    \tag{4}

$$

The first divisibility follows from the unconditional $p^2$ in (1) applied to the whole orbit. Formula (4) uses no term-by-term division of $Q_b-L_1(\eta_b)$ by $p$. The fixed system has two distinct old orbits, one for each $d$, and a common truncation and weight. Its truncation boundary and Fermat quotients vary with $p$. No nonvanishing of either complete signed trace in (3) or (4), nor a cross-prime bound for their common divisibility, has been proved.
