# Developing the whole physical waist across a prescribed negative-curvature shoulder

Let $x$ be periodic arclength on a closed plane curve $\Gamma$ of length $2\pi R$ with $0<\kappa_{\min}\le\kappa(x)\le\kappa_{\max}$. Assume its curvature has two continuous derivatives. Give its exterior strip the metric $J(l)^2dx^2+dl^2$, starting at a literal open cylindrical waist with $J(0)=1,J_l(0)=0$. For the area-depth variable $z$ in this application,
$$
 dz/dl=J,\qquad J(z)^2=1+\lambda^2 z^4/6,\qquad J_l=\lambda^2z^3/3,\qquad K=-d^2=-\lambda^2z^2.
$$
This realizes exactly the quartic $W(A)=R^2+\lambda^2(A_f-A)^4/(96\pi^4R^2)$ with $z=(A_f-A)/(2\pi R)$. It differs from prescribing $K=-\lambda^2l^2$. Starting at $X=\Gamma+he_y$, the complete periodic strip has a classical Gauss–Codazzi development throughout every closed interval on which $J_l<\kappa_{\min}$. No smallness of $\kappa_x$ or distant cap hypothesis enters this assertion.

The earlier [long physical shoulders](R940-two-long-periodic-common-metric-saddle-shoulders-have-reach-0944-and-a-sharp-necessary-diameter-test-for-the-closed-carrier.md) give the same scalar envelope for a different arclength law and also certify their own normal tube. Here the area law, its whole-angle mass evolution, the source-faithful nonconstant waist and the subsequent closed polar input are fixed separately.

### Angular transport without a derivative-dependent lifespan

In the orthonormal frame $(T,V)=(X_x/J,X_l)$ use second-form entries $(k,m;m,n)$, oriented by $k(x,0)=\kappa(x)>0$. Then $kn-m^2=-d^2$ and
$$
(Jk)_l=m_x+J_l n,\qquad (J^2m)_l=J n_x.
$$
Put $p=1/k$, $q=m/k$, $r=p+q/d$, $s=p-q/d$. The initial traces of $r,s$ in the construction are both $1/\kappa$. Write $h_1=J_l/J$. In the mass angular coordinate $y_x=Jk$, fix its time-dependent origin by $y_l=qk+E$, $E(0,l)=0$ in the moving $y$ coordinate. The first conservation identity gives $E_y=J_l n/(Jk)=-h_1d^2rs$. One obtains
$$
\begin{aligned}
(\partial_l+(E+d)\partial_y)r
 &=\tfrac{d_l}{2d}(s-r)+h_1s(1+d^2r^2),\\
(\partial_l+(E-d)\partial_y)s
 &=\tfrac{d_l}{2d}(r-s)+h_1r(1+d^2s^2).
\end{aligned}
$$
For a periodic curve of mass period $L$, $L_l=E(L)-E(0)$, not zero in general. Use $\xi=2\pi y/L$ on the fixed circle. The common drift in the $z$ equation has derivative $-(J_z/J)d^2(rs-\overline{rs})$ and vanishes at $\xi=0$. The two additional speeds are $\pm2\pi d/(LJ)$. Thus positivity and the mass-period equation give a two-sided bound for $L$ on every compact interval used below.

The maximum of $r,s$ grows at most like the scalar solution $M'=h_1M(1+d^2M^2)$. The minimum stays at least $1/\kappa_{\max}$, since the off-diagonal relaxation and $h_1$ are nonnegative. The scalar upper bound with $M(0)=1/\kappa_{\min}$ is
$$
M(l)=J(l)/\sqrt{\kappa_{\min}^2-J_l(l)^2}.
$$
This follows by differentiating $J^2/M^2$ and using $J_{ll}=Jd^2$. The $y$ derivative equation for $r_y$ has diagonal coefficient $-d_l/(2d)+3h_1d^2rs$ and off-diagonal coefficient $d_l/(2d)+h_1(1+d^2r^2)$. The same equations with $r,s$ interchanged bound the maximum absolute derivative by $D'\le h_1(1+4d^2M^2)D$. This is the step that controls a steep but smooth nonconstant waist: the angular derivative of the transport velocity contains only bounded values of $r,s$. A second differentiation has the same positive exchange part and remaining coefficients bounded in terms of $M,D,J,d$. Its other terms are bounded by the first-derivative estimate. The classical characteristic and continuation construction from positive initial $z$ therefore reaches every interval in the statement.

For clarity at $z=0$, start at $z=\delta$ with $r=s=p_0(\xi)$, where $p_0=1/\kappa$ expressed in the initial Gauss angle, and choose $L(\delta)=2\pi J(\delta)$ for exact physical perimeter. The scalar bounds from $\delta$ converge on every stated compact interval to the bounds displayed above. The derivative estimate does depend on the finite initial angular derivative through $D(\delta)$. In the fixed $\xi$ coordinate, subtracting the two equations gives $(r-s)_z+(r-s)/z=O(z)$ near zero: the two additional speeds are $O(z)$, all angular derivatives are uniformly bounded, $J_z=O(z^3)$ and the common drift is $O(z^5)$. This bound also holds for the first $\xi$ derivative by the uniform second derivative estimate. Since the difference initially vanishes, $r-s$ and its angular derivative are $O(z^2)$. The equations now bound the individual $z$ derivatives and mixed first-angular derivatives at zero. Compactness in $C^1$ in angle and passage in the equations give a classical solution with the stated trace. Uniqueness with this trace follows from comparison of two solutions in normalized coordinates: the positive singular exchange has nonpositive contribution to the maximum absolute difference. On a common positive interval the remaining terms, including drift and $L$ differences, are bounded by a locally integrable coefficient times that difference and $|\Delta L|$. Grönwall followed by $\delta\downarrow0$ gives equality.

Recover the material coordinate by $x_y=p/J$ and $x_l|_y=-(q+Ep)/J$, where the second formula means the derivative of $x(y,l)$ with $y$ held fixed. Compatibility is $(p/J)_l=-[(q+Ep)/J]_y$, obtained by adding the two transport equations. The circulation of $x_y$ equals $2\pi R$ and remains constant under the evolving mass period. The second form is recovered by
$$
 k=2/(r+s),\quad m=d(r-s)/(r+s),\quad n=-2d^2rs/(r+s).
$$
Integrate $X_l=V$, $T_l=mN$, $V_l=nN$, $N_l=-mT-nV$ from the actual waist frame and $N(0)=\Gamma''/\kappa$. The Gauss–Codazzi identities propagate the three angular frame equations and $X_x=JT$. All initial data and coefficients are periodic, so the resulting world surface closes in angle. The metric is positive and the world two-jets agree with the flat cylinder at $l=0$. This provides an immersion and local principal-curvature bounds. Global normal injectivity requires a separate argument.

### Quantitative design range

The trace $2(1-d^2rs)/(r+s)$ decreases in either positive variable. At $r=s=w$ the principal curvatures are $1/w$ and $-d^2w$. Since the determinant is fixed, the positive curvature is at most $\kappa_{\max}$ and the magnitude of the negative curvature is at most $d^2M$. For the radius-$300$ weak seat, $\lambda=.12$ and $0\le z\le .45$, one has $J_l\le.0004374$ and $d^2M<.883$. This applies to the entire periodic strip under the stated global $\kappa$ interval. The development remains regular through $z=.78$ because $J_l<.00228<1/300$, but the larger interval has a weaker curvature bound. The resulting positive-width core may be used together with an actually movable exterior. A completed second cap, a whole-sphere tube and exact common metric on that exterior remain separate requirements.