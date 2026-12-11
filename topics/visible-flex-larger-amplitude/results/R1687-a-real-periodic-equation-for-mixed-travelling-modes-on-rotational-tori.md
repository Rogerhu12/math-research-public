# R1687. The next travelling mode gives a real periodic comparison on a twisted torus

Use a $C^2$ immersion of $ds^2+r(s)^2du^2$ as in [R1684](R1684-two-period-tests-for-angular-heights-and-radial-potentials-on-a-torus.md). The positive $C^2$ radius is periodic and the meridional identification can include a fixed angular shift. Write $dx=ds/r$, $p=r_s$ and use primes for $d/dx$.

**Theorem.** Let $f$ be the height in any one direction or half the squared distance from any fixed point. Assume this scalar has finite angular degree $j\ge2$. Then
$$
                 U=\max_s(r_s^2+r r_{ss})>2j-1 .
$$
More precisely if $U<j^2$ there is a next largest positive frequency $k<j$ and $U>k(2j-k)$. Thus $U\le3$ permits only the mean and first harmonic. In particular a finite scalar invariant under the angular half turn must then be radial. This requires no spectrum restriction on the other spatial coordinates or second form.

This applies to **every** isometric immersion of the metric of a torus of revolution with convex meridian and reach at least a tenth of its diameter, as shown below. The geometric assumptions need hold only for the reference realization.

## The leading interaction

It suffices to treat $U<j^2$. Then $|p|<j$ by evaluating at its extrema. By R1684 the order $k$ exists. Write $b,c$ for the coefficients at $j,k$. The only remaining case for $b$ after the single-mode and proportional-profile tests of R1684, up to reversing $u$, is
$$
 b=b_0\sqrt{r^2-C}\,e^{i\phi},\quad t=r^2/C,\quad M=j^2-p^2,\quad
 L=\sqrt{Mt-j^2}>0,\quad \phi'=\frac L{t-1},\qquad 0<C<\min r^2.
$$
Here $b_0$ is a nonzero constant. Set $B=p b'-j^2 b$. The scalar equation is
$$
 \det\nolimits_g\nabla^2 f+K|\nabla f|^2=
 \begin{cases}K&\text{for height},\\
 \Delta_g f+2K f-1&\text{for half squared distance},\end{cases}
                    \qquad K=-p'/r^2.
$$
At order $j+k$ the right side vanishes and only $b,c$ interact on the left since $2k<j+k$. Multiplying by $r^4$ gives
$$
 B(c''-pc')+(b''-pb')(pc'-k^2c)
  +2jk(b'-pb)(c'-pc)-2p'(b'c'-jkbc)=0.                              \tag{1}
$$
Use the real periodic functions and parameter
$$
           Q=\frac{L}{tM}>0,\qquad P=\frac{p'}{LM},
                     \qquad \lambda=k(2j-k).
$$
Division by $B$ is regular. By (5) of R1684 the coefficient of $c'$ becomes
$Q'/Q+2ij^2P-2ijk/L$. The coefficient of $c$ becomes
$$
 -k^2(j^2-p't)/L^2-2jkp'/M+\frac{2ijkp}{L}(1-p'/M).
$$
Write $c=e^{ik\beta}d$ with $\beta'=j/L$. The imaginary zeroth-order part cancels since
$Q'/Q=L'/L-2p+2pp'/M$. The real part becomes
$k^2 p't/L^2-2jkp'(1+j^2/L^2)/M=-\lambda P/Q$. Consequently
$$
                  (Qd')'+2ij^2P Q d'=\lambda P d .                 \tag{2}
$$

## A real system with a common unit multiplier

Let $y=Qd'$, take $\Theta'=j^2P$, and make the invertible change
$$
         X=e^{i\Theta}(d-i j^2y/\lambda),\qquad Y=e^{i\Theta}y/\lambda.
$$
Since $y'=\lambda P d-2ij^2P y$, this gives
$$
      X'=B_\lambda Y,\qquad Y'=PX,\qquad B_\lambda=\lambda/Q-j^4P.    \tag{3}
$$
Both $c,c'$ have the same unit complex multiplier on a period, and both phase changes modify it by constants of modulus one because $\Theta',\beta'$ are periodic. Thus $X,Y$ still have a common unit multiplier, which suffices for integration by parts.

Suppose $B_\lambda>0$ everywhere. Then $B_{j^2}>B_\lambda$. At parameter $j^2$ system (3) has the periodic solution
$$
                X_*=\frac L{\sqrt M}>0,\qquad Y_*=\frac p{j^2\sqrt M}.
$$
Indeed $Y_*'=PX_*$ and $X_*'=B_{j^2}Y_*$ by $L'=pt(M-p')/L$. Integrate (3) and complete the square with this solution to get
$$
\begin{split}
 0&=\oint \left(\frac{|X'|^2}{B_\lambda}+P|X|^2\right)dx\\
  &=\oint\left(\frac{1}{B_\lambda}-\frac{1}{B_{j^2}}\right)|X'|^2dx
       +\oint\frac{X_*^2}{B_{j^2}}|(X/X_*)'|^2dx .
\end{split}
$$
No derivative of $p'$ is needed since $X'/B_\lambda=Y$ is continuously differentiable. Both $X$ and $X/X_*$ must be constant. A constant $X_*$ would give $Y_*=0$, hence $p=0$ everywhere, impossible for a compact immersion by the farthest-point test in R1684. Thus $X=Y=0$, contradicting $c\not\equiv0$.

This proves a sharper local requirement at some point on the meridian,
$$
           j^4p'\ge\lambda t M^2 .
$$
Since $Mt>j^2$ it gives $p'>\lambda M/j^2$, hence
$p^2+p'>\lambda+(1-\lambda/j^2)p^2\ge\lambda$. As $\lambda\ge 2j-1$, the theorem follows including its strict endpoint.

## A physical tube

On the reference torus write the convex meridian as $(r(s),z(s))$, $R=\max r$ and $\rho=D/10$ for its full diameter $D$. Opposing points give $R\le5\rho$. Put $q=|z_s|=\sqrt{1-p^2}$.

Where $r_{ss}>0$ the meridian bends toward its convex interior, so its inward unit normal has positive radial component $q$. Its curvature is at most $1/\rho$ since it is a normal section. Thus $r_{ss}\le q/\rho$. An interior ball of radius $\rho$ tangent there has center at cylindrical radius $r+\rho q$, using a limit from below if necessary. The whole solid lies in the cylinder of radius $R$, so $r+\rho q+\rho\le R$. Consequently
$$
          p^2+r r_{ss}\le1-q^2+(4-q)q=3-2(1-q)^2\le3 .
$$
The remaining latitudes have $p^2+r r_{ss}\le1$. This proves the geometric case. The argument allows flat intervals. It imposes no restriction on an infinite angular tail.
