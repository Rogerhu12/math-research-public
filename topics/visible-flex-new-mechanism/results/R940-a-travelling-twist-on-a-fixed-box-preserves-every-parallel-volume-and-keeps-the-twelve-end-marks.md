# A travelling twist on a fixed box preserves every parallel volume and keeps the twelve end marks

**Proved.** There is a twisting family of rounded boxes with fixed width, depth, axial length and rounding radius. Throughout the family its enclosed volume, area and integrated sum of principal curvatures are all constant. In fact the volume of the entire parallel body is independent of the pose up to distance $1/.495$ from the core. The two end faces carry the twelve marks in rigid neighborhoods. For the boundary at the chosen rounding radius,
$$
       9.94539<D_0<9.94541,\qquad {\rm reach}\ge1.01,\qquad
       \delta_{\rm mat}>3.020,\qquad \delta_{\rm E}>.0063 .
$$
The two changes occur at the same last pose. No pose has a convex boundary. This avoids the convex intermediate reference and the changing core depth in the [two shortcut and three radius tests](R940-a-four-point-test-on-the-twisted-face-rules-out-one-hundred-ppm-even-without-fixing-the-marks.md).

The shells in this calculation are $C^{1,1}$ with piecewise smooth normal charts. The marks can be transported continuously. We make no assertion of one metric on the whole family.

## 1. Angular wave and tube

Use the notation of the [rounded twisted box](R940-a-rounded-twisted-box-with-true-initial-diameter-and-two-sided-tube.md) with new constants
$$
    H=2.9,\quad a=1.74,\quad k=1.25,\quad b=1.01,\quad B=b+k=2.26,
    \qquad A=.318,\quad c=\pi/(2H),\quad T=A/c .
$$
Rotate the transverse rectangle $|x|\le a,-B\le z\le-b$ at axial coordinate $|y|\le H$ through
$$
                 \theta(y)=-T\sin(cy+t).
$$
Take $t$ from zero to the unique $t_1\in(0,\pi)$ with $-T\cos t_1=T-.01$. Thus the end at $y=H$ moves from angle $-T$ to $T-.01$, and the other has the opposite angles. The absolute angular speed in $y$ can peak in the interior of the box or at the ends. Write $\lambda=\theta'=-A\cos(cy+t)$. The image of the rotated solid box is the core $K_t$. Take the boundary of $K_t+\overline B_b$.

Here is a normal estimate allowing the actual variable rate. Set
$$
                     L=\sqrt{a^2+B^2},\qquad \kappa=.495.
$$
In the transverse coordinates the map undoing the twist is $U(v,y)=Q_{-\theta(y)}v$. Along a straight chord with increments $(p,h)$ in the transverse and axial variables and current transverse coordinate $v$, its second derivative is
$$
        Q_{-\theta}\left(-2\lambda h Jp
                       -(\lambda^2 I+\lambda' J)v h^2\right),
$$
where $J$ is the quarter turn. On a chord between points of the core, $|v|\le L$. Thus the norm is at most
$$
      2|\lambda h|\,|p|+L\sqrt{\lambda^4+(\lambda')^2}\,h^2
                         \le\kappa(|p|^2+h^2).
$$
For the last step it suffices that
$$
   L\sqrt{A^4 q^2+A^2 c^2(1-q)}+A^2 q/\kappa\le\kappa,
                         \qquad q=\cos^2(cy+t).
$$
The left side is convex in $q\in[0,1]$. The sign of the second derivative of the square root follows from $4A^2>c^2$. At the two ends the left side is less than $.49129$ and $.49273$, respectively.

A unit normal $n$ in the outer core cone at $P$ is a transposed derivative of the full unwrapping map applied to a box conormal whose transverse component has norm at most one. Taylor's formula and the box support inequality now give
$$
               n\cdot(Q-P)\le\tfrac12\kappa |Q-P|^2,\qquad Q\in K_t .
$$
Thus the projection and normal-bundle proof for the rounded box applies. In particular the core has unique projection out to distance $1/\kappa$, the rounded boundary is an embedded sphere, and its reach is at least
$$
                            \min(b,1/\kappa-b)=1.01 .
$$
These statements hold at corners too. The same estimates work on continuously scaling $\theta$ to zero.

## 2. The volume coefficients

We use the face, edge and vertex integration of the [parallel volume formula](R940-the-exact-parallel-volume-and-area-cost-of-twisting-the-two-rigid-ends.md). The whole outward distance range is valid by the normal estimate. For $0<d<1/\kappa$ the volume is
$$
                 4Hak+d\,\mathcal A+\tfrac12 d^2\mathcal J
                                              +\tfrac{4\pi}3d^3 .            \tag{1}
$$
The quadratic term in the parallel area integrates to $4\pi$ by the same normal-bundle homotopy to the untwisted rounded box. We check the first two coefficients because $\lambda$ varies along the box.

On a longitudinal face use oriented transverse axes so its points have coordinates $(Q_{\theta(y)}(s,p),y)$ with constant outward offset $p$. Write $f(s)=\sqrt{1+\lambda^2 s^2}$. The area density is $f(s)$. The second derivatives dotted with the outward normal have components
$$
                   0,\quad \lambda/f(s),\quad
                                    (\lambda' s-\lambda^2 p)/f(s).
$$
With metric entries $1,-\lambda p,1+\lambda^2(s^2+p^2)$, the trace of the derivative of the outward normal times the area density is
$$
                         -\frac{\lambda' s+\lambda^2 p}{1+\lambda^2s^2}.
$$
The term in $\lambda'$ integrates to zero. For the top and bottom faces the $s$ intervals are symmetric. The two side faces both have $p=a$ and their intervals are the negatives of one another in oriented frames. The other terms at each $y$ are even functions of $\lambda$.

The longitudinal edges have speeds $\sqrt{1+\lambda^2(a^2+p^2)}$, $p=-b,B$, and their exterior angles have the same cosine $-\lambda^2ap/(f(a)f(p))$ as in the constant-rate calculation. So their contributions to $\mathcal J$ are also even functions of $\lambda$ pointwise. At each of the two axial ends the angle with the axial normal involves the signed ratio $\pm\lambda s/f(s)$. Pair $s$ and $-s$ on a symmetric face or across the two side faces. The two angles sum to $\pi$. Thus the axial edge term is constant separately at each end, and the end face areas are of course constant.

It follows that $\mathcal A$ and $\mathcal J$ consist of constants plus integrals in $y$ of functions of $\lambda^2$ alone. Since $2H=\pi/c$, these integrals are over one full period of $\cos^2(cy+t)$ for every $t$. This proves constancy of (1), and of its first and second derivatives in $d$. At $d=b$ these are the enclosed volume, area and integrated sum of the two outward principal curvatures, respectively. This argument works for other angular rates anti-periodic over $2H$ if the reach and regularity hypotheses hold.

There are strictly saddle regions at every pose. For example on the top face at a point with $\lambda\ne0$ the determinant of the second form is negative by the displayed entries. The outward offset keeps its sign throughout the allowed range.

## 3. Actual diameter at the two ends

At fixed axial coordinates, the largest core chord is attained on corners by separate convexity. If the axial separation is at most $3$, the squared chord is at most $9+4L^2$. For a larger separation $d_y$ the derivative of squared distance as either axial coordinate moves outward with the transverse material points fixed is at least
$$
                            2d_y-2A L^2>0 .
$$
Thus a maximum larger than the short-chord bound is attained at the two ends. For $q=T,T-.01$ the largest transverse difference between their rotated corners has magnitude $2(a\cos q+B\sin q)$. Indeed with depths $Z_1,Z_2\in\{b,B\}$ the greatest square at those depths is
$$
        (2a\cos q+(Z_1+Z_2)\sin q)^2+(Z_1-Z_2)^2\cos^2 q
$$
since $\cos 2q>0$ and the transverse $x$ signs can be chosen to add to the first term. The deeper pair exceeds the mixed pair since
$$
              4a\cos q\sin q+(3B+b)\sin^2 q-k\cos^2 q>0.
$$
This also exceeds the shallower pair. Adding the axial contribution gives a squared core chord above $9+4L^2$. Extension along a diameter adds $2b$ on the rounded shell. Consequently
$$
  D(q)=2b+2\sqrt{H^2+(a\cos q+B\sin q)^2},\qquad
  \begin{cases}
      9.94539<D(T)<9.94541,\\
      9.93271<D(T-.01)<9.93273 .
  \end{cases}
$$
Half the diameter difference exceeds $.0063$.

## 4. The twelve labels

Use the [twelve-mark comparison](R940-twelve-rigid-end-marks-beat-all-reflections-on-a-twisted-shell.md) at these dimensions with normal slopes $.325$ for row I and $.56$ for rows II, III. The cone conditions are strict at **all** times, because $Ab=.32118<.325$ and $Aa=.55332<.56$. In the frame of each end these are the same patches of the rounding of its fixed rectangle. The rotation of that end therefore moves an entire neighborhood of each mark by a rigid motion. The rigid passages to the end plane described in the [cap construction](R940-smooth-rotating-end-caps-with-connected-flat-entrances-and-full-reach.md) persist, by increasing the axial slope toward the plane. Motion of these marks extends to a continuous registration. For example take the normal bundle of the fixed box as a parameter, transform its conormals by the transposed derivative of the unwrapping map and normalize to obtain the offset sphere. In these coordinates the distinguished marks follow disjoint continuous paths, which can be held by local chart identifications on short time intervals.

Here are the values in the notation of the twelve-mark comparison for the symmetric comparison $-T$ to $T$. Each displayed entry is within $.000003$.

| Rows | $C$ | $A_{\rm moment}$ | $F$ | $E$ | $J_{\rm moment}$ | $T_{\rm moment}$ |
| --- | --- | --- | --- | --- | --- | --- |
| I | 4.742076 | 10.318081 | −1.797151 | −2.237845 | 17.924039 | 15.483130 |
| II and III | .582134 | 11.515770 | −3.073463 | .643548 | 17.632384 | 13.569966 |

In both rows the two singular values of the upper block are larger than $|E|$ and its determinant is positive. Use the first set for determinant $+1$ and the second for determinant $-1$. The resulting lower bounds $\sqrt{2(J_{\rm moment}-T_{\rm moment}\mp E)}$ are greater than $3.05899$ and $3.06787$ respectively. All numerical enclosures here follow from $3.14159265358<\pi<3.14159265360$, the alternating sine and cosine series through powers thirteen and fourteen at $0\le q<.59$ with the next terms as remainders, and squaring positive square root bounds of step $10^{-9}$. Changing the last angle from $T$ to $T-.01$ moves each label by at most $.01(L+b)<.03863$. The simultaneous lower bound is therefore greater than $3.020$.

The construction replaces the constant-rate interpolation by one travelling angular wave. It avoids a convex middle pose while retaining genuine rigid neighborhoods at both ends and all parallel volume coefficients. The positive and negative curvature distribution in material coordinates, and the metric on the free walls, are separate requirements.
