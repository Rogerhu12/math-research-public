# Three simultaneous waist-amplitude equations and an eighth-order fixed-metric jet

**Proved.** A smooth thick closed rotation sphere has a smooth eighth-order real-amplitude isometric jet with the three coordinate mirrors. The waist has perimeter $2\pi$ at zero amplitude and lies in negative curvature. For the degree-eight polynomial embeddings at small real amplitude $e$, with waist speed $W$ in normal angle,
$$
 \begin{gathered}
             X(e)^*g_{\rm Eucl}=g+O(e^9),\qquad
             W=1+e\cos(2\eta)+C e^2\cos(4\eta)+O(e^3),\\
             5.60<C<5.71,\qquad
             \operatorname{diam} X(e)<4.553,\qquad
             \operatorname{reach} X(e)>.56 .
 \end{gathered}
$$
The tensor $g$ is the single metric of the zeroth-order sphere. The large second-order coefficient alone does not predict how far this family can be extended. The ninth-order equation, convergence at fixed nonzero amplitude, and the required displacement are not settled here.

The improvement over the [sixth-order construction](R940-a-sixth-order-change-of-signed-waist-amplitude-on-one-thick-smooth-closed-sphere.md) is simultaneous cancellation of three nonlinear compatibility equations with an invertible three-dimensional derivative. The method uses only a complex bound for the values, without interval differentiation through the steps of the shooting calculation.

## Profile and compatibility equations

Use (1)–(5) and the polynomial pole rule of the sixth-order construction. In the coordinate $x$ with $dz/dx=1/f^2$, the radius is $1/f$ and $f''=Bf$, $f(0)=1$, $p(0)=f'(0)=0$. Start with finite constant blocks
$$
   (-1.5b,h),\qquad(1.85b,.63),\qquad(-b,t).
$$
A pair $(a,\tau)$ gives $B=a|a|$ on a length $\tau/|a|$. Use $B=q^2$ from the right end $x_d$ onwards, choosing $q=-F'(x_d)/(2F(x_d))$ with $F''=4BF,\ F(0)=1,\ F'(0)=0$. In particular the linear second mode resonates. The three independent variables are $z_*=(h,t,b)$, with center $c$ specified exactly by the three integers in the [verification script](../scripts/r940_cancel_the_three_waist_amplitude_rows_with_a_complex_disk_bound.js) divided by $10^{80}$. To identify the location,
$$
            c\simeq (.2208527397912602,\ .8639259531487115,\ .7608819496165736).
$$
Compute
$$
             \mathcal F(z_*)=(\Delta_{31},\Delta_{51},\Delta_{71})
$$
using the exponential coefficient convention of that construction. To define this map also off its zero set, keep the same initial data at the waist for every order. In the mean use initial value zero. At frequency two use initial $U_{11}=-1/2$ and $U_{d1}=0$ for $d>1$. When entering the end from the left, adjust the free pole coefficient to match $U$ even if $V$ does not match at the current order. At positive frequencies $l=2j\ge4$ use the nonzero denominator $\mathcal D_l=Y'(x_d)/l+qY(x_d)$ to achieve both matches. Here $Y''=l^2BY$ with the same unit Neumann data. This procedure defines each higher source separately in the two regions. A zero of the vector of mismatches is sufficient in the actual problem, since the mean then agrees at every previous order by the turning argument. The polynomial pole rule continues to apply to the separately constructed pole solution even at an intermediate unmatched order.

All quantities extend holomorphically to a neighborhood of the closed polydisk of radius $R=10^{-7}$ about $c$. In this extension the signs of the block rates are fixed in the duration and curvature formulas. The real Fourier equations are extended by complex arithmetic in their coefficients, with $U_{d,-j}=U_{dj}, V_{d,-j}=-V_{dj}$. No conjugation of parameters occurs. The finite-block transfers and integrals are holomorphic by the linear equations at each order after rescaling each block to a fixed interval. The pole rule is polynomial arithmetic and division by nonzero scalar denominators, with the free-power locations fixed independently of parameters. The nonvanishing checks below justify this continuation on the stated polydisk.

## Three-dimensional zero

The script uses Node without dependencies. The relevant checks are
$$
 \begin{aligned}
       \|\mathcal F(c)\|_\infty &< 10^{-47},\\
       \sup_{\|z_*-c\|_\infty\le R}\|\mathcal F(z_*)\|_\infty &<10^{21},\\
       \max_{ij}|(K D\mathcal F(c)-I)_{ij}|&<10^{-5},
 \end{aligned}                                                             \tag{1}
$$
where
$$
 K=10^{-9}
  \begin{pmatrix}
   -120078360&-64312943&-4824583\\
   8921987711&3489762233&124425373\\
   38923167716&12522333428&827435198
  \end{pmatrix}.
$$
Its maximum row sum of absolute values is below $53$. For the derivative check, put $s=10^{-26}$. Evaluate the three centered differences at $c\pm s e_i$. By the second bound, Cauchy's inequality gives a truncation error on each entry of at most
$$
                 \frac{10^{21}}R\frac{(s/R)^2}{1-(s/R)^2}
                               <2\cdot10^{-10}.
$$
The third check includes this enlargement before multiplication by $K$. In particular $K$ and $D\mathcal F(c)$ are invertible.

On the real cube with center $c$ and radius $\epsilon=10^{-43}$, use the complex one-variable disks along each real direction of maximum norm one. The error after the linear term is bounded in maximum norm by
$$
              10^{21}\frac{(\epsilon/R)^2}{1-\epsilon/R}<2\cdot10^{-51}.
$$
The map $z_*\mapsto z_*-K\mathcal F(z_*)$ therefore takes that cube strictly into its interior, at distance from $c$ at most
$$
                   53(10^{-47}+2\cdot10^{-51})+3\cdot10^{-5}\epsilon
                                     < .006\epsilon.
$$
The fixed point theorem gives a zero. Its derivative remains invertible there. Indeed for the power series in three variables the coefficient of each monomial of total degree $j$ is bounded by $10^{21}/R^j$. Summing all terms of degree at least two in the differentiated series gives the maximum absolute row sum bound
$$
       \frac{10^{21}}R \sum_{j\ge2} j{j+2\choose2}
                          (\epsilon/R)^{j-1} < 2\cdot 10^{-7}
$$
for $D\mathcal F(z_*)-D\mathcal F(c)$. This also gives uniqueness of the zero in the cube.

### Complex disk enclosure

The arithmetic units are $10^{-80}$. A pair $[l,h]$ describes the disk with that real diameter. Addition and negation use the corresponding endpoint operations. For multiplication of disks with centers $a,b$ and radii $s,t$, take center $ab$ and radius $|a|t+|b|s+st$ before rounding. This is implemented by using the product of the two absolute maxima for the farther endpoint and reflecting in $ab$ for the other. The reciprocal of a disk disjoint from zero is exactly the disk with reciprocal endpoints in reverse order. Outward rounding that enlarges the real diameter contains the old disk, also for complex values.

The real step variable remains in $[0,1]$ even at complex parameters. Use the same integral remainders and product bounds as in the sixth-order calculation with absolute values of complex numbers. The two-by-two inequality for a divided remainder has positive majorants, so enclosing its inverse scalar denominator by disk arithmetic with symmetric numerator and denominator perturbations is conservative. For the degrees and remainders the script uses $m=66$ at the center, $m=50$ on the full polydisk, and $m=54$ at the six displaced real points. In each case the three phases are divided into $2,4,6$ steps. The degree filter skips angular indices that cannot feed the last required row, as in the sixth-order calculation. The full polydisk computation also checks every positive even nonresonance denominator through degree eight.

### Geometry

For real parameters in that polydisk the enclosures give
$$
 \begin{array}{c|c@{\qquad}c|c}
 q&(.81325,.81329)&F(x_d)&(1.2898,1.2899)\\
 C &(5.6098,5.7062)&z(\infty)&(2.27575,2.27581)\\
 \mathcal D_4&(-.05004,-.04967)&\mathcal D_6&(-4.094,-4.089)\\
 \mathcal D_8&(-170.84,-170.81)&\mathcal D_{10}&(354,355)\\
 \mathcal D_{12}&(2314,2315)&\mathcal D_{14}&(-5772,-5768)\\
 \mathcal D_{16}&(-10224,-10209)&&
 \end{array}
$$
The endpoint triples are enclosed by
$$
  \begin{array}{c|c|c}
       f&p&z\\ \hline
       (.97571,.97572)&(-.25003,-.25001)&(.19671,.19672)\\
       (1.05638,1.05639)&(.62235,.62236)&(.66023,.66024)\\
       (1.30802,1.30804)&(-.20701,-.20700)&(1.38347,1.38349)
  \end{array}
$$
As in the preceding construction the angular curvature is $n=f/\sqrt{1+p^2}$ and the other curvature is $Bn^3$. On the two positive blocks $1+p^2-B f^2<0$, so $n$ is maximized at $p=0$. Its values there are $\sqrt{f^2-p^2/B}$ in $(.958,.961)$ and $(1.28,1.29)$ respectively. On the negative blocks the maximum of $f$ is at most one and $1.337$ respectively by the same block constant, and $n\le f$. It follows that each absolute rate is less than $1.77$. The finite part has $f>.958$, $z<1.384$. On the last block $z-p/f$ decreases to $z(\infty)-q>0$, so the squared norm increases to its axial value at the pole. This gives diameter below $4.552$ at the block limit. The normal layers are embedded and disjoint through signed distance $.56$ and slightly beyond by the monotone offset-height proof of the fourth-order construction, linked in the sixth-order paper.

## Passing to smooth profiles

Use smooth monotone transitions of common positive length at the three jumps in the undilated variable. Transitions are fixed smooth profiles on their own unit intervals, constant to all orders at the ends. At their zero-length limit the transfer through each equals the identity. More explicitly the linear and finite jet equations on each transition have right side multiplied by its length in the rescaled step variable. Solutions on the remaining constant parts depend smoothly on their lengths as well. Thus the finite maps, including the pole rule, depend smoothly on the three variables and the transition length up to zero. One can extend the transfer equations to slightly negative transition lengths for the local implicit function theorem. Choose the terminal positive rate by the linear resonance first. Its derivative in the terminal equation at the zero-length limit is $F(x_d)>0$. The three remaining equations now have the invertible derivative just proved, so they persist simultaneously for all sufficiently small positive lengths. The geometric and nonresonance estimates persist, with the strict slack in the statement.

At degree eight the only possible positive frequencies are $4,8,12,16$. The denominators verified above solve for them. The mean matches by the planar turning condition. The polynomial pole smoothness and integration of the flat connection through this order give the smooth embedding jet. Its polynomial evaluation preserves the strict geometric inequalities for small amplitudes by compactness and the strict reach margin, as in the preceding work.
