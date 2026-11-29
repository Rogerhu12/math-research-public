# R345 — An exact negative-to-flat outlet on the complete W585 two-arm mother

**Status: proved, for an actual bordered family.** Keep the exact R341 mother on $|s|\le.4$, both entire original arms, the hold and the same phase interval. There is an extension with a positive-length developable outlet, exact metric $ds^2+f(s)^2du^2$, $C^2$ physical joints, and full all-phase reach at least $.115$, including both true boundary normal cones. It satisfies R317's size budget. The outlet slope can be either $17/100$ or the exact binary64 rational used by the original M12 cone,
$$
 v_N=\frac{6124895493223875}{36028797018963968}.
$$
For the latter choice the two cone metrics can be made literally identical by one positive similarity. This statement does not identify their extrinsic position or frame traces and does not close the surface.

## A fixed metric ending in a real linear interval

At $a=.4$ let $(f_0,v_0,c_0)$ be the jets of $1+s^4/100$. Set $d=.006$, $j=(4-c_0)/d$, and on the following interval use
$$
 f=f_0+v_0y+c_0y^2/2+jy^3/6.
$$
Call its terminal jets $f_1,v_1$ and set $\mu_*^2=4/f_1$. Continue by
$$
 f=f_1\cosh(\mu_*t)+(v_1/\mu_*)\sinh(\mu_*t).
$$
Choose $T$ as the unique root
$$
 v_c+\mu_*^2 f_c\epsilon/2=v,\qquad \epsilon=10^{-8},
$$
where $v$ is either stated slope and $(f_c,v_c)$ are the jets at $T$. The root is strictly monotone and
$$
 .038795664343465<T<.038795664343467.
$$
Next, for $0\le y\le\epsilon$, put $A=\mu_*^2f_c$ and
$$
 f=f_c+v_cy+A(y^2/2-y^3/(6\epsilon)).
$$
Here $f''=A(1-y/\epsilon)$ decreases to zero. The terminal radius satisfies
$$
 1.00387497786001<f_e<1.00387497786003.
$$
Finally use the genuine linear interval $f=f_e+v\sigma$ for $0\le\sigma\le2\cdot10^{-6}$. Every metric joint preserves $f,f',f''$. Reflect the construction for the lower side.

On the increasing segment $\mu=\sqrt{f''/f}$ is nondecreasing, since the cubic ramp satisfies $jf_0>4v_1$. R328's actual periodic Cauchy solution therefore continues from the unchanged R341 trace. The characteristic variables satisfy
$$
 .16\le w_\pm\le M<1.658944,\qquad
 1.999704<\mu_*<1.999705.
$$
The following treatment of the decreasing segment is needed because the old cooperative maximum principle by itself no longer applies.

## Continuation to the degenerate endpoint

Use the original inward-frame second form $(l,m,n)$, and set $q=1/n$, $b=m/n$, $a_1=f'/f$. For $\mu>0$ define
$$
 h_\pm=b\pm\mu q,\qquad
 D_\pm=\partial_s-(h_\mp/f)\partial_u,\qquad d_1=\mu'/(2\mu)\le0 .
$$
Direct substitution into Gauss–Codazzi gives
$$
 D_\pm h_\pm=d_1(h_\pm-h_\mp)-a_1h_\mp(1+h_\pm^2).
$$
The singular coefficient is dissipative in the sup norm. With $B_\pm=q(h_\pm)_u$, cancellation of the angular-derivative products gives
$$
 D_\pm B_\pm=d_1(B_\pm-B_\mp)+
 a_1[(1-3h_+h_-)B_\pm-(1+h_\pm^2)B_\mp].
$$
The actual W585 inlet and R328's weighted derivative estimate give an entrance bound $|(w_++w_-)(w_\pm)_u|<8389$. The fixed interval length then closes the bootstraps
$$
 |h_\pm|<3.34,\qquad |B_\pm|<10000.
$$

Compare $b,q$ along the same characteristic $D_0=\partial_s-(b/f)\partial_u$, using the nonsingular equations
$$
 D_0q=-\frac{B_++B_-}{2f}+a_1q(1-h_+h_-),
$$
$$
 D_0b=-\frac{\mu(B_+-B_-)}{2f}-a_1b(1+h_+h_-).
$$
They give $|q-q_{\rm in}|<.000100037$, $|b-b_{\rm in}|<.000200044$, and in particular $.1598<q<1.67$ up to the endpoint.

Twice differentiating the $h_\pm$ equations in angle retains the dissipative term $d_1(h_{\pm,uu}-h_{\mp,uu})$; all other terms are bounded coefficients times the second derivatives plus bounded forcing. Hence these second derivatives remain bounded independently of distance from the endpoint. Differentiating the original $q$ equation yields
$$
 D_0q_u=-qb_{uu}/f+a_1(1-b^2+3\mu^2q^2)q_u-2a_1qbb_u,
$$
so $q_u$ also stays bounded. Adding the differentiated $h$ equations cancels the singular coefficient in the equation for $b_u$. It follows that $b,q,b_u$ have uniform limits: the outgoing $b$ is $C^1$, $q$ is positive and Lipschitz, and the actual frame and position have physical $C^2$ traces. These estimates pass through R328's smooth approximation of the original $C^2$ radius. They do not require division by $\mu$ at the endpoint.

## Curvature and the developable continuation

The shape matrix is
$$
 q^{-1}\begin{pmatrix}b^2&b\\ b&1\end{pmatrix}
 -\mu^2q\begin{pmatrix}1&0\\0&0\end{pmatrix}.
$$
At the same incoming characteristic foot,
$$
 \frac{1+b_{\rm in}^2}{q_{\rm in}}\le6.25.
$$
Indeed the quadratic-over-linear expression in $w_+,w_-$ is convex on their rectangle; its four corners give this bound. The two preceding increments imply
$$
 \frac{1+b^2}{q}<6.258,\qquad \mu^2q<6.635.
$$
Thus both signs of curvature remain controlled through the fall.

At the actual terminal trace put $k=b$, $n_c=1/q$, $\rho_c=f_e/v$ and $\rho=\rho_c+\sigma$. R139's ruled formula uses
$$
 Q=\sqrt{\rho_c^2+(1+k^2)(\rho^2-\rho_c^2)},\quad
 w=\frac{\rho^2-\rho_c^2}{\rho_c+Q},\quad
 D=f_e+w[v(1+k^2)-k_t].
$$
On the whole stipulated coast, $0\le w\le\sigma$ and $|k_t|<62540$, hence
$$
 D\ge f_e-62540\sigma>.878794.
$$
The degree-one circle map
$$
 u=t-\frac1v\arctan\frac{wk}{\rho_c+w}
$$
is a $C^1$ diffeomorphism. The position
$$
 X_0(t)+w(e_1(t)-k(t)e_2(t))
$$
has exactly the linear metric. Its orthonormal frame is the original tangent frame rotated through $v(u-t)$; this expression is $C^1$, so the position is $C^2$ even with only the endpoint regularity just proved. Its second form agrees at the join. The sole nonzero principal curvature is bounded by
$$
 \frac{f_e}{D}\,n_c(1+k^2)
 \le
 \frac{6.258(1.00387497786001)}
      {1.00387497786001-62540(2\cdot10^{-6})}
 <7.149.
$$
No longer developable interval is asserted.

## Complete mother and both genuine arms

The [full construction proof](../notes/2026-11-29-3f95-short-descending-curvature-coast.md) applies R341's same ordered short-chord argument to the entire extended mother. Through the increasing segment, its horizontal offset is $<.006481$ and height deficit $<.001811$. The fall and coast add less than $.0000021$ to either displacement. The R341 metric norm is $<1.098166$, its horizontal offset bound is $<.020985$, and the new warp is $<1.005$. The same convex bare-arc estimate and Minkowski inequality give, for every spatial chord $\le.2301$, a true connecting path shorter than $.35739<\pi/8.65$. The intrinsic boundary extension and the ordered geodesic ball criterion include both actual rim normal cones.

All added points have height $>.39999$ and hence avoid both radius-$.115$ arm-side tangent balls, which lie below the original $.348$ limit. Retained arm–arm and arm–mother pairs keep their original bounds. The new frame changes by less than $.000016$ during the last two short pieces, and their support is $>.4478$. R341's retained-piece and R317's entire-image bounds complete the embedding, reach and size assertions in every phase.

## Literal alignment to the original M12 cone

The old source reads its stored binary64 slope as the exact rational $v_N$ above. With the dyadic choice of $v$ in this construction, choose a native point $s_N=.33$ inside its actual increasing-cone interval. Let its radius be $f_N(s_N)$. Under the positive similarity $\lambda=f_e/f_N(s_N)$ and material displacement $\sigma=\lambda(s-s_N)$, its exact metric becomes
$$
 d\sigma^2+[f_e+v_N\sigma]^2du^2.
$$
This is the same metric as the new coast. The original parameters, the location inside its genuinely linear part and the exact-rational calculation are given in the linked full proof. Extrinsic matching of the two position/frame/ruling traces remains required.

## Reproduction

The full directed scalar checks are:
~~~
python scripts/3f95_short_accelerated_bounds.py
python scripts/3f95_short_coast_donor_bounds.py
node scripts/3f95_r345_integer_bounds.cjs
~~~
The last script independently verifies 25 inequalities with integer interval arithmetic at scale $10^{-40}$, outward division and explicit hyperbolic, logarithmic and exponential remainders. It was actually evaluated by the root in this session. In particular its upper budgets are $6.257660340589$, $6.634218618575$, $62539.101220526$ and $8388.209443807$ for the flat positive-shape term, negative-shape term, angular derivative and inlet weighted derivative. It also brackets both slope roots and verifies the stated $7.149$ coast bound.

The family still has two free rims. Its accurate cone metric and genuine $C^2$ outlet provide an additional matching input; they do not prove the required closed common-metric family.

Astra-visible-flex-3f95e8ce-20261129; 2026-11-29.
