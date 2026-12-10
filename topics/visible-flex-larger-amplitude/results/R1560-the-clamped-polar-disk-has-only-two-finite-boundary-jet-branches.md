# R1560. A finite metric realization has one of two boundary Taylor series on the quadratic-onset polar disk

**Status: proved.** Fix the exact metric of either pre-bent endpoint of the mode-two regular disk in Section 5 of [R1558](R1558-two-thick-isometric-spheres-in-different-components.md), with $e\ne0$, $\sigma\ne0$. Align the whole labelled rigid backing by a Euclidean motion. Every other realization with the same full metric, the prescribed backing two-jet, and a smooth extension from the active side to the rim has the entire boundary Taylor series of one of the two known realizations. If the new active disk is real analytic on the connected disk and analytically extends to the rim, it equals one of them. Accordingly those analytic realizations admit no nonconstant strong spatial-$C^2$ continuous aligned movie. A smooth active field flat to all orders on the rim, lower active regularity, or a changing backing remains outside the resulting isolation statement. The finite classification does not require a time derivative.

The proof is local along the entire periodic rim except for the final analytic continuation. It applies to any one-mode version of the same regular-end construction with the precise boundary hypotheses below. The two known graphs need only be invertible over the horizontal plane in a collar of this rim. At the rim their horizontal derivative is the identity. In particular this result applies also when the strong finite physical perturbation makes some more distant horizontal projection singular.

## The shared rim jets

Use positive integer $n\ge2$, put $l=n^2$, $s=1-r$, $t=nq$, and let
$$
 X=(re_r,f),\quad f=\sigma P(r)\cos t,\quad J=P'-lP/r,\quad D=P'-P/r.
$$
The upper coordinates here and below are the actual horizontal Cartesian coordinates when a surface is written as a graph; derivatives of $P$ initially refer to the midpoint disk. Assume $J(1)=0$, $J_1'=J'(1)\ne0$, and choose a smooth $a$ with $a(1)=1$, $a'=A s^2+O(s^3)$, $A>0$, and $a'P''+a''J=0$. Then
$$
 P''(1)=-2J'_1,\qquad P(1)=-\frac{3J'_1}{l(l-1)},\qquad D(1)=-3J'_1/l .
$$
The first formula follows at order $s^2$ in the resonance. Differentiating $J$ at the rim and using $P'(1)=lP(1)$ gives the others. These conditions hold for the second actual disk of R1558 and for its polynomial-onset broader annular relatives with this orientation and outer radius. The argument uses just one active-side collar.

The first field has vertical height $a$ and horizontal part
$$
 Y_h=v(-\cos t\,e_r+\sin t\,e_q/n),\qquad v=-\sigma a' rJ/(l-1).
$$
Translate the two targets so that their backing matches that of $X$. Write $T_\pm=X\pm e(Y-e_z)$. Their horizontal projections differ from the identity by $O(s^3)$ and their two-jets agree with $X$ on the rim. All $O(s^j)$ in the proof are Taylor remainders of one-sided smooth functions, on the compact angular circle; any fixed number of angular derivatives has the same order. Each available radial derivative reduces the stated order by one. The implicit function theorem provides single-valued horizontal inverse coordinates on an inward collar for each graph used below, allowing the collar to shrink separately for each realization. The circle $r=1$ and its first two coordinate jets stay fixed.

In their own horizontal graph coordinates the aligned target heights are
$$
 h_\pm=f\mp e A G_1(t)s^3/3+O(s^4),\qquad
 G_1=1+\sigma^2 P(1)^2[l^2\cos^2t+l\sin^2t].
 \tag{1}
$$
Indeed $a-1=-A s^3/3+O(s^4)$ and
$v=\sigma A J'_1s^3/(l-1)+O(s^4)$. At the rim $\nabla f=\sigma P(1)(l\cos t\,e_r-n\sin t\,e_q)$. Inverting the perturbed horizontal coordinate subtracts $\pm eY_h\cdot\nabla f$ from the height to this order. Substitution yields (1). The inverse coordinate differs from the old one by $O(s^3)$, so the errors caused by this change in an order-three coefficient are higher order. In particular $G_1=g_0+g_2\cos2t$ with $g_0>0$ and $g_2>0$.

## A periodic compatibility condition at the characteristic boundary

For a graph $M=(x,y,h)$ and a linearized zero-strain field $Z=(U_1,U_2,w)$ in its horizontal coordinates,
$$
 \operatorname{sym} DU+\operatorname{sym}(dh\otimes dw)=0
 \quad\Longrightarrow\quad
 [H_h,H_w]:=(\operatorname{cof}H_h):H_w=0 .                 \tag{2}
$$
The implication follows by applying $\partial_{yy}$ and $\partial_{xx}$ to the two diagonal equations and subtracting twice $\partial_{xy}$ of the mixed equation. Here $H$ is the ordinary Euclidean Hessian. Its polar orthonormal components are $u_{rr},u_{rq}/r-u_q/r^2,u_r/r+u_{qq}/r^2$. This use of (2) imposes no finite angular truncation.

Suppose on this graph $h=f+d(t)s^3+O(s^4)$, with $d=d_0+d_2\cos2t$, and that the first nonzero normal order of $w$ is
$$
 w=s^k c(q)+s^{k+1}b(q)+O(s^{k+2}),\qquad k\ge3 .
$$
The order $s^{k-1}$ in (2) depends only on $f$. Its polar Hessian on the rim has
$$
 (H_f)_{qq}=-\sigma J'_1s\cos t+O(s^2),\quad
 (H_f)_{rq}=-n\sigma D(1)\sin t+O(s),\quad
 (H_f)_{rr}=\sigma P''(1)\cos t+O(s).
$$
Writing $c_t=c_q/n$, the coefficient equation becomes
$$
 -6\sin t\,c_t+(k-3)\cos t\,c=0.                           \tag{3}
$$
The nonzero sector solutions are multiples of $|\sin t|^{(k-3)/6}$. Smoothness across the sector endpoints forces $k=3+6j$ with an integer $j\ge0$. For a noninteger exponent, a nonzero solution on any sector fails to be smooth at its endpoint. In the integer case the same $j$-th derivative must match across each zero, so globally $c=C\sin^j t$ for a single $C\ne0$, including $j=0$.

At order $s^k$, the leading contribution of $b$ paired with $H_f$ is a nonzero constant multiple of
$$
 -6\sin t\, b_t+(k-2)\cos t\,b .
$$
The other contributions from $f$ and the already fixed $c$ have character $(-1)^{j+1}$ under $q\mapsto q+\pi/n$, since $f$ changes sign. The new graph term paired with $s^k c$ is exactly
$$
 -3k(k+1)d(t)c(q)s^k+O(s^{k+1}).
$$
Its radial Hessian is $6ds+O(s^2)$, its angular Hessian is $-3ds^2+O(s^3)$, and its mixed term contributes first at $s^{k+1}$. Terms from $O(s^4)$ start beyond this order. Project the order-$k$ equation onto character $(-1)^j$ of the finite shift group of order $2n$. The old $f,c$ terms disappear. The projection of $b$ onto the opposite character must therefore solve, after a nonzero rescaling,
$$
 -6\sin t\, b_t+(6j+1)\cos t\,b=d(t)\sin^j t.             \tag{4}
$$
No symmetry of the original unknown $b$ was assumed.

Consider one sector $0\le t\le\pi$. Comparing Taylor terms of orders below $j$ in (4) at each endpoint forces all those coefficients of $b$ to vanish: the indicial factor is $6j+1-6m\ne0$ at integer $m$. Thus $u=b/\sin^j t$ extends smoothly at both endpoints and solves
$$
 -6\sin t\,u_t+\cos t\,u=d_0+d_2\cos2t.
$$
At $0,\pi$ its values equal those of $(d_0+d_2)\cos t$. On subtracting that function the new unknown vanishes at both endpoints; its forcing is $-(5d_0+7d_2)\sin^2t$. Multiplication by the integrating factor gives a derivative of the new unknown divided by $\sin^{1/6}t$. The endpoint limits are zero. Since $\int_0^\pi\sin^{5/6}t\,dt>0$, it follows that
$$
 5d_0+7d_2=0.                                                 \tag{5}
$$
In particular $d$ cannot be a nonzero constant times $G_1$ in (1). This excludes every finite-order zero-strain starting jet on either nonzero pre-bent target itself, including the formerly free radial cubic jet. It makes no assertion about fields whose active-side boundary Taylor series is zero.

## Nonlinear comparison of two actual metric realizations

Let $T$ be any other aligned same-metric realization with the prescribed two-jet, and set $D=T-T_+$, $M=(T+T_+)/2$. The identity of the two full metrics gives $\operatorname{sym}(dM\cdot dD)=0$ exactly. Near the rim $M$ is an immersion whose horizontal derivative is the identity there. Reparametrize both $M$ and its vector field $D$ by the inverse horizontal projection of $M$ to apply (2). If some boundary Taylor coefficient of $D$ is nonzero, choose the least such order $k\ge3$. In the material coordinates write its horizontal and vertical parts at that order as $U_k,c$. The leading order $s^{k-1}$ radial and mixed zero-strain equations, taken once with the fixed nondegenerate radial tangent and once with the fixed angular tangent, give
$$
 U_k=-c\nabla f|_{r=1}.
$$
Equivalently the leading vector is a multiple of the unnormalized material normal $(-\nabla f,1)$. It cannot have identically zero vertical coefficient. The $O(s^3)$ inverse change of coordinates preserves its first coefficient and (when $k=3$) its coefficient of order four; the ensuing higher terms are included in $b$ or the remainder in (2).

If $k>3$, the graph of $M$ has the same cubic height as $T_+$ in (1). Equations (3)–(5) contradict that cubic coefficient. If $k=3$, (3) forces $c$ to be constant in angle. The midpoint changes both height and horizontal position by half the leading difference. In its horizontal coordinates its cubic height coefficient is
$$
 d(t)=(-eA/3+c/2)G_1(t),
$$
because the horizontal displacement contributes $-\nabla f\cdot U_3/2$ in addition to $c/2$. Equation (5) forces $c=2eA/3$. This is precisely the third vertical jet coefficient of the aligned difference $T_--T_+$, by the material formula $-2e(a-1)$. Its two horizontal coefficients are determined by the same normal condition. Thus $T$ and $T_-$ agree through order three around the whole rim. If they had any higher first differing coefficient, apply the preceding $k>3$ argument to their midpoint with the other sign in (1), again impossible. This proves the two complete Taylor alternatives, including the possibility that $T-T_+$ was already flat at the rim.

If both active disk maps are real analytic through the rim, a zero full boundary Taylor series gives local equality and the identity principle gives equality on the connected analytic disk. A continuous path inside that analytic aligned class has image in a discrete two-point set. One-sided smoothness and a global $C^2$ seam alone allow flat differences, and the underlying target question retains this possibility. In particular this result neither supplies a tolerance floor for finite Gram data nor settles the infinitely flat onset obtained by choosing a higher-order zero of $J$ and a nonzero limiting $P''$.

## An explicit infinitely flat disk with matching endpoint signs

The finite classification above uses a simple zero of $J$. A different physical disk realizes the exceptional boundary behavior exactly. Put $n=2$, $x=r^2$ and choose
$$
 P=r^2-4r^4+3r^6-r^8,\qquad J=P'-4P/r=-2r(1-x)^2(1+2x).
$$
Use the height $f=\sigma P\cos2q$ and
$$
 a'=Cr(1-x)^{-4/3}(1+2x)^{-37/6}\exp[-x/(1-x)],\qquad
 a(0)=0,\quad a(1)=1.                                       \tag{6}
$$
Here $C$ is the positive reciprocal of the finite integral of the displayed unnormalized positive function in $dr$. At $r=1$ set $a'=0$. The exponential dominates every power of $(1-x)^{-1}$ after any finite number of differentiations. Thus $a-1$ and all its derivatives vanish on the rim; the nonconstant $a$ is not analytic through it. At the pole (6) is $r$ times a positive analytic function of $r^2$.

For a direct check,
$$
 P''=2-48x+90x^2-56x^3,\qquad
 \frac{d\log a'}{dx}
 =\frac{1-24x+45x^2-28x^3}{2x(1-x)^2(1+2x)}
 =\frac1{2x}+\frac{4}{3(1-x)}-\frac1{(1-x)^2}
       -\frac{37}{3(1+2x)}.
$$
It follows that $a''/a'=-P''/J$ in the open disk away from the center, with smooth extension of $a'P''+a''J=0$ throughout. Use the first field $Y$ above with $n=2$ and the single rigid backing of R1558. The two aligned maps $T_\pm=X\pm e(Y-e_z)$ are distinct for $e>0$, have exactly the same full metric, and now have identical boundary Taylor series to **every** order, because the horizontal part of $Y$ also contains the flat factor $a'$. Regularity at the pole follows as for Section 5 of R1558. This provides two actual maps realizing the flat-difference possibility.

The region $a''>0$ is the interval from the pole to the first zero of $p(x)=1-24x+45x^2-28x^3$. That zero is below $.05$. Indeed $p(0)=1$, $p(.05)<0$, and its only further possible turn points $1/2,4/7$ have negative values, as does $p(1)$. For $D=P'-P/r$, $D/r=1-12x+15x^2-7x^3$ is positive on this rising interval, since $1-12(.05)-7(.05)^3>0$. As $J$ has no interior zero, both $J^2/(a')^2$ and $4D^2/(ra'a'')$ have a strictly positive infimum there. At the pole their limits are $4/C^2$, and at the other endpoint the second goes to infinity. The exact sign formula in R1558 now proves that for every sufficiently small fixed $\sigma\ne0$ and sufficiently small nonzero $e$ all positive-curvature endpoint signs agree. The same backing and compact normal-map stability give $D_0<2.65$ and both reaches above $.27$ for these parameters. The two marked poles move by a distance change of $2e$; the oriented volume difference divided by $e$ is continuous and is $2\int(1-a)\,dA>0$ at $\sigma=0$. Thus there remain two different unmarked images. This example gives an actual sign-compatible, infinitely flat physical input. Its quantitative material witness is only $e$, and no connecting isometric path or nonrigid infinitesimal field of $T_+$ has been inferred.

There is a strict pole test before attempting a macroscopic stroke on (6). With $y=x/(1-x)$, its factor $(1-x)^{-4/3}\exp[-x/(1-x)]$ is at most $(1+y)^2\exp(-y)\le4/\exp(1)<3/2$. Thus
$$
 C^{-1}<\frac34\int_0^\infty (1+2x)^{-37/6}\,dx=\frac9{124}.
$$
At the pole $dT_\pm$ is the horizontal identity, and the two principal curvatures there are the diagonal entries of $\operatorname{diag}(2\sigma,-2\sigma)\pm eCI$. Their greatest absolute value is at least $|e|C$. The actual outer rim has horizontal diameter two, so $D_0\ge2$ and the required tube forces each absolute curvature at most 5. For every $|e|\ge.4$ formula (6) instead gives $|e|C>5$. Hence this particular pressure word cannot pay the tube at a stroke large enough to obtain $.2D_0$ from its known pole-pair material bound $|e|$, for every $\sigma$. The inequality makes no upper claim for other material witnesses at smaller $|e|$. A different pressure or a different initial graph is needed for that macroscopic stroke.
