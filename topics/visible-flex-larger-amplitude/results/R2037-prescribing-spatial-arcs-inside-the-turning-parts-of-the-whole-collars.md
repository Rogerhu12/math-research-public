# R2037 Prescribing spatial arcs inside the turning parts of the whole collars

Complementing the panel control in R2033, one can prescribe a nearby **space curve**, at a fixed small positive transverse distance in a turning part of the R2029 upper collar. The only equality on the curve is its pointwise speed. This controls the entire local immersed germ, including absolute position. Here one must allow the active turn of the belt itself to change. Its opposite rim and collar respond, with their metrics unchanged. All the panel centres, the arms and the product caps can remain untouched.

Use any finite number of disjoint material subintervals strictly inside the active parts of the upper rim, with buffers inside those parts, uniformly over the clock. For example each quarter has a common active interval near $X=d/2$ in its local coordinates. Indeed $B=\arccos(-q^2)/2$ exceeds $|q|cw$ for $|q|\le .67$, using $B\ge\pi/4+q^2/2$ and $c=(1+q^2)^{-1/2}$. For $|q|\le .5$ use $|q|cw\le .5w$, and beyond use $|q|cw\le 1.004/\sqrt{1+.67^2}$. Keep away from the rounding endpoints. Take smooth small perturbations in sufficiently high spatial norms depending continuously on phase.

## Reversible evolution at the initially curved arc

Use the R2025 variables $p=t^2,B=A_y/A$ (now B denotes this metric coefficient). Inside such an arc l stays bounded away from zero near the rim. Put
$$
 h=m/l,\qquad j=1/l,\qquad r=t^2 j .
$$
Then $n=(m^2-t^4)/l$ and the two Codazzi equations give
$$
 h_t=h h_x-r r_x-B h(h^2-r^2),\qquad
 r_t=h r_x-r h_x+2r/t-B r(h^2-r^2).                            \tag{1}
$$
The principal matrix is symmetric. The singular term is dissipative in **backward** evolution. Thus we may solve from a short positive level to zero and recover j by the regular transport equation
$$
 j_t=h j_x-j h_x-B j(h^2-r^2).
$$
Indeed extend data smoothly to a periodic interval, with j strictly of one sign. Standard one-dimensional symmetric hyperbolic energy estimates in an integer $H^s$, $s\ge 4$, have a nonpositive contribution from the singular term in decreasing time, even after all x differentiations. The initial norm at the positive level can be bounded independently of the level for data close to the reference. The remaining terms give a common short lifespan by the usual product estimates. Transport bounds j in $H^{s-1}$, preserving its sign and a positive lower bound on its magnitude. The right sides for h and j now give limits at zero after losing at most two derivatives. Higher norms propagate for smooth inputs, and the corresponding difference estimates give continuous dependence. All these statements are local with bounded propagation speed by the same estimates on shrinking intervals.

For clarity the forward problem for arbitrary smooth $h_0,j_0$ with $|j_0|>0$ is also solvable. Let
$$
 h_*=h_0+t h_0 h_0'+\tfrac12 t^2(2h_0(h_0')^2+h_0^2h_0''),\qquad
 r_*=t^2 j_0 .
$$
Substitution leaves residuals $O(t^2)$ in any fixed spatial norm because $B=O(t^5)$. Start the ordinary system at $\epsilon>0$ with these data there. For the $H^s$ norm E of the error the symmetric energy estimate gives
$$
 E'\le(2/t+C)E+C t^2
$$
as long as $E\le1$. Hence $E=O(t^3)$ uniformly up to a fixed small level. Solutions from two starting levels differ at the larger starting level $\epsilon$ by $O(\epsilon^3)$, with growth thereafter bounded in $H^{s-1}$ by $(t/\epsilon)^2 e^{Ct}$. This gives existence by a Cauchy limit and uniqueness among solutions with the same expansion. Recover j by transport. Any solution smooth in x through the initial edge with continuous spatial derivatives of h and j has the required expansion by the two regular equations after substituting $r=t^2j$. Use this forward construction on the regular interior of each turn. Match R2025 on overlaps lying strictly within linear ramps, away from the zeros. There the regular characteristic solution has the required spatial bounds. To see this, translate both characteristic coordinates by a common parameter and rescale their differences from a fixed diagonal point by $\rho^3$, with v scaled by $\rho^3$. The inverse primitive is analytic on this overlap, so the regular integral iteration, as in the analytic scaling argument of R2029, depends analytically on the translation and $\rho$. The tilted term $\sigma t$ is retained explicitly. Thus at fixed positive scaled difference the x coordinate and both form entries admit the regular limits with all translation derivatives. Recovering the physical t and x by these two parameters is nonsingular at zero since t is a positive multiple of $\rho$ to first order and x on the diagonal has nonzero translation derivative. This gives agreement by uniqueness. Local unchanged data restore the original construction on smaller overlaps.

## Specifying the curve and both frames

Choose $0<t_0$ sufficiently small relative to the buffers. At this level a target $P(x)$ must have $|P_x|=A$. There is no further equality. Since l is nonzero, the near-reference branch of
$$
 P_{xx}=-A A_y F_y+A l N
$$
determines $F_y,N,l$ from the curve. Indeed $F_y,N$ are an oriented orthonormal pair perpendicular to $P_x$, and the magnitude of the second coefficient is strictly positive. Now $m=A\,N\cdot\partial_x F_y$. Extend the new l and m smoothly to the old ones outside a slightly larger interval, staying on the nonzero branch, and solve (1) backwards. Retain the original rim values outside the domain of influence. Forward evolution reconstructs the required Cauchy data. Given the desired pose at one point of P, integrate the rigid frame equations backwards along a transverse line to determine the required rim position and orientation at the foot. The Gauss and Codazzi equations then reproduce the whole prescribed arc.

The actual rim is a geodesic with controls $l,m$ and orthonormal frame $T=F_x,S=F_y,N$. Its equations are
$$
 F_x=T,\qquad T_x=lN,\qquad S_x=mN .
$$
Use two buffer intervals, one before and one after the affected part. In each interval perturbations of l and m furnish all six rigid endpoint directions. The differential consists of rotations about S and T through $F(x)$. If a functional annihilates all these rotations, $a+b\times F$ is a scalar multiple $fN$. Differentiating and taking the product with T gives $0=-f l$, so this vector vanishes identically. Since the curve is nonstraight, $a=b=0$. As in R2033 use the derivative adjoint with a positive interior weight and the inverse function theorem. The first interval sets the required foot pose and the second restores the old outgoing pose. They do not change the Cauchy solution on the target arc, by finite speed and the initial choice of buffers. Multiple prescriptions work in succession. The metric fixes the speed and the construction supplies the absolute pose, with no change of labels.

## Transmission through the real belt

At $t=0$ set $\sigma=-m/l$. For each ruling starting at s the flat continuation to $-2w\le y\le0$ has
$$
 x=s+\sigma(s)y,\qquad F(x,y)=F(s,0)+y(\sigma(s)T(s)+S(s)).
$$
Indeed the s derivative is $(1+y\sigma')T$. By smallness about the constant tilt the scalar factor stays positive. This is a genuine Euclidean material strip. At fixed x the y derivative equals S. The lower rim has longitudinal second coefficient $l/(1-2w\sigma')$, and its transverse sign convention reverses the tilt. The changes stay strictly inside the other active arc, because the ruling map has been left unchanged near the edges. Reapply forward evolution on that rim. All untouched parts including the moving seams agree on open overlaps, and the rigid changes close because both endpoints were restored.

Retain complete slightly smaller collars and blend back on the outer free parts, keeping clear of the arms. Smallness in spatial $C^2$ gives the same closed embedding, thickness and motion tests by R2029. The belt witnesses near the panel centres are unaffected. This result prescribes actual arc data inside the exact network. It does not prescribe two unrelated targets at the opposite ends of the same ruling or solve the remaining two-dimensional fillings.
