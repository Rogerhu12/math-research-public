# Density of physical radial controls on a whole spatial circle

Use a terminal circle and the single physical radial profile of [the bracket reduction](R634-recovering-an-entire-family-of-radial-variations-from-one-physical-profile.md). We prove a sufficient geometric condition for the first variations of the curve produced by smooth compactly supported zero-integral slope controls to be **dense in all smooth marked constant-speed variations** in the $C^\infty$ topology. All closure and tangent constraints are retained. The condition will only be used at analytic terminal curves; the radial profile itself need only have the regularity in that reduction.

Use angular primes. Write
$$
 V=C'/w,\quad j=|V'|,\quad E=V'/j,\quad B=V\times E,\quad
 \tau=E'\cdot B,\qquad l=\tau/j .
$$
The scalar $j$ is invariant and $l$ odd under each mirror. Give the closed mirror sector its smooth quotient coordinate $q=\cos(3\theta)$ on $0\le\theta\le\pi/3$. Consider the plane curve and auxiliary scalar
$$
 \gamma=(z,y)=\left(\frac1j,\frac{l'}j\right),\qquad
 R=-j\left(\frac{j'}{j^3}\right)'-\frac{\tau^2}{j}.                         \tag{1}
$$
Assume that $\gamma$ in the coordinate $q$ is an immersion including the endpoints, with only finitely many transverse double points, all interior, no triple points or endpoint coincidences, and $R$ is different at the two preimages of each double point. These are conditions on a single curve and its finite angular jets.

## An annihilator and auxiliary flat motions

By a fixed spatial dilation and corresponding distance change we can start with $w=1$. A smooth invariant fixed-speed velocity has the unique form
$$
                       Y=H V+(H'/j)E+K B
$$
with $H$ odd and $K$ even under mirrors, both $2\pi/3$ periodic. This follows from $Y'\cdot V=0$. Write a continuous functional on these velocities as $\mathcal D(Y)=\langle a,H\rangle+\langle b,K\rangle$, with distributions of the corresponding symmetries on the circle. Suppose it kills the stated physical controls. It then kills all fields (2) in the bracket reduction, in particular all repeated brackets with constant-slope fields $F_c$ on the outside of any such field.

For small auxiliary signed length $t$ let $\Phi_c^t$ be the flow of $F_c$ from that reduction on pairs $(C,w)$. We record its local geometric construction to justify the use of the brackets. At constant slope $c$ the intrinsic strip is flat. With $Q=\sqrt{j^2-c^2},\ U=(-cE+QB)/j,\ N=U\times V,\ P=U'\cdot N$ the unit angular curvature is $Q/w>0$. From a source angle $s$ follow the straight ruling with initial velocity
$$
                  -U+(P/Q)V .
$$
It is the null direction of the second form on this flat strip. In the plane development of $dr^2+(w-cr)^2d\theta^2$, take the straight ray with the identical initial tangent coordinates. Its hit at $r=t$ and the corresponding spatial point give the new angle $x_t(s)$ and curve. The hit and its inverse angular map are regular for small signed $t$ by transversality. In particular
$$
                  \partial_t x_t(s)|_{0}=P/(wQ).
$$
This construction gives exact isometry. The two initial curve derivatives have the same tangent coordinates. The angular derivative of the spatial ruling is tangent at the source, since $-P+(P/Q)Q=0$, and has the same tangent coordinates as the planar derivative by the frame connection. The two ruled parametrizations therefore have identical metric coefficients for all short line parameters. The normal stays fixed along each ruling. Uniqueness follows also by recovering the rulings from the rank-one second form, or from analytic Cauchy uniqueness. In particular reversing the strip gives the inverse. These facts hold for smooth local ruled data by the explicit parametrization. The curve and its inverse use only finitely many initial jets and a smooth change of angular variable. For an analytic starting curve all formulas are real analytic in $t$ on a common short interval, including the inverse change of angle.

Transport $\mathcal D$ to the new curve by the derivative of the inverse flow at fixed radius, calling it $\mathcal D_t$. For any finite bracket $X$ in (2) of the reduction with polynomial $g$ the function
$$
         \mathcal D_t\big(X(\Phi_c^t(C,w))\big)
$$
is real analytic locally in $t$. This follows from the explicit ruling construction and finite differential expressions, with integration against a distribution of fixed finite order. Its derivatives at zero are the pairings with repeated additional brackets with $F_c$ (differentiate the pullback of a vector field). They vanish. Consequently $\mathcal D_t$ annihilates all those fields at the moved curve, and smooth $g$ follow by approximation. We can use a common real interval for these identities for all bracket orders: the real flow is analytic all along a fixed short interval, each finite expression continues along it and the auxiliary constant slopes can be restricted to a fixed interval about zero with $Q>0$. In particular the zero-slope calculation below holds at the original and every such moved curve. Rescaling a moved radius to one merely rescales length and the fields by nonzero constants.

The singular support of the pair of distributions representing $\mathcal D_t$ is exactly the image under $x_t$ of the original singular support. Indeed the differential and inverse differential on $(H,K)$ are finite-order linear differential operators with smooth coefficients composed with the angular diffeomorphisms between corresponding feet. Their transposes preserve smoothness locally except at the mapped original singularities. Applying both inclusions gives equality. Here singularity means failure to be a smooth density.

## Exact zero-slope identities in two variables

For $c=0$ the ruling solution takes the simple form
$$
 x=s-tl(s),\qquad C_t(x)=C(s)-t(B+lV)(s),\qquad V_t(x)=V(s).
$$
Here $B'=-\tau E$, so $\partial_s(B+lV)=l' V$. The frame $E,B$ and $l$ are unchanged along the ruling and $j_t(x)=j(s)/(1-tl'(s))$. Apply the inverse flow differential to a binormal velocity $G(z-ty)B$ at the new circle, for a polynomial $G$ in reciprocal curvature. Put $D=1-tl'$ and $M(s)=G(z-ty)$. The pulled-back components are
$$
                        H=-t M'/D,\qquad K=M+tl M'/D .
$$
Indeed in the inverse formula $C=C_t+t(B_t+l_t V_t)$ at fixed initial label, the shift of the new label cancels the total variation of $tl_t V_t$ coming from $l_t$. Also $B_t'+l_t V_t'=0$ in the new variable. The tangential component of $\delta B_t$ is $-M'/D$ and the binormal component of $\delta V_t$ is $M'/D$. Thus
$$
      \langle b,M\rangle+t\langle lb-a,M'/D\rangle=0 .
$$
Set $G(x)=x f'(x)-f(x)$ and $d=(z(lb-a))'$. Since $D=(z-ty)/z$, integration by parts yields
$$
 \langle b,(z-ty) f'(z-ty)-f(z-ty)\rangle
       -t\langle d,f'(z-ty)\rangle=0 .
$$
For each degree the powers $(z-ty)^n$ as $t$ ranges over a short interval span all homogeneous polynomials in two variables. Hence for every smooth test $F$ on a neighborhood of $\gamma$ we have
$$
     \langle b,(zF_z+yF_y-F)\circ\gamma\rangle
                   +\langle d,F_y\circ\gamma\rangle=0.                       \tag{2}
$$
Here the products inside the first pairing are evaluated at the two plane coordinates. For the passage to smooth tests, use polynomials with any prescribed finite number of derivatives on a rectangle after smooth cutoff. Such approximation follows for example by Gaussian smoothing followed by Taylor approximation of the resulting entire function on the rectangle.

## What (2) permits at a crossing

The distributions $b,d$ are invariant. Push them down to the coordinate $q$ by pairing with tests of $\cos3\theta$; keep the notation $b,d$ for the pushed distributions in this paragraph. These are distributions on the real line supported on $[-1,1]$. They determine the original invariant distributions since every smooth invariant test factors smoothly through $q$. For instance its cosine coefficients decrease faster than any power, and each fixed derivative of the corresponding Chebyshev polynomials grows at most polynomially on the interval. A smooth function on the closed interval extends smoothly past its endpoints.

On a simple arc of $\gamma$, arbitrary normal derivatives of $F$ with trace zero force the distributional vector
$$
                  (zb,yb+d)=A\,\gamma_q
$$
for a scalar distribution $A$. Tangential tests in (2) give $A'=-b$ with differentiation in $q$, hence $(zA)'=0$. These conclusions also hold across an isolated endpoint by extending the regular arc and keeping all distributions supported on the original side. Consequently on open simple arcs $A$ is a constant divided by $z$, and near both endpoints $A=0$. In the interior all densities are smooth on each such arc. On the original circle the change of coordinate is regular off the mirrors. Since $d=(z(lb-a))'$ we have smoothness of $a,b$ there as well. Near a mirror $b=d=0$, so $za$ is a constant distribution, zero by oddness.

At a transverse double point, a singularity must occur on both branches or on neither. If one branch is smooth across its preimage, the contribution of that branch alone to (2) vanishes in a small neighborhood. Indeed both of its smooth coefficient identities just proved hold on its two punctured subarcs and extend across the point by continuity. Localize plane tests inside the neighborhood to avoid artificial endpoints. Subtracting that branch, the other branch satisfies the simple-arc equations distributionally across its preimage and so is smooth as well. This includes point-supported singularities of any finite order.

## Separating the two feet

All the transverse and endpoint assumptions on the plane immersion persist under small smooth perturbations, with each crossing represented by a unique nearby pair. To see this, exclude a uniform diagonal neighborhood by immersion, use compact separation away from crossing boxes, and use the inverse function theorem in each box.

If a double point supported singularities, they would therefore have to remain a double point at the same two transported feet for every sufficiently short $\Phi_c^t$. This follows from transport of singular support and the paired-branch result at the moved curve. In particular $j_t(x_t(s))$ would have identical derivatives at $t=0$ for the two feet, for every small constant $c$.

Compute with initial $w=1$. The frame gives $P=cj'/(jQ)-\tau$. In the constant-slope evolution $Q_t=-(P'+cP^2/Q)$ at fixed angle at time zero. Hence the derivative along a foot is
$$
 \left.\frac{d}{dt} j_t(x_t(s))\right|_{t=0}
  =-\frac{Q^2(P/Q)'+c P^2}{j}
  =j l'+ c\, R + O(c^2).                                                     \tag{3}
$$
Here the angle change is $P/Q$ and $j^2=Q^2+c^2$. At the two preimages $j,l'$ agree. Their $R$ values differ by assumption, contradicting (3). Thus there are no singularities anywhere.

Finally with smooth densities, the simple-arc identities extend on each preimage across each transverse crossing. The constant $zA$ is globally constant along the parameter interval and zero near its ends. This gives $b=d=0$ everywhere and then $za$ is constant, zero by oddness. The original functional vanishes. Hahn–Banach proves density in the stated smooth topology.

Only the actual terminal control differential is used in this conclusion. The flat flows serve to differentiate annihilator identities. No negative length or intermediate slope reversal is required in the physical profile, and the proof does not provide a bounded inverse or an attained nonlinear zero.
