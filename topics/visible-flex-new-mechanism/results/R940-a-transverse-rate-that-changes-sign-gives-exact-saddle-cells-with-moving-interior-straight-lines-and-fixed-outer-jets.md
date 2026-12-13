# A transverse rate that changes sign gives exact saddle cells with moving interior straight lines and fixed outer jets

**Proved.** Fix the same analytic metric on all the strips below,
$$
           g=H(y)^2dx^2+dy^2,\qquad H''=y^2H,\quad H(0)=1,\quad H'(0)=0.
$$
Thus $K=-y^2$. Take a rectangle $0\le x\le L$, $|y|\le w$. For any fixed positive interval lengths adding up to $L$, use their partial sums $x_i$ as stations, including both endpoints. The lengths may vary continuously over any compact family in the positive simplex, with a common sufficiently small $w>0$.

There are continuous families of $C^2$ embeddings satisfying the following exact conditions.

* The middle line is $X(x,0)=(x,0,0)$ with the same constant frame at every time.
* Every station has $X(x_i,y)=(x_i,y,0)$. The frames and second derivatives on it are prescribed by its parity alone. In particular the two outside straight edges have fixed positions, frames and second derivatives as the intervening lengths vary.
* In each interval the normal derivative in the $y$ direction on the middle line has one strict sign, alternating between intervals. Its maximum absolute value is proportional to interval length. Different ordered lengths, except for possible reversal, yield noncongruent images.

This is a way to exchange two transverse curvatures across a straight material segment, permitting interior sign changes. The construction does not seal the free sides $y=\pm w$, give a lower bound on $w$, or by itself produce a macroscopic displacement. It addresses a different edge condition from that of the [two flat plates](R940-a-full-width-saddle-bend-between-two-straight-flat-edges-with-exact-plate-poses-and-thirty-eight-percent-motion.md), since the moving rates here are transverse to the straight line.

## 1. The leading obstruction on a straight segment

Here is the reason for using sign changes. More generally let $g=H(x,y)^2dx^2+dy^2$, $H(x,0)=1,H_y(x,0)=0$, and let $k,m,n$ be the $xx$, mixed and $yy$ entries of $dN$ in the orthonormal frame. On a straight middle line with constant frame we have $k=m=0$ there. Suppose on one side
$$
               K=B(x)y^{2q+2}+o(y^{2q+2}),\qquad
               n=y^q N_0(x)+o(y^q),\qquad q\ge0 .
$$
For this leading calculation assume the displayed asymptotics also hold after up to two $x$ derivatives, uniformly. Integrating $(H^2m)_y=H n_x$ and then $(Hk)_y=m_x+H_y n$ yields
$$
         m=\frac{y^{q+1}N_0'}{q+1}+o(y^{q+1}),\qquad
         k=\frac{y^{q+2}N_0''}{(q+1)(q+2)}+o(y^{q+2})
$$
where the errors are little-oh of the displayed powers, also where coefficients vanish. Indeed $H_{yy}=-KH$ gives the required higher order for $H_y$ and its $x$ derivatives. The Gauss equation gives
$$
                 B=\frac{N_0 N_0''}{(q+1)(q+2)}
                       -\frac{(N_0')^2}{(q+1)^2}.                          \tag{1}
$$

If $N_0$ is nowhere zero and $N_0'$ vanishes at the two ends, set $u=|N_0|^{-1/(q+1)}$. Then
$$
         u''=b(x)u^j,\qquad j=2q+3,\quad b=-(q+2)B,\qquad
                                u'(0)=u'(L)=0 .
$$
In a continuous family with the same $B$, if $u(0)$ varies, all profiles must be constant in $x$, and $B=0$. To prove this, the initial value $a=u(0)>0$ determines a solution with zero initial slope. On each open interval of $a$ with positive solutions through $L$, $u'(L)$ is real analytic in $a$. For instance the local integral equation has converging complex Picard iterates on a small complex neighborhood of any strictly positive branch, and one covers the finite interval by successive short steps. A nontrivial interval of zeros forces this terminal slope to vanish on the entire connected interval. Along it the action
$$
             \int_0^L\left(\frac{u'^2}{2}
                              +\frac{b u^{j+1}}{j+1}\right)\,dx
                       =\frac{j-1}{2(j+1)}\int_0^L u'^2\,dx
$$
is constant. Indeed its derivative vanishes by the equation and the two Neumann conditions, and multiplication of the equation by $u$ gives the equality. The resulting bound on $\int u'^2$ keeps $u$ uniformly bounded for bounded $a$. Thus at any finite positive endpoint in $a$ one obtains a nonnegative solution on the full interval, with both Neumann conditions. It cannot touch zero since its derivative would vanish there as well and uniqueness would give the zero solution. One can use the locally Lipschitz extension by the positive part power in taking this limit. The branch therefore reaches arbitrarily small $a>0$, where solutions tend to zero in $C^1$ by ordinary initial value continuity. This proves the assertion. It rules out adjusting two independent end values by a nowhere-zero profile of this type.

For the metric in the claim $q=0,B=-1$. A sign-changing solution of (1) uses successive rescalings of the positive arc
$$
  n_0(0)=0,\qquad n_0'(0)=1,\qquad n_0''=-2 n_0^3,\qquad
  (n_0')^2=1-n_0^4 .
$$
Write $S=\int_0^1(1-t^4)^{-1/2}\,dt$. The arc reaches one at $S$, then returns to zero at $2S$. On a length $2aS$ the rate $a n_0(x/a)$ has end slopes $+1,-1$, independent of $a$. The next sections solve the full equations on a common width.

## 2. Half an interval as a two-sided transport problem

Take a positive interval of length $2aS$ with origin at its left end. Work initially at $y>0$ and put
$$
     F=H+2yH',\qquad z=yH^2,\qquad
       n=F N_1,\quad m=yP,\quad k=y^2 Q/F .
$$
The equations are
$$
      N_1 Q=P^2-1,\quad
       (N_1)_x=P+zP_z,\quad
       P_x=D Q+z Q_z-g N_1,\quad
       D=\frac H F\left(2+\frac{yH'}H-\frac{yF'}F\right),\quad
       g=\frac{H'F}y .
$$
These follow by substitution in the two Codazzi equations of Section 1 since $z'=HF$. In particular $D=2+O(z^4)$ and $g=O(z^2)$. Set
$$
             \xi=x/a,\quad \tau=\log z,\qquad
                 a u=N_1/(P+1),\quad v/a=(P-1)/N_1 .
$$
The inverse formulas
$$
      N_1=\frac{2a u}{1-uv},\qquad
          P=\frac{1+uv}{1-uv},\qquad Q=\frac{2v}{a(1-uv)}                 \tag{2}
$$
continue to the left endpoint. With $\lambda=D-1/2$ and $G=a^2g$ the two evolution equations become
$$
 \begin{split}
     u_\xi-v u_\tau&=1/2-\lambda uv+G u^2,\\
     v_\xi-u^{-1}v_\tau&=\lambda v/u-v^2/2-G .
 \end{split}                                                             \tag{3}
$$
One can check this by taking the equations for $(P\pm1)/N_1$ and inverting the plus variable. The required data on $0\le\xi\le S$ are
$$
                         u(0,\tau)=0,\qquad
                         v(S,\tau)=-1/u(S,\tau) .                           \tag{4}
$$
The second gives $P=0$ at the midpoint. We will get $v(0,\tau)=0$ as well.

At $\lambda=\lambda_0=3/2,\ G=0$ the solution independent of $\tau$ is
$$
       u_0=\frac{n_0}{1+n_0'},\qquad v_0=\frac{n_0'-1}{n_0}
                        =-\frac{n_0^3}{1+n_0'} .
$$
Here $n_0$ is evaluated at $\xi$. Thus $u_0\sim \xi/2$ and $v_0\sim-\xi^3/2$ at zero, and $u_0(S)=1,v_0(S)=-1$. The coefficients $\lambda-\lambda_0,G$ and their first $\tau$ derivatives tend uniformly to zero as $\tau\to-\infty$ for $a$ in a fixed compact positive interval. Multiply these two perturbations by a smooth cutoff equal to one for $\tau\le\tau_0$, zero for $\tau\ge\tau_0+1$, and solve (3) on the full real $\tau$ axis with these small coefficients. Only the solution at $\tau\le\tau_0$ will be used.

## 3. Strict comparison functions

Define
$$
       D_1=-\lambda_0 v_0,\quad D_2=\lambda_0/u_0-v_0,\qquad
        C_1=\lambda_0 u_0,\quad C_2=-\lambda_0 v_0/u_0^2 .
$$
All are positive in $0<\xi\le S$. We need two positive piecewise $C^1$ functions $A,B$ with
$$
 \begin{gathered}
    A\asymp \xi^3,\qquad B\asymp \xi,\\
    S_1=A'-D_1 A>C_1 B,\qquad S_2=D_2 B-B'>C_2 A,\qquad
                         B(S)>A(S),                                       \tag{5}
 \end{gathered}
$$
where $S_1-C_1 B\ge c\xi^2$ and $S_2-C_2 A\ge c$ for some $c>0$. In addition $S_1=O(\xi^2)$ and $S_2=O(1)$.

The homogeneous equalities without the strict margins have the solution
$$
                  A_h=\xi u_0'-u_0,\qquad B_h=-v_0-\xi v_0' .
$$
It is obtained by differentiating $a u_0(x/a), v_0(x/a)/a$ at $a=1$ and changing the sign of the first derivative. Both are strictly positive in the open half-interval up to $S$, since $u_0'=1/2-\lambda_0 u_0 v_0$ is strictly increasing and $v_0$ is strictly decreasing. At $S$ they equal $2S-1$ and $2S+1$. Near zero they are $O(\xi^5)$ and $O(\xi^3)$.

For small positive $\xi$ start a second pair at $A_p=\xi^3,B_p=\xi$. It satisfies both strict differential inequalities there since $C_1\sim3\xi/4$, $D_2\sim3/\xi$, $C_2=O(\xi)$ and $D_1=O(\xi^3)$. Continue this pair from a small fixed interior point to $S$ by the linear equations with margins $S_1-C_1 B_p=\xi^2$ and $S_2-C_2 A_p=1$, using $S_i$ computed for the second pair. Adding a sufficiently large positive multiple of the homogeneous pair makes it positive everywhere and gives the terminal inequality. This proves (5).

## 4. A contraction with the straight edge as one boundary

Use corrections $U=u-u_0,V=v-v_0$. For given previous fields $\tilde u,\tilde v$ define the new corrections by
$$
 \begin{split}
    (\partial_\xi-\tilde v\partial_\tau-D_1)U
              &=f_1(\tilde u,\tilde v),\qquad U(0)=0,\\
    (\partial_\xi-\tilde u^{-1}\partial_\tau-D_2)V
              &=f_2(\tilde u,\tilde v),\qquad V(S)=1-1/\tilde u(S),\\
 f_1(u,v)&=-\lambda uv+\lambda_0 u_0 v_0+G u^2-D_1(u-u_0),\\
 f_2(u,v)&=\lambda v/u-\lambda_0 v_0/u_0-(v^2-v_0^2)/2-G-D_2(v-v_0).
 \end{split}                                                             \tag{6}
$$
Integrate the first equation from zero and the second backwards from $S$. The backward integration only needs the characteristics on compact subintervals away from zero, where the speeds are bounded and Lipschitz in $\tau$. The first speed is bounded and Lipschitz in $\tau$ uniformly also at zero.

Here are estimates for iteration, including the derivatives needed to handle the speeds. Start with the unperturbed pair. Require
$$
         |U|,|U_\tau|\le e A,\qquad |V|,|V_\tau|\le e B
$$
for a small $e>0$. Take the supremum norms of the coefficient perturbations and of their $\tau$ derivatives at most $e^2$. All $O$ bounds below are uniform for $0<\xi\le S$ and for the chosen compact amplitude range. In this ball $u\asymp\xi$ and $1-uv$ is bounded below. From (6) we obtain
$$
 \begin{array}{ll}
 |f_1(u_0,v_0)|+|(\partial_\tau f_1)(u,v)|=O(e^2\xi^2),
   & |f_2(u_0,v_0)|+|(\partial_\tau f_2)(u,v)|=O(e^2),\\
 |\partial_u f_1|A+|\partial_v f_1| B
                 \le C_1 B+O(e\xi^2),
   &|\partial_u f_2|A+|\partial_v f_2| B
                 \le C_2 A+O(e).
 \end{array}                                                             \tag{7}
$$
The $\partial_\tau$ on the first line holds $u,v$ fixed. For instance $\partial_u f_2=-\lambda v/u^2$ differs from $C_2$ by $O(e/\xi)$ and $\partial_v f_2=\lambda/u-v-D_2$ is $O(e^2/\xi+e\xi)$. At the terminal value the weighted derivative of the prescribed $V(S)$ is bounded by $(1+O(e))A(S)$.

For a scalar equation in the first line of (6), a source bounded by $c S_1$ gives $|U|\le c A$ by integration on the characteristics. For the second, a source bounded by $c S_2$ and terminal value bounded by $c B(S)$ gives $|V|\le c B$. These comparisons are valid piecewise for the weights, which are continuous across all subdivision points. By the margins of (5), (7) preserves the bounds on $U,V$ with room for small $e$.

On differentiating the transport equations in $\tau$, the speeds produce additional multiples of the new $\tau$ derivatives. These coefficients have sizes at most $e B$ and $e A/\tilde u^2$ respectively. In the comparison for $e A,e B$ they therefore cost $O(e^2\xi^2)$ and $O(e^2)$, absorbed by the same margins. The differentiated sources have the bounds from (7) by the chain rule. For iterates obtained from smooth data these differentiations also follow by differentiating the characteristic integrals on interior strips, with the first integrals starting at zero. In particular the first speed and its $\tau$ derivative extend continuously to zero by the bounds on the preceding $V,V_\tau$. This proves the derivative bounds inductively.

For differences of two outputs use the speeds of one input. The source difference now includes the speed difference times the other output's $\tau$ derivative. Per unit input difference in the norm
$$
                \max\{\sup|U|/A,\ \sup|V|/B\},
$$
the added costs are at most $e A B$ and $C e A B/\xi^2$. Thus (7) bounds the two total sources per unit difference by $C_1 B+O(e\xi^2)$ and $C_2 A+O(e)$. The terminal difference costs at most $(1+O(e))A(S)$. By (5) these three bounds are below a common factor strictly less than one times $S_1,S_2,B(S)$ respectively. This proves contraction in the displayed norm.

The uniform limit is locally Lipschitz in the interior by the $\tau$ derivative bounds and (6). It solves (3) weakly and almost everywhere by local uniform convergence of the coefficients and weak convergence of the first derivatives. The corrections extend continuously to zero in $\xi$ by their bounds. They tend to zero uniformly in $\xi$ as $\tau\to-\infty$. In fact this holds at each finite iteration by the characteristic integrals, first on compact subintervals away from zero for the backwards equation, then near zero by the weights. On such compact subintervals the shifts in $\tau$ in the backward characteristics are bounded, and for the forward characteristics they are bounded on the full half-interval. Uniform convergence of the iterates finishes this limit argument. All statements are uniform for the chosen compact amplitude range. The same integrals give continuous dependence on the amplitude, first on compact subsets for each iterate and then by the uniform estimates up to the two limiting edges.

## 5. Assembly of the cells

Use (2), restricting to $0<y\le w$ with $\log(yH^2)\le\tau_0$. At the left edge the values of $N_1,P,Q$ are $0,1,0$. At the midpoint $P=0$. Continue to the full interval by reflection in the midpoint, taking $k,n$ even and $m$ odd. For a negative interval reverse all three entries. Across successive intervals of alternating signs the rates agree on the shared edge, with
$$
                 k=n=0,\qquad m=\pm y .
$$
The opposite half $y<0$ uses even $k,n$ and odd $m$. At $y=0$ the estimates give $k=m=0$ and the signed profiles $\pm a n_0(x/a)$ for $n$, in the local coordinates of each interval. Thus the second form is continuous and the Codazzi equations hold distributionally on the whole rectangle. One can integrate by parts after deleting narrow neighborhoods of the joining lines and use the matching continuous traces. Gauss holds pointwise by continuity.

To recall why this suffices, the frame equations for $(T=X_x/H,E=X_y,N)$ have continuous skew coefficient matrices. Their curvature vanishes in distributions. On compact inner rectangles smooth the two matrices by convolution. The curvatures then converge uniformly to zero by the uniform convergence of the products and the distributional identity for the differentiated part. For the smooth systems integrate in $x$ on the middle line and then along $y$. The residual of the $x$ equation solves a linear ordinary differential equation in $y$ with zero initial data and the curvature error as forcing, so tends uniformly to zero. This gives a $C^1$ frame solving the original equations. Passing to the straight boundary lines uses continuity of the coefficients and the same frame integrals. The form $HT\,dx+E\,dy$ is closed, giving $C^2$ positions. These integrations give continuous $C^2$ dependence, also with moving subdivision points, since the fields agree continuously there.

Start with $(T,E,N)$ equal to the standard frame at the origin. The middle frame is constant. On every station $E_y=-nN=0$ gives $X(x_i,y)=(x_i,y,0)$, and $T_y=-mN,\ N_y=mT$ give the frame by a signed angle of magnitude $y^2/2$. The metric and second form there prescribe all second derivatives, independently of the interval lengths. For small common $w$ the horizontal projection is uniformly close to the identity in first derivatives by the fixed middle frame, hence injective on the rectangle.

Finally any image congruence induces a material isometry. Intrinsic curvature $-y^2$ fixes $|y|$. On each open half this and the metric force $x$ to go to $x$ or $L-x$ and $y$ to $y$ or $-y$, with signs consistent by continuity and injectivity. The central zeros of $n$ are precisely the stations, detected by the vanishing of the whole second form. Thus congruence requires identical ordered lengths up to reversal.
