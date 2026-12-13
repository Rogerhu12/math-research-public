# A curvature factor below 2.632 for the exact fixed-axis plate hinge

**Proved.** The [fixed-axis plate hinge](R940-an-exact-fixed-axis-hinge-at-any-interior-station-between-two-flat-plates-with-a-strict-saddle-transition.md) can be made with the axis at a fixed
$$
                          .1622<c<.1624
$$
and a real analytic function $B$ on $[0,1]$ satisfying $\|B'\|_\infty<2.632$. In the conventions of that proof put $y=\epsilon x$, $z=y-\beta$, where the second plate rotates through $-\beta$ about $c e_1+\mathbb R e_2$. In a common neighborhood of $y=\beta=\epsilon=0$ the components $k,m,n$ of $dN$ on the transition obey
$$
 \begin{split}
   k&=z\left(B'(s)+O(\epsilon^2+y^2+|z|)\right),\\
   \partial_\beta k&=-B'(s)+O(\epsilon^2+y^2+|z|),\\
   |m|&=O(\epsilon),\qquad |n|=O(\epsilon^2).
 \end{split}                                                               \tag{1}
$$
In particular on the unscaled joint of length one, for $|x|\le C N$, $|\beta|\le C/N$, $\epsilon=N^{-12}$, the maximum absolute principal curvature is at most
$$
                            2.632\,|\beta|+O(N^{-2}).                       \tag{2}
$$
This includes a rigid connector of length $1/N$ to a genuine planar end. Each of the two plates is rigid and the output motion is a pure rotation exactly, even at finite $N$. The estimate controls a local bend, leaving mutual distances in an assembly to be checked separately.

## 1. Two turns of the limiting rate

The moment conditions for $B=U_*^2$ in the linked result, with $d=1-c$ allowed to vary, are
$$
          d=\int_0^1 B,\qquad F=\int_0^1(B^2-B)=0,\qquad
                 G=\int_0^1 (1-s)B^2-\tfrac12 d^2=0 .                       \tag{3}
$$
First choose a continuous piecewise affine function $g(X)=B(1-X)$, descending from $1$ to $a$, ascending to $b$, then descending to $0$, all with slope of absolute value $M$. Write
$$
                 u=b-a,\qquad w=a+b,\qquad M=1+2u .
$$
The last equality makes the total interval have length one. We use parameters where $0<a<1<b$. Direct integration gives
$$
 \begin{split}
       Md&=(1+2uw)/2,\\
       6MF&=3u(w-1)^2+u^3-3u-1,\\
       M^2G&=\frac1{12}+\frac{(M+1-2a)b^3-(2-2a)a^3}{3}
                               -\frac{(1+2uw)^2}{8}.
 \end{split}                                                                \tag{4}
$$
For the last row integrate $Xg^2$ using in turn $MX=1-g,1-2a+g,M-g$.

Set
$$
       .8158\le u\le .81585,\qquad
       w=1+\sqrt{1+(1/u-u^2)/3}+v,\qquad |v|\le10^{-8}.
$$
Then $F$ has strictly the sign of $v$ on the two $v$ faces. For $v=0$ the intervals for $w$ at the two $u$ endpoints, in order, are
$$
                 [2.089382240,2.089382241],\qquad
                 [2.089358265,2.089358266],
$$
by squaring. Allowing the displayed variation in $v$, substitution in (4) gives respectively
$$
            -3.7\cdot10^{-5}<M^2G<-3.4\cdot10^{-5},\qquad
             2.3\cdot10^{-5}<M^2G<2.6\cdot10^{-5}.
$$
Also $.8376<d<.8378$ on the entire box by (4), since the radical is decreasing there.

## 2. Analytic replacement with endpoint conditions

For each parameter pair take the Bernstein polynomial $B_l$ of degree $l>4$ with coefficients
$$
          c_i=g\left(1-\max\left(0,\min\left(1,\frac{i-3}{l-4}\right)\right)\right),
                        \qquad 0\le i\le l .
$$
Its first four coefficients vanish and $c_4>0$. Its last two are one, giving $B_l(1)=1$ and $B_l'(1)=0$. It is positive on $(0,1]$ and the square root is $s^2 V(s)$, with $V$ analytic and positive on $[0,1]$. The derivative coefficients are $l$ times successive differences, so
$$
                           \|B_l'\|_\infty\le \frac l{l-4} M .
$$
This is below $2.632$ for all sufficiently large $l$. The polynomials converge uniformly in all variables to $g(1-s)$. Indeed the shifted parameter samples differ from $i/l$ by $O(1/l)$ and the mean absolute deviation of the Bernstein samples is at most $1/(2\sqrt l)$. Both errors in value are controlled by the common Lipschitz constant.

Consequently for fixed sufficiently large $l$, the two moment errors for $B_l$ retain the strict boundary signs in Section 1, and its integral lies in $(.8376,.8378)$. They have a simultaneous zero. For instance subtract the pair $(G,F)$ for $B_l$ from $(u,v)$, clip back to the box, and use a Brouwer fixed point. No face admits such a fixed point. Choose $B$ to be this single polynomial. This proves (3) with the required endpoint data and slope.

## 3. Uniform rates

Use this $B$ to start Section 3 of the linked hinge proof. The five algebraic targets are constant in $y$, all seven coefficient derivatives vanish at $y=0$, and the entire regularized system there is analytic in $\epsilon^2$. Hence
$$
             U/s^2=U_*/s^2+O(y^2+\epsilon^2),\qquad R=1+O(\epsilon^2)
$$
including the first $s$ derivatives. The uniformly convergent sliding series there give
$$
       \widehat A=a_0 z+O(z^2/s),\qquad
       a_0=R^2\partial_s\log(RU),\qquad
       \widehat C=O(s).
$$
Here the remainders divided by their indicated powers of $s$ and $z$ are bounded analytic functions of $z$ on a common disk, also with bounded first $z$ derivatives on a smaller disk. Using the representation of the shape entries in the [receiver equations](R940-four-free-functions-for-a-rigid-ruled-receiver-of-a-sliding-straight-station.md) gives
$$
       k=\frac{2U^2\widehat A}{R(1+\widehat A\widehat C)},\qquad
       \frac{2U^2 a_0}R=B'(s)+O(y^2+\epsilon^2).
$$
This proves (1), since the mixed and transverse bounds are already in the hinge result. The continuation to $s=0$ follows from the factor $s^4$ in $U^2$.

On the stated growing width the entire observation takes place in the same small $y,z$ disks. On the rigid connector take the original cutoff evaluated at $N(s-1)$, with its transition inside $(0,1)$. In the initial pose the difference from the plane is
$$
     \zeta(N(s-1))(s-c)(\operatorname{Rot}_{e_2}(\epsilon x)-I)e_1.
$$
It has $C^2$ norm $O(\epsilon N^3)$. This bound for the connector curvature is unchanged by the rigid motion. Together with (1) on the transition it gives (2). Thus if a length $L$ is subdivided into $N$ equal cells containing these joints and connectors, with turns bounded by $\Theta/N$, the local curvature cost after rescaling is at most $2.632\,\Theta/L+o(1)$.

There is a lower limit within the moment construction. If $B$ is nonnegative, $B(0)=0$, $B(1)=1$, and $|B'|\le M$, then $F=0$ alone forces $M\ge\sqrt3$. The negative part costs at least $\int_0^1 q(1-q)\,dq/M$ on the first traversal to one. This follows by integrating the derivative of an antiderivative and applying the slope bound. The positive part is at most that of $P(s)=\min(Ms,1+M(1-s))$ by pointwise comparison. Together these give
$$
            0\le\int_0^1(P^2-P)=\frac{4h^3-6h^2+1}{6M},
                                   \qquad h=(1+M)/2.
$$
Since $M\ge1$, this is equivalent to the stated lower limit. The simultaneous optimum for both constraints in (3) is left open.
