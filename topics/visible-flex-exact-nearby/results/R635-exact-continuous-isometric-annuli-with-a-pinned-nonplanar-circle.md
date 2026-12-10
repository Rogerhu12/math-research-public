# A continuous exact isometric family with one spatially fixed nonplanar asymptotic circle

**R635, proved on an annulus.** There is a $C^\infty$ metric of strictly negative curvature on a compact annulus of positive width and a continuous one-parameter family of smooth isometric embeddings in three-space. The same closed nonplanar curve in its interior and its entire oriented frame are pointwise fixed. The second fundamental forms are pairwise different on the curve. One can use any compact nontrivial parameter interval inside $a>\max|z|$ below, shrinking the common width accordingly. The embeddings depend continuously in every finite differentiability norm. No closure by two outer pieces, fixed open grip, or macroscopic reach and displacement bounds are asserted.

We give the actual reference, then solve the periodic transverse compatibility conditions to every order for a continuum using a second transverse variable. A singular hyperbolic evolution corrects the flat error on both sides. The metric is chosen **once**, before varying the comparison.

The principal-normal ruled reference is classical. Ghomi, Qiu, Raffaelli and Zhang (2026) use that reference and a binormal indicatrix to construct compactly supported infinitesimal bendings and pairs of exact isometric closed embeddings in sections 2–4 of [Nonrigidity of smooth tight surfaces](https://arxiv.org/html/2611.17269v1). Here the comparison keeps the spatial core and its full frame fixed and changes its transverse normal curvature. The three-moment perturbation below changes the reference into a nonruled strip before the common comparison metric is chosen.

## An embedded spatial seam

Put $p_b(t)=\sin4t+b\sin2t$, $q(t)=\sin t$, for $t$ modulo $2\pi$, and set
$$
 B(t)=(h(t),\epsilon p_b(t),\epsilon q(t)),\qquad
 h(t)=\sqrt{1-\epsilon^2(p_b(t)^2+q(t)^2)},\qquad
 \gamma'(t)=B(t)\times B'(t).
$$
For sufficiently small positive $\epsilon$ the quantities are smooth. The reflection $S=\mathrm{diag}(1,1,-1)$ gives $B(t+\pi)=SB(t)$, so the first two components of the integral of $\gamma'$ over the period vanish. The third is $2\epsilon\int h p_b'$. After division by $\epsilon^3$ this is a smooth function of $(\epsilon^2,b)$ with value $\pi b$ at $\epsilon=0$, since $\int p_b^2p_b'=0$, $\int\sin^2t\,4\cos4t=0$, and $\int\sin^2t\,2\cos2t=-\pi$. The implicit-function theorem provides a fixed $b(\epsilon)=O(\epsilon^2)$ with exact spatial closure.

The last two coordinates of $\gamma/\epsilon$, with the origin translated, converge in $C^1$ to $(-q,p_0)$. This regular plane curve has three transverse double points, with $q=0,\pm1/\sqrt2$. Indeed equal sine values force $t'= \pi-t$ modulo the period, and equal fourth sines then force $\sin4t=0$. Remove the coincident parameters $\pi/2,3\pi/2$. At the central crossing the two first spatial coordinates differ at leading order by
$$
 \epsilon^2\int_0^\pi(p_0q'-q p_0')\,dt
 = 16\epsilon^2/15 .
$$
At either other crossing the two traces enclose a single simple plane lobe, so twice its signed area is nonzero. These first-coordinate formulas follow from $(B\times B')_1=\epsilon^2(p_b q'-q p_b')$. By the transverse implicit-function theorem, the perturbed plane projection has a unique pair of intersecting parameters near each indicated pair. Compactness away from the parameter diagonal and the three double pairs, and local injectivity along the diagonal, exclude other spatial collisions. Thus $\gamma$ is embedded for sufficiently small positive $\epsilon$.

Use the actual arclength $s$ of $\gamma$, with period $L$, and differentiate in $s$ below. The frame is $T=B\times B_s,\ N=-B_s,\ B$, because $|\gamma'|=|B'|$, $B\perp B'$, and $B'\ne0$ by regularity of the small plane model. It satisfies $T'=kN,\ N'=-kT+B,\ B'=-N$. Torsion in this smooth signed frame is identically one even at zeros of $k$. The proper rotation $R=-S$ gives $T(s+L/2)=RT(s)$, $N(s+L/2)=-RN(s)$. Thus $k(s+L/2)=-k(s)$. In particular $z(s)=\tfrac12\int_0^s k$ is periodic. The curve is nonplanar, as its torsion equals one on each arc of nonzero curvature.

## The exact seam equations

First take the genuine reference $X(s,v)=\gamma(s)+vN(s)$. For sufficiently small width this is an embedded annulus by compactness and the embedding of the core. Its Fermi metric is $dv^2+A^2 ds^2$ with $A^2=(1-kv)^2+v^2$ and $K=-A^{-4}$. Choose the normal to equal $B$ on the seam. Write $L_2,M_2,N_2$ for the $ss,sv,vv$ second-form entries of a putative smooth comparison preserving the actual seam and frame. To avoid regularity assumptions hidden in differentiation, the identities below concern smooth jets, or comparisons regular enough for the displayed two normal derivatives. Along the seam $L_2=0,\ M_2=1,\ N_2=H$. Set $P=(N_2)_v|_0$. The Gauss and Codazzi equations are
$$
 L_2N_2-M_2^2=K A^2,\quad
 (L_2)_v=(M_2)_s-(A_s/A)M_2+AA_vN_2+(A_v/A)L_2,\quad
 (M_2)_v=(N_2)_s-(A_v/A)M_2 .
$$
On the seam $A_v=-k,\ A_{vv}=1$. The first transverse derivative of Gauss therefore gives $H'=-kH^2/2$. Every sufficiently large real $a$ of either sign gives the smooth periodic solution $H=1/(a+z)$. The solution $H=0$ is represented separately.

For the second derivative, Codazzi at the seam gives
$$
 (L_2)_v=-kH,\quad (M_2)_v=H'+k,\quad
 (L_2)_{vv}=H''+2k'+(2k^2+1)H-kP,\quad
 (M_2)_{vv}=P'-1+2k^2+kH'.
$$
The reference has $(KA^2)_{vv}=2-6k^2$. Substitution, followed by $H'=-kH^2/2$, yields
$$
 (P/H^3)' = k'/H^2-k'/4+(5k^2+1)/(2H).
$$
The period of the right hand side equals $\tfrac12\int(3k^2+1)/H$, because $(1/H^2)'=k/H$. Its sign is strict. Thus this particular ruled annulus admits no smooth comparison with these fixed seam data and $H\ne0$, despite the identical first return. This says nothing about companions agreeing through $H=0$.

## One reference makes the next return vanish for every parameter

Modify the actual reference once by
$$
 \widehat X(s,v)=\gamma(s)+vN(s)+v^3P_0(s)B(s)/6.
$$
It is still an embedded annulus of some positive width. In its own intrinsic Fermi chart around the same curve, its second form on the seam has $H=0$, $P=P_0$. Indeed in the displayed initial coordinates $X_{vv}=0$, $X_{vvv}=P_0 B$ on the seam. A material normal geodesic issued with velocity $\partial_v$ differs to third order only by a tangential correction, which leaves this normal component unchanged. Its $M_2=1,\ L_2=0$ and the frame agree with the preceding reference. Consequently $K=-1$ and $A_v=-k,\ A_{vv}=1$ on the seam. The first derivative of $KA^2$ there agrees with the ruled case, by Gauss and Codazzi evaluated on $H=0$. For the second derivative of $KA^2$, the same calculation on the new baseline $H=0,\ P=P_0$ changes the ruled value by $-2P_0'$. All coefficients in the four displayed Codazzi derivative formulas on the seam require only $A,A_v,A_{vv},A_{sv}$. They retain their stated values. In the integrated second comparison equation the sole addition to the right side is $P_0'/H^3$.

Writing $x=1/H=a+z$, the second return is exactly
$$
 {\cal R}(a)= \frac12\int_0^L(3k^2+1)x\,ds
               - \frac32\int_0^L P_0 k x^2\,ds .
$$
One can set every coefficient of this quadratic in $a$ to zero simultaneously, by the single fixed choice
$$
 \int P_0 k=0,\qquad
 \int P_0 k z=\frac16\int(3k^2+1),\qquad
 \int P_0 k z^2=\frac13\int(3k^2+1)z .
$$
Take $P_0$ in the real span of $k,kz,kz^2$. The Gram matrix is positive definite because on any nonempty open arc of nonzero $k$, $z'=k/2\ne0$, and a quadratic polynomial cannot vanish on the range of $z$ there without being identically zero. The resulting reference is independent of $a$. For each allowed $a$, integrate the scalar equation for $P/H^3$ with arbitrary initial value. The zero of ${\cal R}(a)$ guarantees a periodic $P$. These are exact periodic compatibility data of one fixed realized metric and one nonplanar spatial seam. No estimate on a limit of successive jets or positive-width matching of comparison surfaces follows from these two identities.

## A coefficient needed for the true evolution

One can carry the same choice of fixed reference through one more entire periodic equation. Set $A(0)=1,A_v(0)=-k,A_{vv}(0)=1,A_{vvv}(0)=3k$; the last identity follows from $K_v=-4k$. Write $P=p_0+p_1H+p_2H^2+p_3H^3$, with $p_0=P_0$. The second return gives the coefficient equations
$$
 p_1'=k'-3kp_0/2,\qquad p_2'=(5k^2+1)/2-kp_1,\qquad
 p_3'=-k'/4-kp_2/2 .
$$
There are periodic smooth solutions: first take $P(0)=0$ when choosing the integration constant in $P/H^3$, then integrate that equation. Its integrand is a polynomial of degree at most three in $a$; expanding the solution again in $H=1/(a+z(s))$ gives degree at most three. The degree-three coefficient in $a$ of the integral is $p_0(s)-p_0(0)$. To have the constant term of $P$ equal precisely $p_0$, use $P(0)=p_0(0)$ instead. The identical zero of the preceding return guarantees periodicity for this choice as well.



## The entire return polynomial at every order

From here write $l,m,n$ for the second form entries and use subscripts $[j]$ for their $j$-th $v$ derivatives at zero. Let $p_j$ denote $n_{[j]}$ on the reference ($p_0$ in this indexed notation is zero; $p_1=P_0$ of the preceding construction). At each subsequent order prescribe
$$
 n_{[j]}(0)=p_j(0),\qquad j\ge1,
$$
where the argument is the station. There is no periodicity requirement on the open station interval until a return has been evaluated.

Assume the lower orders through $n_{[j-1]}$ are already periodic for every $a$. The two Codazzi equations at order $j$ give
$$
 l_{[j+1]}=-k n_{[j]}+\text{known},\qquad
 m_{[j+1]}=\partial_s n_{[j]}+\text{known}.
$$
At order $j+1$ in Gauss the new terms are $H l_{[j+1]}+(j+1)l_{[1]} n_{[j]}-2m_{[j+1]}$, since $l_{[0]}=0,m_{[0]}=1,l_{[1]}=-kH$. Subtract the same equation on the reference. This gives
$$
 2 n_{[j]}' + (j+2)kH n_{[j]}=F_j+2p_j',                 \tag{4}
$$
where $F_j$ is independent of $p_j$. Indeed only derivatives of $A$ through order $j+1$ and their station derivatives have been used in Codazzi; the derivative of $KA^2$ cancels before substitution. A new reference term $v^{j+2}b_j(s)B(s)/(j+2)!$ changes $p_j$ by $b_j$ and does not affect these lower metric jets. Through order $j+1$ the position jets are unchanged, and the order-$j+2$ difference is a pure normal vector in the pure transverse slot, orthogonal to both tangents. Fermi changes of coordinates through order $j+1$ use at most these metric jets, and at the next order affect the position difference only tangentially. This also explains how to prescribe any required $p_j$ from the preceding actual reference.

The obstruction to periodicity, multiplied by its integrating factor at the initial point, is
$$
 R_j(a)=a^{j+2}(n_{[j]}(L)-n_{[j]}(0))
 =\tfrac12\int_0^L (a+z)^{j+2}F_j\,ds
 -\tfrac{j+2}{2}\int_0^L k p_j(a+z)^{j+1}\,ds .       \tag{5}
$$
It is crucial to prove that the **first** term is polynomial, not just the second.

**A transverse variable removing the possible finite poles.** Use any smooth reference realizing the finitely many coefficients needed so far. One may compute with formal Taylor series on the station interval: the first-order equations (4) continue the series there without periodic endpoint conditions, so identities below may be differentiated to arbitrary finite order. Put $m_g=A\sqrt{-K}$, and use the two actual null slopes
$$
 x=-l/(m+m_g),\qquad y=-(m+m_g)/n,\qquad
 y-x=-2m_g/n .
$$
Their first-order equations, derived below, are $D_x y=F(x,y)$ and $D_yx=F(y,x)$ with $D_x=\partial_s+x\partial_v$. Write $D=A_s/A,\ B_1=A_v/A,\ W=AA_v,\ \lambda_i=\tfrac12\partial_i\log\sqrt{-K}$. Then
$$
 F(x,y)=W+yD+y(x+y)B_1+(y-x)(\lambda_s+y\lambda_v).
$$
Use the formal coordinate
$$
 R(s,v)=-\int_0^v \frac{n(s,t)}{2m_g(s,t)}\,dt,\qquad v=V(s,R).
$$
In these coordinates $D_x=\partial_s+b\partial_R,\ D_y=\partial_s+(b+1)\partial_R$, and $b(s,0)=0$. Thus $x=V_s+b V_R,\ y=V_s+(b+1)V_R$. Evaluate $[D_x,D_y]v$ in both coordinates and cancel $V_R=y-x$ to find
$$
 b_R=-D-2\lambda_s-(x+y)(B_1+\lambda_v),\qquad
 y_s+b y_R=F(x,y).                                       \tag{6}
$$
Metric coefficients on the right are composed with $V$. Along the seam $D=\lambda_s=0,\ B_1+\lambda_v=0$, so $b=O(R^2)$, and $F(0,y)=-k$ there for all $y$.

Every coefficient $V_d=\partial_R^d V|_0$ is polynomial in $a$. At station zero, $aR(0,v)=aU_0(v)+U_1(v)$ by the chosen initial data, with $U_0=O(v^2),\ U_1(0)=0,\ U_1'(0)=-1/2$. Formal inversion proves the assertion there, with only a constant denominator. On the interval $V_1=-2(a+z)$ and $V_0=0$. If $V_1,\dots,V_d$ are known, the first equation of (6) gives the derivatives of $b$ through order $d$ using only this data. In the order-$d$ equation for $y$ the only occurrence of $V_{d+1}$ is $V_{d+1}'$: $b=O(R^2)$ in the transport and in $x$, and $F_y(0,y)=0$ along the seam. Consequently $V_{d+1}'$ is polynomial in $a$, since composition at $V=0$ involves only finitely many products with metric coefficients independent of $a$. Integration in $s$ proves the claim.

By previous periodicity, the derivatives of $R$ through order $j$ agree at $0,L$ in station, and the difference at order $j+1$ is $-(n_{[j]}(L)-n_{[j]}(0))/2$. Differentiating $R(s,V(s,R))=R$ gives
$$
 V_{j+1}(L)-V_{j+1}(0)=\tfrac12(-2)^{j+2}R_j(a).
$$
In particular (5) is a polynomial. All the divisions in the construction were used only for $a>\max|z|$; polynomiality on this interval suffices.

**The degree from the regular limit.** In the original coordinates $H=(1/a)/(1+z/a)$, and the successive equations (4) are smooth at $1/a=0$. Their limits are exactly the reference jets by uniqueness of each initial-value problem. Thus $n_{[j]}(L)-n_{[j]}(0)=O(1/a)$ and $\deg R_j\le j+1$. The first term of (5) has the same degree bound. The $j+2$ moments of $p_j$ against $k,kz,\ldots,kz^{j+1}$ can therefore cancel **all** coefficients by the binomial formula. The Gram matrix is positive definite as above. With this fixed choice the new $n_{[j]}$ is periodic, including all station derivatives by (4). This proves the induction, starting at $j=1$ with the already derived three moments. The selected second-form jets are jointly smooth on every indicated compact parameter interval. All metric and reference choices are independent of the parameter.

## From formal data to one fixed annular metric

Use the selected $p_j$ to choose the successive pure transverse terms of one reference as above. The smooth Borel extension theorem along the compact circle now gives a single smooth height $h(s,v)$ realizing all the selected Taylor coefficients at once in $\gamma+vN+hB$. Equivalently, one may sum the Taylor monomials multiplied by cutoffs equal to one near zero and supported in successively smaller widths, choosing each new width so its norm through one order below its degree is as small as desired. This construction has the prescribed jets with no convergence assumption on the original Taylor series. The reference is embedded on a uniform positive collar and $K<0$ there, after shrinking by compactness.

Choose smooth Borel extensions of the periodic comparison second forms on the compact parameter interval times the circle with the same shrinking cutoff construction, using mixed derivatives in the cutoff bounds. All three residuals are flat along the seam uniformly in station and parameter, also after each fixed number of derivatives. In what follows use a new radial variable $r$, unrelated to the formal coordinate $R$.

## A nonzero return coefficient

Return to the coefficients of the polynomial $P$ (not the indexed reference sequence), and retain $k,z,H,P,p_0,p_1,p_2,p_3,L$ from the preceding construction, with $L$ the station period, $H_0=H(0)\ne0$. Let $l,m,n$ denote the actual coefficients of a smooth Borel extension of one comparison's second-form jets in the Fermi coordinates $g=dv^2+A^2ds^2$. Write $m_g=A\sqrt{-K}$. For actual forms the near and far slopes of the two null lines are
$$
 x=-l/(m+m_g),\qquad y=-(m+m_g)/n .
$$
For the approximate forms couple their two slopes by these very formulas. Pointwise discrepancies in Gauss and Codazzi are flat, so the slopes so defined satisfy the associated first-order equations up to smooth flat residuals. At zero $x=0,\ y=-2/H$ and both denominators stay away from zero after reducing the width.

Write $x_*=w_1v+w_2v^2+O(v^3)$ for the prescribed near slope. Since $m_g(0)=1,\ (m_g)_v(0)=k,\ l_v=-kH,\ m_v=H'+k$, the second-order formulas for $l$ give
$$
 w_1=kH/2=-H'/H,\qquad
 4w_2=-H''-2k'-(4k^2+1)H+kP-kHH'.
$$
The linear variation of $v'=x_*(s,v)$ at zero is $h=H_0/H>0$, with $h(0)=h(L)=1$. The coefficient of $v(0)^2$ in the time-$L$ map is $\kappa_2=\int_0^L w_2 h\,ds$, by variation of constants. All these quantities concern the prescribed approximate slopes. They involve only the low seam jets. Integration by parts gives
$$
 4\kappa_2/H_0=\int[-(3k^2+1)+kP/H+k^2H^2/4]\,ds .
$$
In the term $kP/H$, write $P=p_0+p_1H+p_2H^2+p_3H^3$. Its four contributions integrate as follows. The first has integral $\int(3k^2+1)/6$ by the two $p_0$ moments. The second is $\int(5k^2+1)/2$ by periodicity of $p_2$. For the remaining two use $kp_2=-2p_3'-k'/2$ and $H'=-kH^2/2$; their sum integrates to $-\int k^2H^2/4$. Consequently $\kappa_2=-LH_0/12$.

Make a periodic coordinate $r=v/h+\beta(s)(v/h)^2$, choosing $\beta'=c-w_2h$ and $c=\kappa_2/L=-H_0/12$. This has a periodic solution, and $r_v>0$ near the seam. In these coordinates $A_*=(\partial_s+x_*\partial_v)r=cr^2+O(r^3)$ with all station derivatives. For the far slope, $B_*=(\partial_s+y_*\partial_v)r$ is uniformly separated from zero. In particular every sufficiently small nonzero level $r$ is noncharacteristic for the approximate data.

## The exact two equations

Set $W=AA_v,\ D=A_s/A,\ B=A_v/A,\ \lambda_s=\partial_s\log\sqrt{-K}/2,\ \lambda_v=\partial_v\log\sqrt{-K}/2$. The projectively modified connection
$\bar\nabla_V U=\nabla_VU+\lambda(V)U+\lambda(U)V$
gives the exact slope equations
$$
 (\partial_s+x\partial_v)y=F(x,y),\qquad
 (\partial_s+y\partial_v)x=F(y,x),\quad
 F(x,y)=W+yD+y(x+y)B+(y-x)(\lambda_s+y\lambda_v).
$$
Indeed $\bar\nabla_{\partial_s+x\partial_v}(\partial_s+y\partial_v)$ is a multiple of $\partial_s+y\partial_v$, and likewise with $x,y$ exchanged, precisely when the two Codazzi equations hold for the Gauss-normalized null lines. This follows by inserting $S V=\pm\sqrt{-K}\,jV$ on the two lines into Codazzi, where $j$ is the oriented quarter turn in the metric. More explicitly put $X=\partial_s+x\partial_v,\ Y=\partial_s+y\partial_v,\ d=\sqrt{-K}$. Choose the signs $SX=d\,jX,\ SY=-d\,jY$ (or reverse both). As $\nabla j=0$, comparison in $jX,jY$ gives that the $X$ component of $\nabla_XY$ in $X,Y$ is $-Y(d)/(2d)$, and the $Y$ component of $\nabla_YX$ is $-X(d)/(2d)$. These two scalar conditions are equivalent to Codazzi. Computing the $v$ component minus $y$ times the $s$ component of the modified connection gives the displayed formula. Conversely the two distinct lines and the consistent choice of signs recover the full self-adjoint $S$ with $\det S=K$; the slope equations imply Codazzi. Along the seam $(W,D,B,\lambda_s,\lambda_v)=(-k,0,-k,0,k)$. In particular $F(0,y)=-k$ for all $y$, and $F_y(0,y)=0$.

Use $s,r$ for the independent variables while continuing to use $x,y$ for the original slopes measured against $v$; thus $F$ is simply evaluated at $v(s,r)$. Put $a=r_s+r_vx,\ b=r_s+r_v y$, with $r_s$ denoting its derivative at fixed original $v$. The exact equations are $y_s+a y_r=F(x,y)$, $x_s+b x_r=F(y,x)$, with $s$ now differentiated at fixed $r$. Denote the smooth flat residuals of the prescribed slopes by $\mathcal E_1,\mathcal E_2$. For $r>0$ set $\eta=y-y_*,\ \chi=(x-x_*)/r$. Direct subtraction gives
$$
 \begin{split}
 \eta_r+a^{-1}\eta_s&=a^{-1}\{F(x,y)-F(x_*,y_*)-r_v r\chi\,y_{*,r}-\mathcal E_1\},\\
 \chi_r+b^{-1}\chi_s&=(rb)^{-1}\{F(y,x)-F(y_*,x_*)-r_v\eta\,x_{*,r}-\mathcal E_2\}-\chi/r .
 \end{split}
$$
The same argument on $\rho=-r>0$ reverses the signs of the radial coefficients and leaves the estimates below unchanged.

## Uniform solution starting on progressively smaller circles

Here are details of the singular initial-value estimate. The spatial derivatives in all norms are taken in the one periodic station $s$. Fix integer $m\ge3$ and let $E=\|(\eta,\chi)\|_{H^m(S^1)}$. On $0<r\le r_*$ assume the bootstrap $E\le r^4$, initially satisfied on the starting circle where $E=0$. All constants below are uniform in its radius $\delta$. The one-dimensional Sobolev product estimate gives, with constants depending on the data and $m$,
$$
 \|a^{-1}-(cr^2)^{-1}\|_{H^m}\le C_m/r,\qquad
 \|b^{-1}\|_{H^m}\le C_m .
$$
For the first inequality use $a/r^2=c+O_{H^m}(r)+r_v\chi/r$, smooth inversion near the nonzero constant $c$, and $E\le r^4$. The coefficient $(cr^2)^{-1}$ is exactly independent of $s$.

In the fast numerator use the mean-value formula in the two slope arguments. The coefficient of $\chi$ is $O_{H^m}(r)$. The coefficient of $\eta$ is also $O_{H^m}(r)$: $F_y(0,y)=0$ identically on the seam for every $y$, so $F_y(s,v,x,y)$ factors locally as $v G_1+xG_2$, with smooth bounded $G_i$. Here $v=O_{H^m}(r)$ and $x_*=O_{H^m}(r)$, $x-x_*=r\chi$. The smooth previous profiles and their radial derivatives are bounded. In the other numerator both coefficients are bounded in $H^m$. Flatness of $\mathcal E_i$ survives multiplication by any fixed inverse power of $r$. Hence the $H^m$ norm of the two right sides is bounded by $C_m E/r+C_{m,N}r^N$ for every integer $N$.

The transport terms give the same energy coefficient. In the fast equation the spatially constant leading speed integrates to zero on the circle and commutes with every station derivative. For the rest, integration by parts of the top transport term costs the supremum of the speed derivative. The commutator costs at most a constant times the $H^m$-norm of the nonconstant speed times $E$ in the norm inequality: expand the derivative of the product and use the one-dimensional Sobolev embedding for the lower factor. The slow speed is already bounded in $H^m$. This proves
$$
 E'(r)\le C_m E(r)/r+C_{m,N}r^N .
$$
For every $\delta>0$ the equations on $r\ge\delta$ have a classical local solution from zero errors at $r=\delta$ by the ordinary quasilinear symmetric-hyperbolic theorem; the two speeds are real and the principal matrix is diagonal. Taking $N+1>C_m+5$ in the inequality yields
$E(r)\le C_{m,N}r^{N+1}/(N+1-C_m)$, with no lower-endpoint term. A sufficiently small $r_*>0$, independent of $\delta$, strictly improves the bootstrap. Positivity of the denominators and the $C^1$ bounds permit continuation up to $r_*$. After fixing $r_*$ from one such $N$, the same inequality, with the now-established bootstrap, gives arbitrarily high powers of $r$ with constants depending on each power.

For $m=3$, compactness on every $[r_1,r_*]$, $r_1>0$, follows from the $H^3$ bound and the equations for radial derivatives in $H^2$. A diagonal subsequence as $\delta\downarrow0$ gives a solution; strong convergence in $H^2$ suffices for the nonlinear terms. It is flat at zero in $H^2$. Any two such solutions with the preceding $H^3$ bounds and all-power decay agree: their difference satisfies the $L^2$ or $H^1$ inequality with right side $C E_{\rm diff}/r$ and no forcing. When subtracting the speeds, $|a_1^{-1}-a_2^{-1}|\le C r^{-3}|\chi_1-\chi_2|$ multiplies a rapidly vanishing $\eta_{2,s}$; for the fast right side the same speed difference multiplies a flat residual or an $O(r)(|\chi_2|+|\eta_2|)$ quantity. Slow speeds are covered directly. Starting the comparison at $r_1$ and sending $r_1$ to zero proves uniqueness. Higher $m$ gives the same solution on a possibly smaller collar by this uniqueness, with all-power decay of its higher station derivatives there. Regularity propagates on every remaining compact interval with $r>0$ by smooth hyperbolic regularity. Radial differentiation of the equations then gives flatness of all mixed derivatives as well, since each fixed differentiation costs at most finitely many inverse powers of $r$. This permits gluing the two radial sides smoothly. Alternatively the $m=3$ construction already suffices for a $C^2$ immersion.

The exact slopes define a periodic second form with the required seam data. Integrate Gauss–Weingarten in $v$ from the prescribed station-periodic real frame $(T,N,B)$. The station defect obeys the homogeneous equation since the curvature compatibility is now exact, and vanishes at zero. Position integration similarly has zero torsion defect and closes exactly because $\gamma$ is itself closed. This supplies one isometric immersion for each prescribed branch on both sides, all for the same actual metric. The seam embedding and transversality give a smaller common positive strip where all are embeddings.

## Uniform width and parameter continuity

To spell out the uniformity in the last statement, take a closed interval $I=[a_1,a_2]$ with $\max |z|<a_1<a_2$. Both $|c|=1/(12a)$ and the absolute far radial speed at zero $2a$ are bounded away from zero. All approximate data and both radial coordinate changes are smooth on compact parameter products with uniformly nonsingular coordinate derivatives at zero. Thus the $m=3$ construction gives the same $r_*$ for every $a$, and each higher $m$ gives a common smaller radius. For any sequence $a_i\to a$, compactness on subcollars and the uniform all-power bounds at zero give subsequential convergence to the unique solution for $a$ in any fixed finite differentiability norm on such a smaller collar (use sufficiently many more station derivatives for the radial differentiations). Uniqueness implies convergence of the sequence. On the remaining compact pieces the system is regular, with denominators away from zero by the original bootstrap. Ordinary continuous dependence, iterated on a finite cover of those pieces for the limiting solution at each fixed $a$, gives convergence there in each fixed norm as well.

For the regular evolution used here one can use the elementary diagonal-system argument (cf. M. E. Taylor, *Partial Differential Equations III: Nonlinear Equations*, 2nd ed., 2011, Ch. 16). On a compact radial interval away from zero and a compact subset of allowed unknowns, freeze the two speeds and sources at the previous iterate. Solve each scalar transport by its periodic flow. Differentiating in station up to $m\ge3$ and integrating by parts as above bounds the next $H^m$ norm on a short common interval by twice the starting bound plus one, and the time derivatives in $H^{m-1}$ keep the range in the allowed set. The difference estimate in $L^2$ costs a constant times interval length times the previous difference, using the uniform first derivative bound; take this below one half. Interpolation and weak compactness give a solution. The differentiated equations and the product estimate bound growth in any higher norm linearly in that norm while the first derivatives and range stay controlled. This proves the continuation and smooth-data dependence statements used above, by the same difference argument with a higher uniform norm for interpolation.

Return to the original $v$ on a common compact collar of positive width and integrate the frame and position equations. Their parameter dependence in every finite norm follows from ordinary differential equations. Uniform local injectivity follows from transversality and compactness in $(s,a)$: on small coordinate neighborhoods the projection onto the tangent plane at the center has derivative uniformly close to an invertible constant matrix. Parameters separated along the circle have separated images on the core, uniformly by compactness. This proves embedding on a single narrower collar. Its common metric is the reference metric restricted to that collar. No rigid motion relating two parametrized embeddings could change the normal curvatures while fixing a nonplanar curve pointwise. Rescale $I$ affinely to $[0,1]$. The pinned curve has empty interior, and the two boundary circles still require genuine continuations to form a closed surface.
