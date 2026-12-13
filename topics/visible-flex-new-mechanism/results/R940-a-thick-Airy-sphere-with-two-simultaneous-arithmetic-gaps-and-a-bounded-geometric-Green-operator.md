# A thick Airy sphere with two simultaneous arithmetic gaps and a bounded geometric Green operator

**Proved.** There is a closed $C^2$ rotational sphere of diameter below $4.4$ and reach at least $.55$ for the [fixed principal operator formulation](R940-a-fixed-principal-operator-for-the-moving-belt-and-a-separate-inverse-for-the-material-angles.md), with a simple curvature zero on each half. The coordinate inverse there has $|\sin(j\gamma)|\ge c/j$ for all positive even frequencies. Simultaneously the geometric operator has exactly one resonant positive even frequency, $j=2$, in the reflection class. This resonance is simple under a change confined to the positive profile. The other geometric modes have a uniform $L^2$ inverse for the second-order inhomogeneous equation with the regular polar boundary condition. An estimate for the kernel gives additional decay away from the curvature zero on the positive side.

A critical point of the construction is the first correction to the Airy phase. Its order is exactly that of the lower bound for the angular divisors. We separate it by an integer congruence. The resulting inverse here is for the rotational linearization. The nonlinear closed matching and a macroscopic motion remain open.

## The reference sphere

Use
$$
  \alpha=(\sqrt{89}-9)/2,\quad
  \gamma=\pi\alpha/2,\quad a=(3\gamma/2)^{2/3},\quad
  \sigma=8/5,\quad .8606005<T<.8606006.
$$
In terms of the $x$ coordinate in the [rotational transfer equations](R940-a-thick-sphere-with-one-transverse-waist-resonance-and-a-uniform-gap-for-every-higher-even-mode.md), set
$$
      t=\sigma x-a,\qquad B(x)=\sigma^2\min(t,T),\qquad x\ge0 .
$$
Thus the negative optical length is $\gamma$, independently of $T$. Use $F(t)=f(x)=1/R$ and denote ordinary $t$ derivatives by primes in this proof. On $[-a,T]$ the profile equation is $F''=t F$, $F(-a)=1$, $F'(-a)=0$. The height is $Z(t)=G(t)/(\sigma F(t))$, where $G$ solves the same equation with initial pair $(0,1)$, since $FG'-F'G=1$. After $T$ the profile is the ellipsoid of the rotational proof with
$$
 q=\sigma\sqrt T,\quad
 L=(F(T)^2-F'(T)^2/T)^{-1/2},\quad
 M=L^2/q,\quad z_c=Z(T)-F'(T)M/(\sqrt T F(T)).
$$
Here the slope at $T$ gives $F'(T)>0$ and the ellipsoid center is below the joining latitude.

To specify $T$, let $Y_j''=j^2t Y_j$, $Y_j(-a)=1,\ Y_j'(-a)=0$. Put
$$
                 m_j(T)=Y_j'(T)+j\sqrt T Y_j(T).                          \tag{1}
$$
This is the regular polar condition, since beyond $T$ the admissible mode decays as $\exp(-j\sqrt T(t-T))$. In particular the same equation holds for the scalar in (6) of the fixed principal operator result at the rotational reference, after the constant rescaling from $x$ to $t$. The homogeneous waist condition there is $p'(-a)=0$.

The [integer interval script](../scripts/r940_certify_the_shape_and_low_modes_of_the_Airy_sphere_with_two_arithmetic_gaps.js), run with Node and no dependencies, verifies
$$
 \begin{aligned}
 -3.549\cdot10^{-9} &<m_2(.8606005)<-3.548\cdot10^{-9},\\
  1.4865\cdot10^{-8}&<m_2(.8606006)<1.4866\cdot10^{-8},\\
      .1708 &<Y_2(T)<.1709,\qquad
       m_j(T)\ne0\quad(4\le j\le38,\ j\text{ even}).
 \end{aligned}                                                           \tag{2}
$$
The last line holds on the entire closed interval. Since $m_j'=j\sqrt T m_j+jY_j(T)/(2\sqrt T)$, there is exactly one zero of $m_2$ there and it is transverse. Fix $T$ at that zero. For a second way to tune this mode, keep the joining station and terminal slope fixed and add $\lambda b(t)$ to $t$ in the profile equation on a compact positive subinterval, with $b\ge0$ smooth and not identically zero. The mode equation becomes $Y_j''=j^2(t+\lambda b)Y_j$ there. At $\lambda=0$ the derivative of the Wronskian $Y_2\dot Y_2'-Y_2'\dot Y_2$ in $t$ equals $4bY_2^2$ (dot denotes $\lambda$ derivative). Consequently
$
         Y_2(T)\dot m_2(T)=4\int bY_2^2\,dt>0 .
$
This tuning does not move the optical length of the negative belt or the curvature zero.

Here are the certified enclosures for the profile, again on the full interval:
$$
 \begin{gathered}
 .639393<a<.639394,\qquad .340847<\gamma<.340849,\\
 .913<F(0)<.915,\quad -.202<F'(0)<-.200,\\
 .830<F(T)<.831,\quad .108<F'(T)<.109,\quad 1.174<Z(T)<1.175,\\
 1.484<q<1.485,\quad 1.215<L<1.216,\quad .995<M<.996,\quad
                       1.034<z_c<1.035.
 \end{gathered}
$$
For these tests and (2) the script uses the two fundamental power series at $t=0$, with coefficients $c_{n+3}=j^2 c_n/((n+3)(n+2))$. It inverts their initial matrix by the Wronskian. At $|t|\le1$ both the series tail and its differentiated tail beyond degree 240 are bounded by twice the first omitted majorant in the respective series with step three, since each ratio there is below $1/20$ for $j\le38$. All arithmetic used for the assertions is outward interval arithmetic with integer endpoints in units of $2^{-224}$. The starting $\pi$ interval is verified by Machin's identity and the alternating series. Roots are enclosed by integer bisection.

On $[-a,0]$ positivity follows by integrating $F''=t F$ up to a possible first zero using $0\le F\le1$ and $1-a^3/3>0$. Thus $F$ decreases to $F(0)$. On $[0,T]$ it is bounded below first by the initial tangent $.913-.202t>.73$, then by $.913-.202t+.73t^3/6>.81$. Convexity bounds it above by $.915$. The part below the ellipsoid therefore has distance from the origin at most $\sqrt{.81^{-2}+1.175^2}$. On the ellipsoid use
$$
           \sqrt{L^2+z_c^2/(1-M^2/L^2)}<2.19 .
$$
The absolute meridian and angular normal rates are bounded by $1.7$. Indeed the meridian rate before zero is bounded by $\sigma^2 a$ and on the positive ramp by $\sigma^2 T\cdot .915^3$. The angular rate there is at most one. On the ellipsoid use $q^2/L^3$ for the larger rate. The profile reflects in the waist with two continuous derivatives, and the join at $T$ has two continuous derivatives since $B$ is continuous. The same signed normal layer proof as for the rotational transfer sphere gives reach at least $.55$: each layer is a graph of positive radius over its height away from its two poles, height is strictly increasing along the meridian and radius at fixed height strictly increases with signed offset. The pole heights extend in both directions as the signed offset increases. This proves the claimed geometric bounds.

## Two angular estimates

For $j=2m$ take the nearest integer $n$ to $m\alpha$. The nonzero integer $n^2+9mn-2m^2$ has absolute value at least one. Factoring it gives
$$
     \|m\alpha\|_{\mathbb R/\mathbb Z}
          \ge 1/(m\sqrt{89}+1/2),\qquad
                 |\sin(j\gamma)|\ge 2/(m\sqrt{89}+1/2).                 \tag{3}
$$
For the other denominator, we need the shifted phase. For each $j\ge40$ even take
$$
              r=j\gamma-\pi/4-\pi n,\quad |r|\le\pi/2,
       \qquad \lambda=\frac7{72\gamma}\in(.285,.286).
$$
We claim
$$
                |j\sin r+\lambda\cos r|>.075 .                          \tag{4}
$$
If $|j\sin r|>1$ this follows by the triangle inequality. Otherwise $|r|\le1.01/j$. Put $u=4n+1,\ v=2j$, so $u-v\alpha=-4r/\pi$. The integer
$$
      P=u^2+9uv-2v^2\equiv1\pmod4
$$
then satisfies
$$
        jr=-\frac{\pi P}{8\sqrt{89}}+
                     \frac{2r^2}{\pi\sqrt{89}} .
$$
The closest candidates to $8\sqrt{89}\lambda/\pi$ in that residue class are $5,9$. Their distances in the scaled expression give $|\lambda-\pi P/(8\sqrt{89})|>.0767$ using the above bounds on $\gamma$ (or $\lambda>.285$ and $\lambda<.286$). The second term for $jr$ is less than $.00005$. Replacing $jr$ by $j\sin r$ and $\lambda$ by $\lambda\cos r$ costs at most $(1.01/6+.286/2)(1.01/40)^2<.00021$. This proves (4).

## The Airy phase with error on the entire high tail

We give the details of the oscillatory estimate. Define a real Airy solution
$$
       A(v)=\frac1{2\pi}\int_{\mathbb R+i h}
                  \exp(i(\zeta^3/3+v\zeta))\,d\zeta,\qquad h>0 .
$$
The horizontal Gaussian decay for $h>0$ gives independence of $h$ by contour translation and $A''=v A$ by integration of the $\zeta$ derivative. Reflection in the imaginary axis gives reality. For $v>0$ take $h=\sqrt v$ and put $\tau(v)=2v^{3/2}/3$. The modulus on that line is $e^{-\tau(v)}\exp(-\sqrt v(\operatorname{Re}\zeta)^2)$. In particular for $v\ge1$
$$
 \begin{aligned}
  |A(v)|+|A'(v)|/\sqrt v&\le C v^{-1/4}e^{-\tau(v)},\\
  |A'(v)+\sqrt v A(v)|&\le e^{-\tau(v)}/(2\pi\sqrt v).                   \tag{5}
 \end{aligned}
$$
The second bound uses the remaining factor $i\operatorname{Re}\zeta$ in the integral.

For the negative argument we first need only the leading term. As $v\to+\infty$,
$$
 \sqrt\pi\,v^{1/4}A(-v)=\sin(\tau+\pi/4)+o(1),\qquad
 -\sqrt\pi\,v^{-1/4}A'(-v)=\cos(\tau+\pi/4)+o(1).
$$
For a direct justification, move the contour to the real line for both integrals in the improper sense. At real part $\pm R$ the vertical end integrals are $O(R^{-2})$ and $O(R^{-1})$, respectively, by the factor $\exp(-y(R^2-v)+y^3/3)$ at height $y$ as $R\to\infty$ with $v$ fixed. Substitute $\zeta=\sqrt v\,s$, with large parameter $v^{3/2}$ and phase $s^3/3-s$. Outside small neighborhoods of $\pm1$, integration by parts after smooth cutoff costs $O(v^{-3/2})$ in the rescaled integral, for either amplitude $1$ or $s$, since the differentiated amplitude divided by the phase derivative in this integration is integrable. At either point use a smooth local parameter $y$ with derivative one at the center for which the phase minus its critical value is $\pm y^2$. Such a parameter follows by factoring the double zero. The constant amplitude gives $\sqrt\pi\,v^{-3/4}e^{\pm i\pi/4}$ times its value and the critical exponential. This Gaussian integral follows by damping the oscillatory quadratic integral and passing to zero damping, with tails bounded by one integration by parts. Removing its cutoff costs $O(v^{-3/2})$. The remaining compactly supported amplitude vanishes at the center, so dividing it by $y$ and integrating by parts also costs $O(v^{-3/2})$. Adding the two critical values $\mp 2/3$ with the respective factors gives the two stated asymptotics.

Let $W(\tau)=-\sqrt\pi\,v^{-1/4}A'(-v)$. The Airy equation gives
$$
          W''+W=\frac{7}{36\tau^2}W,\qquad
          W'=-\sqrt\pi\,v^{1/4}A(-v)-W/(6\tau)
$$
where the primes of $W$ are in $\tau$. Thus for $c=7/36$,
$$
        W(\tau)=\cos(\tau+\pi/4)+
          c\int_\tau^\infty \frac{\sin(s-\tau)}{s^2}W(s)\,ds .
$$
Successive integration has $n$-th bound $(c/\tau)^n/n!$ on the leading cosine, with the same bound times a constant on the bounded remainder. In the first correction replace $W$ by that cosine. The nonoscillatory term is $-c\sin(\tau+\pi/4)/(2\tau)$, and the other term is at most $c/(2\tau^2)$ by integrating the double frequency by parts. Terms beyond this cost at most $c^2 e^{c/\tau}/(2\tau^2)$. Hence
$$
  \left|W(\tau)-\cos(\tau+\pi/4)+
                 \frac7{72\tau}\sin(\tau+\pi/4)\right|
                          <.118/\tau^2\qquad (\tau\ge13).                \tag{6}
$$

To include the actual polar condition, use the independent solution $D''(v)=vD(v)$, $D(0)=0,D'(0)=1$. Independence follows since a nonzero decaying solution cannot have zero value at zero, by integrating $A A''=vA^2$ on $[0,\infty)$ using (5). Set
$$
 \begin{aligned}
         U&=j^{2/3}T,\qquad V=j^{2/3}a,\\
         R_j(v)&=A(v)+\eta_j D(v),\\
         \eta_j&=-\frac{A'(U)+\sqrt U A(U)}{D'(U)+\sqrt U D(U)} .
 \end{aligned}
$$
The denominator is at least one, by convexity and positivity for $U>0$. On $0\le v\le1$ the function $D(-v)$ is negative except at zero and $|D'(-v)|\le1$. For example $-D(-v)$ starts with derivative one and, while positive and increasing, has derivative at least $1-v^3/3$ by twice using the equation. For $v\ge1$ the quantity $E(v)=D'(-v)^2+vD(-v)^2$ satisfies $E'\le E/v$, so $|D'(-v)|\le\sqrt{2v}$. By (5),
$$
    j\sqrt\pi\,V^{-1/4}|\eta_j D'(-V)|
       \le\frac{j V^{1/4}}{\sqrt{2\pi U}}\exp(-\tau(U)) <.00001
                  \quad(j\ge40),
$$
since $\tau(U)>.53 j$ and the upper bound decreases there. Now $\tau(V)=j\gamma$. By (4) and (6),
$$
          j\sqrt\pi\, V^{-1/4}|R_j'(-V)|
             >.075-\frac{.118}{40\gamma^2}-.00001>.049 .                 \tag{7}
$$
Indeed the absolute value of the leading pair in (6) times $j$ is exactly the left side of (4). The function $R_j(j^{2/3}t)$ satisfies the right condition in (1), so (7) excludes every high mode. Together with (2) it proves the claimed simple kernel, and (3) gives the simultaneous arithmetic bound for the angle change.

## A uniform Green estimate on the full interval including zero

For each even $j\ge4$ let $G_j$ be the Green function on $[-a,T]$ of
$$
         p''-j^2 t p=F,\qquad p'(-a)=0,\qquad p'(T)+j\sqrt T p(T)=0 .
$$
Set
$$
          w_j(t)=(|t|+j^{-2/3})^{-1/4},\quad
          \Phi(t)=\tfrac23 (\max(t,0))^{3/2}.
$$
For $l,m\in\{0,1\}$ and $t\ne s$ one has
$$
 \begin{aligned}
 j^{-l-m}|\partial_t^l\partial_s^m G_j(t,s)|
  \le C w_j(t)w_j(s)
       \left[j^{-1} e^{-j|\Phi(t)-\Phi(s)|}
                      +e^{-j(\Phi(t)+\Phi(s))}\right].                   \tag{8}
 \end{aligned}
$$
The mixed derivative is estimated off the diagonal here. A distributional derivative would also include the diagonal jump.

For the proof use the bounds, for $v\ge1$ and $H=A,D$,
$$
    |H(-v)|+|H'(-v)|/\sqrt v\le C v^{-1/4},\qquad
    |D(v)|+|D'(v)|/\sqrt v\le C v^{-1/4}e^{\tau(v)} .
$$
To see these simultaneously put $Z=v^{1/4}H(\pm v)$. Then $Z_{\tau\tau}=\pm Z-5Z/(36\tau^2)$. The negative sign has bounded free evolution for the pair $(Z,Z_\tau)$; for the positive sign the free Euclidean operator norm is $e^{\tau-\tau_0}$ in forward time from $\tau_0$. Variation of constants, dividing by this exponential in the positive case, gives a bounded factor $\exp(\int_{2/3}^\infty 5/(36s^2)\,ds)$. This proves the estimates. At $U\ge1$, the Wronskian $A(0)$ and (5) imply
$$
          |A(0)|\le C U^{-1/4}e^{-\tau(U)}
                      (D'(U)+\sqrt U D(U)).
$$
Thus $|\eta_j|\le C e^{-2\tau(U)}$. On $0\le v\le U$ the decaying estimate (5), with $1+v$ in the powers at small $v$, holds for $R_j$ as well.

Define the left solution by
$$
             L_j(v)=D(v)-\frac{D'(-V)}{R_j'(-V)}R_j(v).
$$
The absolute coefficient of $R_j$ is at most $Cj$ by (7) and the finite tests. The Wronskian of $L_j,R_j$ in $t$ under the rescaling $v=j^{2/3}t$ has magnitude $|A(0)|j^{2/3}$. The Green formula takes $L_j$ at the smaller argument and $R_j$ at the larger, divided by that signed Wronskian. In the scaled variables each factor without the coefficient has bound $C j^{-1/6} w_j(t)$ times its respective exponential $e^{\pm j\Phi(t)}$. The same bound holds for each $t$ derivative after division by $j$, because $j^{-1/3}(1+j^{2/3}|t|)^{1/2}$ stays bounded. The product with $D$ gives the first term of (8) and the product of two $R_j$ factors gives the second.

Since $w_j$ has uniformly bounded $L^2$ norm on this interval, (8) implies
$$
               \|p\|_{L^2}+j^{-1}\|p'\|_{L^2}\le C\|F\|_{L^2}.            \tag{9}
$$
The norm of the diagonal inverse in $L^2(dt\,dz)$ on the indicated modes is therefore bounded, as is the same inverse with any number of angular derivatives measured on both sides. In particular sufficiently small bounded terms of order zero in the scalar equation, with projection to these modes, can be absorbed by iteration. In the actual geometric problem the companion variable, mean and resonant equations, coordinate changes and the positive-side match must still be treated together.
