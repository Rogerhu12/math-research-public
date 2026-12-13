# An exact fixed-axis hinge at any interior station between two flat plates with a strict saddle transition

**Proved.** Fix $0<c<1$, two finite positive plate lengths, a finite positive half-width $W$ and any small $\eta>0$. Use rectangular material coordinates $(s,x)$ with $|x|\le W$, the first plate ending at $s=0$, the second starting at $s=1+\eta$. There are $\beta_*>0$ and $\epsilon_*>0$ such that for each $0<\epsilon<\epsilon_*$ a single exact metric admits a $C^2$ continuous family of $C^2$ embeddings $F_\beta$, $|\beta|\le\beta_*$, with the following properties.

* The first plate is pointwise fixed, $F_\beta=s e_1+x e_2$. The second plate has exactly the position
$$
            F_\beta=c e_1+x e_2+(s-c)\operatorname{Rot}_{e_2}(-\beta)e_1 .
$$
  In particular its movement is pure rotation around the **fixed line** $c e_1+\mathbb R e_2$. There is no axial drift or additional translation. Initially the two rigid planes coincide.
* On $0<s<1$ the metric has strictly negative curvature. The small part $1\le s\le1+\eta$ belongs to the moving rigid body. Near $s=1$ on that side its exact position is
$$
              c e_1+x e_2+(s-c)\operatorname{Rot}_{e_2}(\epsilon x-\beta)e_1.
                                                                            \tag{1}
$$
* For each fixed $x$, the meridian $0\le s\le1$ has length one throughout. It becomes exactly straight at $\beta=\epsilon x$, with material velocity of its endpoint different from that of its start. The embeddings include **both** signs of the prescribed angle. The hinge can be used as a joint with a single signed angle parameter even while the straight station is outside the chosen window.
* The whole family has reach at least a tenth of its initial diameter, including edges and corners. For $\beta=\beta_*$ the marked and unmarked changes are bounded below by positive constants independent of sufficiently small $\epsilon$.

This is a local joint. Its two sides are free, and no lower bound of three tenths for its fractional displacement is asserted. One can choose the width and plate lengths before choosing the angle interval. The angle interval has fixed positive size as $\epsilon$ decreases. There is no refinement of the metric with the time parameter.

The construction uses the [four-function receiver](R940-four-free-functions-for-a-rigid-ruled-receiver-of-a-sliding-straight-station.md). Two issues in applying it are essential. The receiver constants have to satisfy two exact geometric relations, and the available station interval has to grow as $1/\epsilon$. We prove both here.

## 1. The constants required at the receiver

Use inward meridian direction $e_1$ and straight coordinate direction $e_2$. Set $d=1-c$, and prescribe the four constant receiver inputs in the linked proof by
$$
        \chi=\arctan(\epsilon d),\qquad
        r=\sec\chi,\qquad p=\epsilon\sin\chi,\qquad b_1=\epsilon .            \tag{2}
$$
At the moving contact point $x=\alpha$ the transverse frame is
$$
              E=e_2\cos\chi-e_3\sin\chi,\qquad
              N=e_2\sin\chi+e_3\cos\chi .
$$
Then $(b_1/r)E+pN=\epsilon e_2$. The edge equations in the linked proof give angular frame velocity $\epsilon e_2$ in $x$ and $X_x=r E$ at that station. With $X(1,\alpha)=e_1+\alpha e_2$ the resulting ruled part is exactly (1) with $\beta=\epsilon\alpha$. Indeed (1) has those data, satisfies the same frame equations at $s=1$, and extends by straight lines of unit speed. Consequently the motion of the entire receiver is the fixed-axis rotation stated above. The pure rotation uses **both** relations $r\cos\chi=1$ and $p=\epsilon\sin\chi$.

## 2. A radial profile meeting all limiting moments

We need a positive analytic profile $U_*(s)=s^2 V_*(s)$, $V_*>0$ on $[0,1]$, with
$$
 \begin{split}
       U_*(1)&=1,\qquad U_*'(1)=0,\\
       \int_0^1 U_*^2\,ds&=d,\qquad
       \int_0^1 U_*^4\,ds=d,\qquad
       \int_0^1 (1-s)U_*^4\,ds=d^2/2 .                                     \tag{3}
 \end{split}
$$
Here primes in the profile calculation mean $s$ derivatives. To prove existence put $B=U_*^2$. The step $B=\mathbf 1_{s>c}$ has the desired three moments. In a step family use
$$
       B_{a,v,w}=\mathbf 1_{s>a}\big(1+v(1-s)^2+w(1-s)^3\big) .
$$
The three rows
$$
               \int B,\qquad \int(B^2-B),\qquad
                        \int(1-s)B^2-\tfrac12(\int B)^2
$$
have independent derivatives at $(a,v,w)=(c,0,0)$. Indeed the first row varies with $a$ at rate $-1$, and the last two vanish identically as $a$ varies with $v=w=0$. On the two polynomials in the display above the last two rows evaluate the integrals against $1$ and $2(1-s)-d$ on $[c,1]$. They are independent by strict positive variance of $1-s$ under the weight $(1-s)^2$.

For an analytic replacement put
$$
          y(s)=\frac{s^4}{s^4+(1-s)^2},\qquad
          S_\rho(s,a)=
            \frac{\int_0^{y(s)}\exp(-(z-y(a))^2/\rho^2)\,dz}
                 {\int_0^1\exp(-(z-y(a))^2/\rho^2)\,dz}.
$$
Replace the indicator by $S_\rho$. It vanishes to order four at zero, is positive on $(0,1]$, and has value one and derivative zero at one. The three rows converge in $C^1$ in the parameters on a fixed small neighborhood as $\rho\downarrow0$. For the $a$ derivative, $y(a)$ stays in a compact inner interval and differentiation of the truncated Gaussian gives $\partial_a S_\rho=-y'(a)\partial_y S_\rho$ up to a uniformly exponentially small error. For powers $S_\rho^j$, $j=1,2$, apply the same relation and integrate where $y'(s)$ is bounded below near $a$. The positive derivatives $\partial_y S_\rho^j$ have mass one and concentrate uniformly at $y(a)$, with exponentially small tails outside that neighborhood. This gives precisely the derivative with respect to the step location, including the factor $1/y'(a)$ from the change of variable. The other derivatives follow directly by integration.

The three target rows $(d,0,0)$ are therefore attained for all sufficiently small fixed $\rho$ by local inversion with the invertible limiting derivative. For example on a small parameter ball the derivative after multiplication by that inverse is within $1/2$ of the identity, and the center error tends to zero. Keep one such analytic profile with the factor in parentheses positive. Its square root has the required form and proves (3).

## 3. Uniform inversion of the seven equations

Introduce the slow coordinate $y=\epsilon x$ (independent of the auxiliary smoothing variable of Section 2), and write the fourth root of $-K$ as $u=\sqrt\epsilon\,U(s,y)$ with $U=s^2 V$. Then
$$
          R_{ss}=\epsilon^2 U^4 R,\qquad
                      R(0,y)=1,\quad R_s(0,y)=0 .
$$
Use the notation of the four-function proof, putting hats on rescaled coefficients. In particular
$$
 \begin{split}
 D&=R^2\partial_s,\qquad a=D\log(RU),\qquad
 \widehat L=R_y/R,\quad \widehat v=U_y/U,\quad
                       \widehat Z=-R_s/(\epsilon^2 R),\\
 \widehat C_0&=-\frac1{RU}\int_0^s U_y/R\,d\sigma,\qquad
 \widehat W=\widehat Z+\partial_y\widehat C_0+
             (\widehat L-\widehat v)\widehat C_0-a\widehat C_0^2 .
 \end{split}                                                               \tag{4}
$$
Thus $b=\epsilon R^2 U^2$, $L=\epsilon\widehat L,\ v=\epsilon\widehat v,\ Z=\epsilon^2\widehat Z,\ C_0=\epsilon\widehat C_0,\ W_{\rm coeff}=\epsilon^2\widehat W$, where $W_{\rm coeff}$ denotes the coefficient of that name in the linked proof. The seven conditions become
$$
 \begin{split}
  (R(1)-1)/\epsilon^2&=(r-1)/\epsilon^2,\qquad R_s(1)/\epsilon^2=p/\epsilon^2,\\
       U(1)&=1/r,\qquad U_s(1)=-p/r^2,\qquad
                                  \int_0^1 U^2\,ds=\chi/\epsilon,\\
      \int_0^1 U_y/R\,ds&=0,\qquad
                                 \int_0^1 a\widehat W/R^2\,ds=0 .
 \end{split}                                                               \tag{5}
$$
All are analytic in the scalar parameter at zero for analytic profiles with $V$ bounded away from zero. For example the first two left sides are the integrals of $U^4 R$ against $1-s$ and $1$, and $\widehat Z$ has the analogous regular integral representation. By (2) the limits of the first five targets are $d^2/2,d,1,0,d$, satisfied by (3).

To justify a uniform angle interval, use the proof by seven coefficients directly at $\epsilon=0$. Perturb $U_*$ by seven functions $s^2 P_i(s)$ with coefficients depending on $y$. The five first variations in (5) together with the two highest derivative rows of the last equations are independent at zero. The two point rows are evaluation and derivative at one. The first two integral rows on variations $\dot U$ have weights $4(1-s)U_*^3$ and $4U_*^3$, the rotation row has weight $2U_*$, and the first compatibility equation uses weight one on $\dot U_y$. The second compatibility equation on $\dot U_{yy}$ uses weight
$$
                    -\int_s^1\frac{U_*'(v)}{U_*^2(v)}\,dv
                             =1-\frac1{U_*(s)} .
$$
On variations $s^2P$ the latter weight has nonzero order-zero limit, followed by orders two, four and the two independent multiples of $s^2 U_*^3$ of order at least eight. As in the linked proof, polynomial testing separates these integral weights and the endpoint data. Choose the seven polynomials giving an invertible matrix.

Invert the first five rows for five coefficients. Differentiate the sixth once in $y$ and use the last two rows to solve for the remaining two second derivatives by the invertible Schur complement. Choose the two remaining coefficients and their first derivatives zero at $y=0$. The first five targets are constant in $y$, so all seven first derivatives vanish there, which initializes the sixth row correctly. The resulting analytic ordinary differential equation with parameter is regular at $\epsilon=0$. Hence for all sufficiently small $\epsilon$ it has a common complex $y$ neighborhood of zero, with uniform analytic bounds after shrinking. This follows for instance by Picard iteration on a small complex disk in a common chart where the right side and its first derivatives are uniformly bounded. The solutions remain close to the reference on that neighborhood as the neighborhood and parameter range shrink. This proves (5) **exactly** for positive $\epsilon$. The limiting step in Section 2 only served to select the starting analytic profile.

## 4. Uniform solution of the sliding equations

Set $\widehat A=\epsilon A,\ \widehat C=C/\epsilon$ for the two unknowns of the four-function joint, and let the moving station have $y=\beta$ so that $\alpha=\beta/\epsilon$. With (4) the two differential equations become
$$
 \begin{split}
 \widehat A_y+\widehat C D\widehat A
       &=a(1+\widehat A\widehat C)-\widehat Z\widehat A^2
             +(\widehat L-\widehat v)\widehat A
                            -\widehat v\widehat A^2\widehat C,\\
 D\widehat C-\widehat A \widehat C_y
       &=-a\widehat C(1+\widehat A\widehat C)+\widehat Z\widehat A
              +\widehat L\widehat A\widehat C-\widehat v(1+\widehat A\widehat C).
 \end{split}
$$
These are exactly the equations solved there, now with independent variable $y$ in place of $x$. More explicitly the series in $y-\beta$ use $RU$ in the homogeneous integrating factor, since $D(RU)=a(RU)$. Their first coefficients are $\widehat A_1=a$ and $D\widehat Y_1=a\widehat W$ for $\widehat Y=\widehat C-\widehat C_0$. The two compatibility conditions in (5) give $\widehat C_0(1,y)=0$ and the vanishing of $\widehat Y_1$ at the flat end when integrated from zero terminal data. All radial and angular assumptions of the estimates in Sections 3 and 4 of the [four-function proof](R940-four-free-functions-for-a-rigid-ruled-receiver-of-a-sliding-straight-station.md) thus hold uniformly. In particular $RU/s^2$ stays bounded above and away from zero on a common complex neighborhood and $\widehat W=O(s)$. Those estimates give a common positive radius and
$$
             |\widehat A|\le C |y-\beta|/s,\qquad
                |\widehat C|\le C s,\qquad 1+\widehat A\widehat C\ge1/2 .
$$
The actual meridian, mixed and transverse rates satisfy
$$
              |k|\le C|y-\beta|s^3,\qquad |m|\le C\epsilon s^4,
                           \qquad |n|\le C\epsilon^2 s^5 .                 \tag{6}
$$
Indeed the representation of $P,M,Q$ there uses $b=\epsilon R^2U^2$. These give the same continuous frame construction and zero two-jet of the difference from the initial plane at the first seam. At the terminal seam (5) gives $a=0$ and hence both shape variables vanish. The rigid continuation is (1), since $R(1)=r,\ R_s(1)=p$ and $R(s)=\sqrt{1+\epsilon^2(s-c)^2}$ on it. This establishes a uniform range for $\beta$ on any fixed $|x|\le W$ after decreasing $\epsilon_*$.

## 5. Rigid planar extension, reach and displacement

Choose a smooth cutoff $\zeta(s)$ equal to one near $s=1$ and zero near and beyond $1+\eta$. On $s\ge1$ prescribe the **initial** material position
$$
       Y(s,x)=s e_1+x e_2+
              \zeta(s)(s-c)(\operatorname{Rot}_{e_2}(\epsilon x)-I)e_1 .
$$
Move this entire part by rotation through $-\beta$ about $c e_1+\mathbb R e_2$. The patch agrees on an open collar with (1), and beyond $1+\eta$ has the exact plate position claimed. Its own first fundamental form is fixed. Together with the preceding part this gives a common metric on the whole rectangle.

The fixed width and lengths may enter all the constants here. From (6), $R-1,R_s=O(\epsilon^2)$, $R_x=O(\epsilon^3)$ and the frame equations integrated from the fixed plate,
$$
   \|DF_\beta-(e_1,e_2)\|_\infty+\|D^2F_\beta\|_\infty
                                 \le C(|\beta|+\epsilon)
$$
on the transition. On the rigid side the same bound follows directly from the cutoff formula. We can therefore take $\epsilon_*,\beta_*$ sufficiently small for embedding and the claimed reach. In detail, integration along a material segment gives a lower chord bound of half the label separation. If a point at distance $l$ has two nearest labels, Taylor's formula along that segment and the one-sided derivative condition give $1/4\le l\|D^2 F_\beta\|_\infty$. The initial diameter stays bounded by twice the diagonal of the chosen rectangle. This gives the uniform conclusion and includes the corners. All smallness choices are made **before** taking the motion at fixed $\epsilon$.

When $\beta=\epsilon x$ the meridian of that label has length one between $s=0,1$ and its endpoint chord is $e_1$, so it is straight. The derivative of the end with respect to $\beta$ has magnitude $1-c$ there. More generally the squared chord at these labels is
$$
                 1-2c(1-c)(1-\cos(\epsilon x-\beta)).
$$
Thus every label along the top edge of the transition has its own time of exact straightening. At $x=0$ the two times $0,\beta_*$ give a chord change independent of $\epsilon$, strictly positive. Half that change is a marked lower bound.

The initial patches approach the planar rectangle uniformly with $\epsilon$. At $\beta=\beta_*$ their two plate patches occupy two fixed distinct nonparallel planes. No affine plane can approach all the points of these two patches arbitrarily closely, since three noncollinear points of the first and one point off that plane in the second give a noncoplanar quadruple. Equivalently the minimum directional width of that quadruple is positive by compactness. Initial minimum width tends to zero while the last minimum width has this positive lower bound. Half the difference gives the uniform unmarked bound for sufficiently small $\epsilon$.

The statements about plate poses are exact, including at negative angles. Consequently a finite arrangement of rigid panels joined along single fixed axes can use this local replacement wherever the prescribed motions stay in its range and the free side geometry and clearances are separately resolved. The construction itself leaves those sides, including any neighborhoods of crease endpoints, open.
