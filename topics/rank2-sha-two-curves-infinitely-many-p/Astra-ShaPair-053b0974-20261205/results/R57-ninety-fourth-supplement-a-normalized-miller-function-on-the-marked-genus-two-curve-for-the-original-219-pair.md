# A normalized Miller function on the marked genus-two curve for the original 219 pair

Put $d=219$, $E:y^2=x^3-d^2x$, and $[i](x,y)=(-x,iy)$. Use $P=(-144,1980)$ and $Q=(507,10296)$, the two integral Mordell–Weil generators of the [eighty-ninth supplement](R57-eighty-ninth-supplement-the-two-integral-mordell-weil-generators-from-the-original-219-shapes.md). Let $q=\pi\bar\pi$ be a sufficiently large original split auxiliary prime with $(3/q)=1$ and $(219/q)=-1$. Write $\pi=a+bi$ primary and orient $i$ in $k=\mathbf F_q$ by $\pi=0$. In this orientation the Frobenius of the square curve $E_1$ is $\pi$, and its nonsquare quadratic twist $E$ has Frobenius $-\pi$. Set
$$
 n=q-1,\qquad m=-2b,\qquad
 \alpha=n+mi=(\bar\pi-1)(\pi+1),\qquad
 \lambda=d[\alpha]=2a-1\ \text{in }k.
$$
The separable degree of $[\alpha]$ equals $N\alpha$ since $\lambda\ne0$ for large $q$: $|2a|\le 2\sqrt q$ and $2a\ne1$ in $\mathbf Z$. The endomorphism $[\alpha]$ kills $Q\in E(k)$, as Frobenius fixes $Q$. It also kills $E[2]$, since $n$ and $m$ are even. We use multiplicative evaluation of a rational function on a divisor, with norms on closed points.

There is a rational function $f_q$ over $k$, unique up to $k^\times$, with
$$
 \operatorname{div} f_q=n[Q]+m[iQ]-(n+m)[O].
 \tag{1}
$$
Indeed its divisor has degree zero and its sum in $E(k)$ is $\alpha Q=O$. Define $\mathcal C_q=f_q(P)/f_q(-P)$. We omit the fixed finite set of primes where the displayed marked points or the supports used at these evaluations meet unexpectedly. This is the oriented, full multiplicative Miller coordinate. No division in $k^\times$ by $b$, by $q-1$, or by a study-prime power is involved.

On the marked genus-two curve of the [ninety-first supplement](R57-ninety-first-supplement-one-genus-two-point-for-the-original-219-pair-and-its-two-poincare-divisors.md) set
$$
 \begin{gathered}
 C:\ d s^2=3(r^2-1)(2r^2+1)(r^2+2),\quad
 W=(1,0),\quad Z=(r_0,396/125),\quad r_0=13/5,\\
 u=(1-r^2)/(r^2+2),\quad v=3r^2/(r^2+2)=1-2u,\quad
 y=d^2s/(r^2+2)^2,\quad
 \phi_1=(du,y),\quad \phi_2=(dv,2ry).
 \end{gathered}
$$
The hyperelliptic involution $\iota$ negates $s$ and negates both elliptic projections. Write $T_0=(0,0)$ and $T_+=(d,0)$. The images at $W$ are $(T_0,T_+)$ and the images at $Z$ are $(P,Q)$. The maps in the following signed divisor are the unshifted maps:
$$
 \mathscr D_\alpha=(\phi_1-[\alpha]\phi_2)^*[O]
                    -(\phi_1+[\alpha]\phi_2)^*[O].
 \tag{2}
$$
Each map has degree $2(1+N\alpha)$, including inseparable multiplicities if applicable. This follows by composing the row $(1,\mp\alpha)$ with $(\phi_{1,*},\phi_{2,*})$ and its polarization dual, whose two-by-two product is $[2]$. In particular neither map is constant.

**The normalized function and its value.** There is a unique $H_\alpha\in k(r)^\times$ such that
$$
 \operatorname{div}_C H_\alpha=\mathscr D_\alpha,\qquad
 H_\alpha(1)=1.
$$
It gives the exact two readings
$$
 H_\alpha(r_0)=\mathcal C_q^{-1},\qquad
 \left(\frac{r-r_0}{r-1}\right)(\mathscr D_\alpha)=\mathcal C_q^{-2}.
 \tag{3}
$$

To prove this, regard $Y$ as the generic point of $E$ and take the Miller function $f(X,Y)$ on $E_{k(Y)}$ with divisor in $X$
$$
 n[Y]+m[iY]-[\alpha Y]-(n+m-1)[O].
$$
The specified generator exists over $k(Y)$ by the same Picard-group criterion as in (1). Its quotient $K(X,Y)=f(X,Y)/f(-X,Y)$ is independent of the generator. Each possible vertical divisor on $E_X\times E_Y$ is preserved by $X\mapsto-X$, so its coefficient in $\operatorname{div}K$ is zero. Negating both arguments preserves the generic divisor: $f(-X,-Y)$ and $f(X,Y)$ have equal divisors in $X$. Applying the quotient shows $K(-X,-Y)=K(X,Y)$.

Consequently $K_C=K(\phi_1,\phi_2)$ is a nonzero rational function in $k(r)$. For the two comparison graphs of $X=\pm Y$, the ninety-first supplement gives the actual pulled-back difference $\operatorname{div}_C g_0$ with $g_0=(2r-1)/(2r+1)$. For $X=\pm iY$ the pulled-back difference is zero. These are equalities of intersection divisors, including the points where both elliptic abscissas have poles. The graphs of $X=\pm\alpha Y$ contribute exactly (2). Thus
$$
 \operatorname{div}_C K_C=n\,\operatorname{div}_C g_0-\mathscr D_\alpha .
 \tag{4}
$$
At $(T_0,T_+)$ none of these graphs passes through the point: $\pm T_+=T_+$, $\pm iT_+=(-d,0)$ and $\alpha T_+=O$. Along $X=T_0$, the actual quotient is identically one, so $K_C(W)=1$. Restricting to $Y=Q$ gives the same divisor in $X$ as $f_q(X)/f_q(-X)$. Restriction is valid as there are no vertical components. Its possible constant is again fixed at $X=T_0$, which is outside the support for large $q$. Consequently $K_C(Z)=\mathcal C_q$. Now
$$
 H_\alpha=(3g_0)^n/K_C.
$$
The factor $3$ gives normalization at $r=1$. At $r_0$ the number $3g_0(r_0)$ is a nonzero element of $k$, hence its $n$th power is one. This proves the first evaluation in (3). For $k_0=(r-r_0)/(r-1)$, $\operatorname{div}_C k_0=[Z]+[\iota Z]-2[W]$. At its three support points, $\alpha\phi_2$ is $O$ whereas $\phi_1$ is $P,-P,T_0$, all different from $O$. Ordinary Weil reciprocity with disjoint divisors gives $k_0(\mathscr D_\alpha)=H_\alpha(Z)H_\alpha(\iota Z)/H_\alpha(W)^2$ and proves (3).

**Fixed points on the abscissa line.** There is also a formula for the unsquared coordinate in (3) which uses only the rational Lattès map of $[\alpha]$ in characteristic $q$. Write $\Lambda(v)=x([\alpha]Y)/d$ for $v=x(Y)/d$, and let $A(v)=1-2\Lambda(v)$. For each geometric fixed point of $A$ let $e_v$ be its fixed-point multiplicity and $t_v$ its derivative in a local coordinate; at infinity use $1/v$. Then
$$
 \mathcal C_q^{-1}=
 \prod_{A(v)=v}
 \left(\frac{(\lambda+r_0t_v)(\lambda-t_v)}
              {(\lambda-r_0t_v)(\lambda+t_v)}\right)^{
                     e_v-\mathbf1_{\{v=\infty\}}}.
 \tag{5}
$$
An exponent zero is omitted. Fixed-point multiplicity means intersection with the diagonal, regardless of whether the fixed point is simple.

For a finite fixed $v$, $Y$ cannot be two-torsion since $[\alpha]$ kills $E[2]$. The common normalized abscissa of $\phi_1$ and $\alpha\phi_2$ is $u=(1-v)/2=\Lambda(v)$. The invariant differential gives $y([\alpha]Y)=\Lambda'(v)y(Y)/\lambda$. At a fixed point, the elliptic equation also gives
$
 \Lambda'(v)^2v=\lambda^2(3-v)/8
$
after cancelling $v^2-1$; these excluded values are two-torsion. This verifies $(-\lambda/t_v)^2=2v/(3-v)$ whenever the ordinate is nonzero. If this ordinate is nonzero, $y(\phi_2)=2r\,y(\phi_1)$ implies that the positive graph occurs at $r=-\lambda/t_v$ and the negative graph at $r=+\lambda/t_v$. The maps to the $v$-line are unramified here: the map $r\mapsto v$ ramifies only at $0,\infty$ and those two fibres do not give the present case; a branch of $C\to\mathbf P^1_r$ would give $Y=O$ or a two-torsion point. Thus the corresponding factor of $H_\alpha$ on the $r$-line is $((r+\lambda/t_v)/(r-\lambda/t_v))^{e_v}$ up to its constant. If the ordinate is zero then $u=0,1,-1$. The first two possibilities give $v=1,-1$ and contradict $\alpha E[2]=O$. For $u=-1$, $v=3$, $r=\infty$, the second elliptic projection ramifies whereas the first is unramified. Both graphs contribute equally, $t_v=0$, and (5) contributes one.

At $v=\infty$ one has $\Lambda(v)\sim v/\lambda^2$ and $t_\infty=-\lambda^2/2$. The two points $r^2=-2$ are Weierstrass points, with both projections unramified above $O$. Their tangent ratio is $d\phi_1/d\phi_2=-r$. For $\lambda^2\ne-2$ both graph intersections are simple at both points and $e_\infty=1$. For $\lambda^2=-2$ the positive graph is tangent at $r=-\lambda$ and the negative graph is tangent at $r=\lambda$. At either point the difference of inverse abscissas of $\phi_1$ and $[\alpha]\phi_2$ has order $2e_\infty$: the rational function $1/u-1/\Lambda(v)$ differs by a unit near infinity from $1/v-1/A(v)$ and $1/v$ has a double zero on $C$. Inverse abscissa is the quotient coordinate for local negation at $O$, so this order is the sum of the two local graph multiplicities. The transversal one is one. Their signed difference descends to order $\pm(e_\infty-1)$ on the $r$-line, since $C\to\mathbf P^1_r$ has index two there. Here $t_\infty=1$, giving precisely the corrected exponent in (5). Evaluating all the factors at $r_0$, after normalizing each at $r=1$, proves (5). The support check in (3) and its version at $r=-1,-r_0$ exclude any zero denominators among the contributing factors. The latter version follows directly from $v(-r)=v(r)$, so $\alpha\phi_2=O$ at all four fibres in question.

These calculations concern the full multiplicative coordinate of (1) at the original marked pair. In particular its square inverse is a function on a fixed curve evaluated on the explicit moving elliptic intersection (2). The proposed equality of the complete four-colour Hamilton product with $\mathcal C_q^{12}$ still requires a comparison with all its norm-$q$ correspondences.


## Original-coordinate record

The original quartet of functions and auxiliary-prime orientation are those in [the original R3](../../Astra-ShaPair-c9c9d1e4-20261205/results/R3-the-four-colours-and-original-219-brandt-product.md), blob `b2a8401aa948a99272f2eebbaead7b1e9072ee65`. The basis result is commit `1fd0d92329d32fac357f4a8dced4f2457c2ba768`. Equations (3) and (5) identify only the full Miller coordinate; they do not identify it with the complete original Hamilton product. The latter has the distinct actual-section realizations recorded in the ninety-second and ninety-third supplements.
