# Exact minimization of the change in the old tangent angles at two fixed axis chords

**Proved.** The [double chord inversion](./R940-both-axis-chords-over-an-arbitrary-turning-floor-and-a-continuous-lift-through-prescribed-poses.md) still works in a variable window for the tangent angle, including contact with the window and flat spots at the lower rate. This gives a scalar test for the least uniform change in the old angles when transporting a physical waist to a new curvature floor, retaining *both* measured intercepts.

Use the notation $x,z,q,B$ there and write $D=q+B$. After subtracting $z$ and passing to the increasing coordinate $x$, one must choose a nondecreasing 1-Lipschitz $y$ on $[0,D]$ with $y(0)=0,y(D)=q$. A window for $\alpha$ becomes $l(x)\le y(x)\le u(x)$ by taking the given bounds minus $z(s)$ at the corresponding material station. Require the desired endpoint values to fit their windows and then set both bounds to the desired value at each end. Define
$$
 L(x)=\sup_a\big(l(a)-(a-x)_+\big),\qquad
 U(x)=\inf_a\big(u(a)+(x-a)_+\big).
$$
Every admissible $y$ lies between these two functions, directly from the slope bounds. Both functions are themselves nondecreasing and 1-Lipschitz, since the translated ramps in the formulas have these properties. Consequently $L\le U$ is necessary and sufficient before imposing the chords. Indeed each function then meets the endpoint and window conditions. With continuous window data the two envelopes can be computed by one running maximum or minimum from each side.

Given $L\le U$, write $\Pi_x$ for clipping to $[L(x),U(x)]$. For $0\le c\le q,\ 0\le b\le B$ set
$$
                    y_{c,b}(x)=\Pi_x\big(\max(c,x-b)\big).
$$
These are admissible because maxima and minima preserve the two slope bounds. Every attainable $(X,Y)$ has a unique representative **function** in this family, although its two parameters may be nonunique.

* The two extremes for $Y$ are given by $U,L$, respectively, since cosine is strictly decreasing. They occur at $b=0$ and at $(c,b)=(0,B)$ using $U(x)\le x$ and $L(x)\ge x-B$.
* For a given allowed $Y$, choose $c_*$ so that $\Pi_x(c_*)$ gives $Y$, and choose $b_*$ so that $\Pi_x(x-b_*)$ gives $Y$. These solutions exist by monotonicity and continuity and give well-defined functions even on parameter plateaus. They are the two extremes for $X$. Indeed the difference of the first with an arbitrary competitor has the sign of $c_*-y(x)$ wherever it is nonzero. The difference of the second with that competitor has the sign of $x-b_*-y(x)$ wherever nonzero. These are one-crossing comparisons in opposite directions. Applying the cited comparison to $z+y$ at the common ordinate gives the upper and lower bounds on $X$ respectively.
* For each $0\le c\le c_*$, raise $b$ from zero until reaching the required $Y$. This is possible since at $b=B$ the profile is $\Pi_x(c)$ and its ordinate is at least the desired value. The resulting function at fixed $c$ is unique by pointwise order and strict decrease of cosine. It depends continuously on $c$ in uniform norm, by compactness of $[0,B]$, continuity in both parameters, and uniqueness. The abscissa $X$ along this path is nondecreasing. To see this compare $c_2>c_1$. If $b_2\le b_1$, the new function dominates and equal ordinates force equality. If $b_2>b_1$, the difference of the two unclipped maxima is nonnegative up to $x=c_2+b_1$ and nonpositive thereafter. Clipping preserves these weak signs. The one-crossing comparison gives strict increase of $X$ unless the functions agree.

This proves the representation and uniqueness assertions, including all degeneracies of the window. It also proves uniform continuity of the selected profile along continuous compact parameter families of feasible inputs with fixed $m,M,L_{\rm arc}$, where $L_{\rm arc}$ denotes the quadrant length. Indeed the two window operations are nonexpansive for uniform changes, and every subsequential limit of the two parameters determines the unique selected function at the limiting inputs.

For an old angle $\beta$, use the window $\beta\pm\delta$. Membership is monotone in $\delta$ and is closed by compactness. If the unrestricted pair is feasible, bisection from $[0,\pi/2]$ for an old angle in this same range gives the true minimum among absolutely continuous feasible profiles. For a continuous family of old angles and chord pairs in time, the least constant uniform window is the supremum of the pointwise minima, with a continuous choice of angle functions at that same width. Uniform convergence of angles is the topology here. At contact the derivatives need not even be continuous.

For a regular approximation with no chord error, it suffices to pass the test with the two rate bounds tightened by a positive constant and the two window limits tightened by another positive constant. Use the continuous chosen primitives, smooth their reflected rates at one common small positive width and restore the exact pairs by the two polynomial modes from the cited proof. The changes to the angle and the loss in the rate margins tend uniformly to zero. This gives time continuity in $C^1$ for angles, uniform Lipschitz bounds for their rates and the stated exact pairs. It does not give automatic regular attainment at the least closed width.

## A three-station displacement check in the same coordinates

There is also a lower bound on how much the actual spatial arc must move, in place of its tangent angle. Fix a middle station $s$ and $h>0$ in range on both sides, with $h\max M\le\pi/2$. Set
$$
 C_h=\int_0^h\left[\sin\left(\int_s^{s+a}m\right)
                   +\sin\left(\int_{s-a}^s m\right)\right]da.
$$
For a new arc $\gamma$ its second difference at the three stations projected onto the middle inward normal is at least $C_h$. This follows by integrating the unit tangent against the middle normal and using monotonicity of sine on the permitted increments. In particular, for any old arc $P$ and any rigid comparison of the new arc to the old one, the maximum position error at the three labels is at least
$$
 \frac14\left(C_h-\left|P(s+h)-2P(s)+P(s-h)\right|\right)_+ .
$$
The norm is unchanged by rigid comparison, and the difference of the three-position combinations costs at most four times that maximum error. For constant lower rate $m_0>0$, use $2(1-\cos(m_0 h))/m_0$ for $C_h$. This test applies to actual unit-speed curves using the indicated common stations.
