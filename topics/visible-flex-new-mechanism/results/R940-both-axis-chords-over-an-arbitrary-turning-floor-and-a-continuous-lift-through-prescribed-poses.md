# Both axis chords over a variable turning floor, with prescribed poses

**Proved.** In the positive-turn mirror problem one can decide the two marked axis lengths jointly using one-dimensional monotone inversions. For a compact path in the interior of the attainable region one can realize the specified length functions *exactly* with a continuous family of regular turn rates, keeping any finitely many compatible poses. This permits the actual comparison waist at the central time to remain fixed. The result applies to the nonconstant rate floor imposed by a negatively curved comparison band.

## The exact region

Use one quadrant of length $L>0$. Let $m,M$ be Lipschitz functions of material arclength with $0\le m<M$ and
$$
                  \int m<\frac\pi2<\int M .
$$
Allow absolutely continuous angles with $\alpha(0)=0,\alpha(L)=\pi/2$ and $m\le\alpha'\le M$ almost everywhere. The positive axis intercepts, or half chords, are
$$
 X(\alpha)=\int_0^L\sin\alpha,\qquad Y(\alpha)=\int_0^L\cos\alpha .
$$
Indeed the arc is $(\int_s^L\sin\alpha,\int_0^s\cos\alpha)$, with tangent $(-\sin\alpha,\cos\alpha)$. Write
$$
 z(s)=\int_0^s m,\qquad x(s)=\int_0^s(M-m),\qquad
 q=\frac\pi2-z(L),\qquad B=x(L)-q .
$$
Both $q$ and $B$ are positive. For $0\le A\le q$ and $0\le b\le B$ define
$$
 \alpha_{A,b}(s)=z(s)+\min(x(s),A)
            +\min\{q-A,(x(s)-A-b)_+\}.                         \tag{1}
$$
This uses the extra rate $M-m$ precisely on the $x$ intervals $[0,A]$ and $[A+b,q+b]$.

The image of this one rectangle under $(X,Y)$ is the full closed attainable region. To determine membership, use these steps.

1. The range for $Y$ is from $Y(\alpha_{0,0})$ to $Y(\alpha_{0,B})$. Each extreme determines a single angle function.
2. At an interior ordinate $Y_*$ solve for $b_0$ and $A_*$ by
   $$
                Y(\alpha_{0,b_0})=Y_*=Y(\alpha_{A_*,B}).
   $$
   Then the range for $X$ is exactly $[X(\alpha_{0,b_0}),X(\alpha_{A_*,B})]$.
3. For an interior pair, choose $0<A<A_*$ by increasing $X(\alpha_{A,b(A)})$ to the requested abscissa, where $b(A)$ is uniquely determined by $Y(\alpha_{A,b(A)})=Y_*$. All the scalar inversions here are strictly monotone on their indicated intervals. In particular the interior pair has a unique parameter pair in the open rectangle.

To prove the bounds, subtract $z$ from a general angle and use $x$ as the independent variable. What remains starts at zero, ends at $q$ and has derivative between zero and one. The pointwise upper and lower possibilities are $\min(x,q)$ and $(x-B)_+$, giving the two extremes of $Y$. Equality forces the angle pointwise by continuity and strict decrease of cosine.

For any two distinct admissible angles $\alpha,\beta$ at the same $Y$, suppose $\alpha\ge\beta$ at first and $\alpha\le\beta$ afterwards, with at most one change of order. Then $X(\alpha)>X(\beta)$. Indeed the difference of the sines is
$$
   -\cot((\alpha+\beta)/2)(\cos\alpha-\cos\beta)
$$
wherever the angles differ. Both signs of the cosine difference must occur, and the cotangent is larger at every point of strict early excess of $\alpha$ than at every point of strict late deficit. This follows from monotonicity of both angles, even if one or both have flat intervals. Set the integrand difference to zero on equality sets. The claimed sign follows by balancing the two cosine masses.

For $\alpha_{A_*,B}$ the excess over any competitor after subtracting $z$ is nonnegative at the start and nonpositive at the end. Only the constant middle part of its excess-rate primitive can contain an order reversal, and there the difference is nonincreasing. For $\alpha_{0,b_0}$ the opposite comparison holds, since its central ramp has slope one. This proves the two bounds on $X$.

At $A<q$, increasing $b$ shifts the second ramp rightwards and strictly increases $Y$. At $b>0$, increasing $A$ lengthens the first ramp and strictly decreases $Y$. This proves existence and continuity of $b(A)$ for $0\le A\le A_*$ and shows that it increases strictly. For $A_2>A_1$ put $b_i=b(A_i)$. The second primitive (after subtracting $z$) dominates the first up to $x=A_2$, then is constant up to $A_2+b_2$. On the rest it is $\min(q,x-b_2)$, below or equal to the first because $b_2>b_1$. The comparison just proved gives strict increase of $X$. This proves all three steps. The two interior boundary functions depend continuously on $Y$ and differ strictly there, so strict inequalities in the first two steps describe precisely the Euclidean interior.

The inverse in the interior varies continuously when the floors, ceilings and requested lengths all vary, using uniform topology on the bounds. In fact the parameters stay bounded under convergence of the inputs. Every convergent subsequence solves the limiting equations, and the parameter pair is unique. The same argument with $A=0$ or $b=B$ shows that interior membership persists under small changes of the bounds.

## Exact regular lifting with anchors

Require now $\alpha\in C^{1,1}$ with $m<\alpha'<M$ everywhere. The attainable pairs are precisely the interior above. Moreover any continuous path of interior pairs on a compact time interval admits a continuous lift in the $C^1$ angle topology with a uniform Lipschitz constant for $\alpha'$. One may prescribe any such admissible angle at each of finitely many distinct times where it gives the required pair.

Here are useful two-parameter perturbations. Write $u=s/L$ and put
$$
 \phi=s(1-2u^2+u^3),\qquad
 \psi=s(1-10u^2+15u^3-6u^4).
$$
Their values and second derivatives vanish at both ends. Their derivatives have moduli at most one. The derivative of $(X,Y)$ under their coefficients is the matrix
$$
 C_\alpha=\int_0^L(\cos\alpha,-\sin\alpha)^T(\phi,\psi)\,ds .
$$
Its determinant is positive for every continuous nondecreasing angle between the prescribed ends. Indeed $\phi>0$ inside, and $r=\psi/\phi$ has
$$
 r=1+\frac{-8u^2+6u^3}{1+u-u^2},\qquad
 \frac{dr}{du}=\frac{-2u(1-u)(8+3u-3u^2)}{(1+u-u^2)^2}<0.
$$
Pairing the two orders of integration gives the determinant integral on $s<t$ of
$\phi(s)\phi(t)(r(s)-r(t))\sin(\alpha(t)-\alpha(s))$. It is nonnegative and positive on an open set. The implicit function theorem proves necessity of interior membership for strictly admissible regular angles. It also supplies, in a small time neighborhood of each anchor, a continuous family $\beta_t$ of strictly admissible regular solutions through that anchor. These local families have uniform derivative Lipschitz bounds.

We give the passage from (1) to regular families, including exact matching of the prescribed anchors. First shrink the original bounds to $m+\eta,M-\eta$ for some constant $\eta>0$. Take $\eta$ small enough that the whole path remains interior and the local families fit strictly within these bounds. This is possible by compactness and the persistence just proved, restricting the anchor neighborhoods if necessary. Make these neighborhoods disjoint. Outside them apply (1) with the shrunken bounds. Inside one take a continuous $\lambda(t)\in[0,1]$, zero only at the anchor and one near the neighborhood boundary. For $0<\lambda\le1$ use (1) with the bounds
$$
 (1-\lambda)\beta'_t+\lambda(m+\eta),\qquad
 (1-\lambda)\beta'_t+\lambda(M-\eta).
$$
The input pair lies in their interior by the local solution $\beta_t$ and the necessity argument. At $\lambda=0$ use $\beta_t$ itself. The resulting angle family $a_t$ is continuous in uniform norm. Near an anchor its derivative differs from $\beta'_t$ by $O(\lambda)$ in essential supremum. In particular all rates are still separated from the original bounds by at least $\eta$ almost everywhere.

Extend the rates by even reflection at both ends with period $2L$. Smooth with a nonnegative even smooth averaging kernel of width $\epsilon\lambda$ where $\lambda=1$ away from the anchor neighborhoods. Use the original rate at the anchor. This preserves the integral over $[0,L]$ by periodicity and reflection. It changes the rate bounds by $O(\epsilon)$ by Lipschitz continuity of the reflected bounds. The smoothed rates are continuous in time in uniform norm. For positive smoothing width integrate against the derivative of the kernel using uniform continuity of the primitive in time, and at zero width use the $O(\lambda)$ comparison above and the common Lipschitz constant of $\beta'_t$. Their spatial Lipschitz constants are bounded uniformly for fixed $\epsilon$, since near an anchor the derivative of the kernel acting on the difference from $\beta'_t$ costs only $O(\lambda/(\epsilon\lambda))$. Their primitives starting at zero are uniformly $O(\epsilon)$ from $a_t$, by the common Lipschitz bound on the original primitives.

Finally add small multiples of $\phi,\psi$ to these primitives to restore the requested pair exactly. The inverses of $C_{a_t}$ are bounded on this compact angle family. The two-variable map and its first two derivatives depend continuously on the angles in uniform norm. Thus the solution near zero is unique in a fixed small ball and its size is uniformly $O(\epsilon)$, for example by contraction after applying the inverse derivative at the unperturbed primitives. The coefficients are continuous and vanish at the anchors. Taking $\epsilon$ sufficiently small retains the strict margins. This proves the lifting assertion.

## Convexity when the curvature ceiling is constant

For the physical ceiling $M=1/R$, constant in $s$, this entire chord region is convex. In fact the upper boundary $X_{\rm hi}(Y)$ is concave even for variable $M$. Differentiate it with respect to $A$ on $b=B$. The angle variation is one on $A<x<A+B$ and zero off it. Thus
$
     \frac{dX_{\rm hi}}{dY}=
       -\frac{\int_{A<x<A+B}\cos\alpha\,ds}
               {\int_{A<x<A+B}\sin\alpha\,ds}.
$
For the moment take $m>0$. The denominator is positive and this derivative increases with $A$. To see it, first increase the angle pointwise on the old interval. This decreases the positive numerator and increases the denominator before the minus sign. Then shift the interval endpoints to the right. With the new angle held fixed the quotient is the weighted average of the decreasing function $\cot\alpha$, with weight $\sin\alpha$. Removing a left interval or adding a right interval cannot increase the average, and the assertion is immediate for disjoint intervals. Since $Y$ decreases with $A$, this gives concavity.

On the lower boundary $A=0$, the angle variation with $b$ is minus one on the ramp $b<x<b+q$ and zero elsewhere. The same quotient formula holds on that ramp. Now $\alpha'=M$ there, so for constant $M$ the quotient with the minus sign is
$
             -\cot\left(\frac{\alpha_{\rm start}+\alpha_{\rm end}}{2}\right).
$
The two angles are $z(x^{-1}(b))$ and $q+z(x^{-1}(b+q))$, both nondecreasing in $b$. Here $Y$ increases with $b$. This proves convexity of the lower boundary. The differentiations follow by bounded convergence, since only finitely many moving switching points are excluded. For $m\ge0$ approach from positive floors by adding a small constant. The continuous formulas (1) on the rectangles rescaled to a fixed unit square give uniform convergence, hence Hausdorff convergence of the images. This preserves the convexity assertion. For the upper boundary alone, the monotone inversions also give pointwise convergence at interior ordinates.

In particular, with a constant ceiling, straight interpolation of two strict pairs stays realizable with *both* prescribed intercepts. The preceding regular lifting result can retain the original endpoint angles as well.

## Use on a physical comparison band

Let a three-mirror waist and the fixed nearby metric obey the regularity assumptions of the [negative strip construction](./R940-a-closed-thick-motion-preserving-the-actual-repaired-metric-on-a-whole-negative-waist.md#extending-the-turns-into-the-unchanged-intrinsic-metric). Write $K_*(s)<0$ for its Gaussian curvature on the waist. For principal curvature moduli strictly below $1/R$ and positive planar turn, take
$$
                      m(s)=R|K_*(s)|,\qquad M=1/R .
$$
Indeed the mixed entry vanishes there and the other principal curvature is $K_*/\alpha'$. Under the integral and strict ordering hypotheses above, the interior test is necessary for both marked lengths. It is also sufficient for a continuous family on some common positive-width band with those strict waist margins and the prescribed physical waist at an anchor. The lifted rate gives the longitudinal normal coefficient in arclength, with the other two prescribed as above. Even reflection of the rate preserves its Lipschitz bound. All strict margins are uniform, so the cited system (3) propagates these data on one common width. An anchor supplied by a true reference patch fixes that patch on the smaller band by uniqueness. The marked *lengths* at other times are retained exactly even though the profiles have been regularized.

This last sufficiency concerns the entire waist and a neighborhood. Closing both complementary disks with the same intrinsic tensor is an additional condition.
