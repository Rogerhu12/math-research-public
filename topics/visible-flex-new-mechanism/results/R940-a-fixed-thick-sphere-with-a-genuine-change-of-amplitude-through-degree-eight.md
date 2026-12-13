# A fixed thick sphere with a genuine change of amplitude through degree eight

**Proved.** There is a smooth rotational metric $g$ with an embedded reference sphere and a polynomial of smooth material maps $X(e)=\sum_{j=0}^8 e^j X_j$ respecting the three coordinate mirrors, with
$$
 X(e)^*g_{\rm Eucl}=g+O(e^9),\qquad
 D(X(e))<4.54,\qquad \operatorname{reach}(X(e))>.56
$$
for all sufficiently small $|e|$. The metric estimate holds uniformly relative to the **same** $g$, including the poles. In the normal angle $\eta$ of the waist oval its speed satisfies
$$
             W(e,\eta)=1+e\cos 2\eta+C e^2\cos4\eta+O(e^3),
             \qquad 5.65<C<5.66.
$$
Between $-e$ and $e$ the half-length of an axial marked chord changes by $2|e|/3+O(|e|^3)$ in absolute value. The large positive fourth coefficient is obtained here on the zero set of the first **three** nonlinear compatibility equations, including the seventh-order one. There is no claim that evaluating this polynomial at a particular large amplitude works, or that the next order is compatible.

## Profile and equations

We use the physical variables, coefficient convention, polynomial end solve, and matching rule (1)–(5) of the [sixth-order construction](./R940-a-sixth-order-change-of-signed-waist-amplitude-on-one-thick-smooth-closed-sphere.md). We give the details of the new parameter solve and its behavior under smoothing. Before dilation take the signed square roots of the three finite profile coefficients and their phases to be
$$
                  (a,.215),\qquad (1.85,.63),\qquad (-1,\tau).
$$
The two unknowns $s=(a,\tau)$ will lie in the closed maximum-norm box of radius $10^{-49}$ about the following exact terminating decimals, also given in the script.

```
-1.5736262926612542091845398252363540809296424669987195310722753233348984832
0.8621514618529446676542985452846196295648844333480596204998113051759607808
```

For signed rate $h$ and phase $t$ the physical coefficient is $B=b^2h|h|$ and the length $t/(b|h|)$. Solve $f'=p$, $p'=Bf$, $z'=f^{-2}$ from $f=1,p=z=0$, and $F''=4BF$ from $F=1,F'=0$. At the terminal station $x_d$ choose $q=-F'(x_d)/(2F(x_d))$ and continue with $B=q^2$. This solves the linear mode-two end condition. Here $B$ denotes the radial coefficient, unrelated to the script's short output name B for a cubic test.

Let $\Delta_{d1}$ denote the position-independent matching mismatch of the normal derivative equations, namely the mismatch of $V_{d1}+qU_{d1}$ in the exponential convention of that construction. Fix $U_{11}(0)=-1/2$ and $U_{d1}(0)=0$ for higher odd degrees. By its scaling identity the cubic mismatch is $b^3(c_0+c_1 b^2)$. With $A=\Delta_{31}(1)$, $B_* =8\Delta_{31}(1/2)$ set
$$
                b=\sqrt{1-3A/(4(A-B_*))}.
$$
At this dilation our two remaining rows are
$$
                         G(s)=(\Delta_{51},\Delta_{71}).
$$
For smooth evaluation also off the zero set, continue the finite-side recursion with the prescribed waist data in the resonant mode, and match its $U$ on the pole side, allowing its mismatch of $V+qU$. For each nonresonant positive mode match both entries by solving for the free waist datum. Set the waist mean to zero, computing the regular mean on the end separately. This defines the rows without any assertion that the lower-degree fields match off the zero set. At a common zero they really do match. Induct on degree, using the closed-waist turning argument of the sixth-order construction for the mean after matching the positive modes at each even degree. The mean propagated back from the pole has automatic reflection condition, and the integrated closed tangent forces its initial value to vanish.

## Simultaneous crossing

The [integer interval script](../scripts/r940_eighth_order_fixed_amplitude_jet.js), run with Node without arguments or packages, gives on this box
$$
 \begin{gathered}
 .043<A<.044,\qquad -.035<B_*<-.034,\qquad .763<b<.764,\qquad
 .814<q<.815,\\
 1.282<F(x_d)<1.283,\qquad 5.656<C<5.657,\qquad
          |\mathcal D_{2j}|>.048\quad (2\le j\le8),\\
  \|G(s_0)\|_\infty<10^{-54},\qquad
 DG(s)\in
 \begin{pmatrix}
 (-1.243,-1.242)&(.556,.557)\\
 (33.533,33.534)&(-7.635,-7.634)
 \end{pmatrix}.
 \end{gathered}
$$
Here $s_0$ is the center and $C=1-2U_{22}(0)$ after converting to normal angle. Take $J$ to have first row $(-1.243,.556)$ and second row $(33.534,-7.634)$. Its determinant has absolute value greater than 9 and $\|J^{-1}\|_\infty<4$. Thus $s\mapsto s-J^{-1}G(s)$ is Lipschitz with constant at most $.008$ and its displacement at the center is below $4\cdot10^{-54}$. It maps the closed box into its interior and has a fixed point. This proves simultaneous vanishing, with a strict margin.

### Interval details

The step counts are $2,4,6$, with Taylor division order $m=74$ and integer rounding unit $10^{-114}$. Unlike an independent displacement of each scalar in the box, **one full parameter derivative** accompanies each interval in the two derivative runs. This is necessary to bound the Jacobian despite cancellation of the values. For clarity the finite steps use the following enclosure rule.

* Each input is on the fixed step interval $0\le u\le1$ with the physical step length included in the equations. The first $m$ entries are coefficients through degree $m-1$. The last bounds the quotient of the remaining function by $u^m$. All coefficients carry value and derivative. Formal products retain the first $m$ coefficients by convolution. For the last entry sum absolute products over every index pair with sum at least $m$, including the last entries, with the derivative bounded by the product rule. This uses $u\le1$. On the infinite end all series are finite polynomials in $y^2$ with the extra factor of $y^{-2}$ when marked by a shift. The polynomial end rule of the sixth-order proof gives the vanishing resonant numerator identically, including under parameter differentiation.
* For a step system $\dot X=J_1Y+r A_1,\ \dot Y=K_1X+r A_2$ take $P,Q$ to bound the degree-$m$ terms from ordinary formal integration plus the integrated forcing remainders, with factor $1/(m+1)$ on those remainders. Interpret an absolute bound as a pair of nonnegative bounds for a function and its derivative. Pair multiplication is $(a,a')(b,b')=(ab,ab'+a'b)$. Put $u_1=|J_1|/m$, $u_2=|K_1|/m$ in this paired sense. The bounds for the divided remainders are
$$
       (P+u_1Q)/(1-u_1u_2),\qquad (Q+u_2P)/(1-u_1u_2).
$$
Indeed integration of the two remainder equations bounds each pair by its own source plus the other pair multiplied by $u_1$ or $u_2$, componentwise. Iteration gives these geometric sums since the scalar product of the value bounds is less than one. Equivalently solve first for both value bounds, then for the derivatives with their extra source terms. The symmetric intervals and quotient rule in the script enclose exactly this majorization.
* In the two-row evaluation a mode $2j$ at degree $d$ with $j>8-d$ cannot feed degree seven at frequency two, since later degrees can lower the index by at most $7-d$. Higher homogeneous denominators are tested separately to make the full degree-eight solve possible.

All integer checks are strict comparisons after clearing powers of ten. The box and its width specify the unrounded input. No floating root finder is needed to reproduce it.

## Thickness and passage to a smooth fixed profile

The block endpoint bounds from the same evaluation are
$$
\begin{array}{c|ccc}
 & f&p&z\\ \hline
1&(.976,.978)&(-.257,-.256)&(.181,.182)\\
2&(1.055,1.056)&(.618,.619)&(.643,.644)\\
3&(1.302,1.303)&(-.209,-.208)&(1.367,1.368).
\end{array}
$$
The final polar height belongs to $(2.268,2.269)$. We check the curvature through the whole profile. On a constant block let $n=f/\sqrt{1+p^2}$ so the principal values are $n$ and $B n^3$. The sign of $n'$ is that of $p(1+p^2-B f^2)$ and the second factor is constant. On the first negative block $f$ decreases from one. On the positive bridge $f$ stays positive and the minimum is attained at $p=0$, with
$$
              .95^2<f_{\min}^2<
                  .978^2-.256^2/(1.85\cdot.764)^2.
$$
Here $n$ is largest at that minimum and $(1.85\cdot.764)^2 f_{\min}^3<1.774$. On the third block the positive sinusoid, with phase length less than one and both endpoints positive, has maximum at most $\sqrt{1.056^2+(.619/.763)^2}<1.34$. On the final positive tail $1+p^2-q^2 f^2<0$ and the minimum of $f$ is positive. Again $n$ reaches its maximum at $p=0$, with $n\le1.303$. These estimates imply absolute principal values strictly below $1.78$ on all four blocks, with both one-sided limits included.

On the finite blocks $f^{-2}+z^2\le .95^{-2}+1.368^2$. On the tail its derivative is $2 f^{-2}(z-p/f)>0$ since $p/f<q<.815<z$. By central symmetry diameter is less than $4.538$. As in the [fourth-order proof](./R940-changing-the-real-waist-amplitude-on-a-fixed-thick-sphere-through-fourth-order.md), the monotone offset-height test gives disjoint embedded normal parallels up to a little beyond $.56$ when the profile is smoothed with the same strict inequalities. In fact offset radius is $(1+\lambda n)/f$, height derivative is the original positive height derivative times $1+\lambda B n^3$, and at fixed height the radius increases with $\lambda$ by the reciprocal of the radial normal component. The pole range expands with $\lambda$.

For smoothing work first in undilated distance. Replace each jump by a common short monotone smooth interpolation flat at both ends. Take the last coefficient to be the squared undilated terminal rate. The linear resonance equation in that rate persists because at zero transition width its derivative in the condition $F'/2+q F=0$ in undilated variables is $F(x_d)>0$. For varying block endpoints use fixed unit intervals for the constant pieces and for the short ramps. Their transfer systems and all their first parameter derivatives converge uniformly in the box to the block transfers and their derivatives, by the integral equations, with the ramp transfers tending to identity. Thus the implicit choice of the final rate is continuous and the finite recursion converges uniformly as well. The cubic dilation rule continues to hold by the scaling identity, and all required higher denominators stay nonzero. The same preconditioned map still takes the box inside itself by strict inclusion at the block limit. This gives an actual smoothed common zero, with $5.65<C<5.66$. Curvatures retain the strict margin since each coefficient interpolation stays between the adjacent values and $f,p$ converge through the ramps. Diameter and the ordered parallel argument retain strict margins too.

For this one smooth profile solve all modes through degree eight. The only resonant frequency is two among those used, so only the odd degrees $1,3,5,7$ require conditions. The smooth pole rule and the flat Gauss–Weingarten integration over the truncated polynomial ring from the linked constructions give smooth material position coefficients on the closed sphere. The induced metric agrees through degree eight. For sufficiently small $|e|$, compact $C^2$ stability of the slightly larger embedded normal tube preserves the diameter and reach bounds. The waist formula and the marked chord follow from inversion of normal angle and $W=h+h''$ for the support function $h$ of the waist oval. This is a signed change of amplitude at fixed principal axes, with no rotation of the material parameter needed.
