# Which parts of the perpendicular crossing can be used on a periodic strip?

**Proved.** For the [exact crossing](./R940-an-exact-two-way-crossing-for-perpendicular-goursat-and-translation-bends.md) the material row through the center cannot be continued all the way around as a periodic row of the same separated bending law. For an arbitrary row of a periodic strip there is a planar closure test followed by three moment conditions. The conditions only use reference data. They apply to smooth angle data without requiring a right angle or either of the two plane symmetries. They point to changing the coordinate family or the curvature law before the first complete return.

## The planar curve and its full frame must close

Use (5),(6) of the crossing, with the same conventions for $U,\alpha,\theta,p,E,JE,N$. Assume smooth periodic coefficients for $u$ of period $D_*$ at fixed $v$, and a strictly positive gap $d(u)=b(v)-a(u)$. In particular $p>0$ and $0<\theta<\pi$. The second form coefficient divided by $p$ is
$$
             k(t,u)=k(0,u)\sqrt{(1+t b)/(1+t a(u))}.
$$
All that is required for the first test is this law on the row and the $u$ part of (6), together with $X_u=pE$. Suppose **framed position closure** holds for $t$ in a neighborhood of zero. A common rigid positioning of the initial frame in that interval is immaterial. Write
$$
         \omega(u)=\int_0^u U(x)\,dx,\qquad
         Z(u)=\int_0^u p(x)(\cos\omega(x),\sin\omega(x))\,dx .
$$
Then
$$
                 \omega(D_*)\in2\pi\mathbb Z,\qquad Z(D_*)=0.      \tag{1}
$$
Indeed $s=-t/(1+t b)$ rewrites the multiplier as $(1+s d)^{-1/2}$. For every $s\ge0$ the frame and position solutions from a fixed initial frame are real analytic in $s$ locally, by the uniformly convergent iterated integrals of a linear system on the compact row, also on a small complex neighborhood. Thus the closing equalities continue along the whole positive real axis. As $s\to+\infty$, $k$ tends uniformly to zero. The limiting frame has fixed normal, the planar tangent turns by $\omega$, and the position is $Z$. This proves (1) without assuming an immersed surface at the limiting parameter.

In particular even a large change of the two profiles away from $v=0$ cannot complete the row in the original crossing if $Q(0)=0$ is retained, since then $U\equiv0$ along the row. More generally if the range of $\omega$ has width $w<\pi$ the limiting displacement is at least $\cos(w/2)\int p$. And a closed row always requires $\int|U|\ge2\pi$. For a nonzero total turn this follows from (1). At zero total turn a closed tangent path must run through an angle range at least $\pi$ and back, by the same projection test.

## The first nontrivial position response

Now assume the row has the crossing coefficients
$$
 U=\frac{m Q\phi\sin\theta}{n d},\qquad n_u=\frac{mQ\phi\cos\theta}{d},
 \qquad k(0,u)=\frac{m\phi\sin\theta}{\sqrt d},
$$
where $m,n>0$ and $Q=Q(v)\ne0$. Define the signed weight
$$
               w_2(u)=U(u)n(u)^2 .
$$
One has three simultaneous moment conditions
$$
                    \int w_2=0,\qquad \int w_2 Z=0                 \tag{2}
$$
over the complete period. In particular the positive and negative parts of $w_2$ have equal positive masses and their planar barycenters coincide. Both signs of $\phi$ are required, even on a row where the other principal data are free.

For the proof put $s=\epsilon^{-2}$. Use the signed analytic continuation
$$
              k=\epsilon \frac{m\phi\sin\theta}{\sqrt d\sqrt{d+\epsilon^2}}.
$$
The frame and position close at and near $\epsilon=0$ by (1) and the preceding analytic identity. Write a dot for the derivative in $\epsilon$ at zero. Set $h=n/Q$, so $\dot k=U h$ and $h_u=\dot k\cot\theta$. Prescribe variation of the initial frame by keeping $E(0)$ fixed and rotating the other vectors so that $\dot N(0)=h(0)JE(0)$. The unique linearized solution along the entire row satisfies
$$
                 \dot E=0,\quad \dot N=h JE,\quad
                 (JE)^{\displaystyle\cdot}=-h N.
$$
Indeed $(hJE)_u=h_u JE-hU E=\dot k(\cot\theta JE-E)$, and the two terms in the derivative of $E_u=U JE+kN$ cancel. The third identity follows by orthonormality.

Let $w=\ddot E\cdot JE$. Since $\dot E=0$ one has $\ddot E\cdot E=0$. In the flat frame $(JE)_u=-U E$, and
$$
 w_u=U\big(\partial_\epsilon^2(JE)\cdot JE\big)+2\dot k\,h
       =-U h^2+2U h^2=w_2/Q^2 .
$$
Periodicity proves the scalar identity. Twice differentiating the position period and projecting into the limiting plane gives $\int p w JE=0$. In that plane this is a right-angle rotation of $\int w\,dZ=0$, hence $\int Z\,w_2=0$ by integration by parts.

There is also a necessary variation of $n$ in the nonzero-turn case. If $0<l\le n^2\le L$ and $\omega(D_*)=2\pi j$ with $j\ne0$, the first identity in (2) gives
$$
             (L-l)\int |U|\ \ge\ 2\pi |j|(L+l).
$$
This follows by subtracting the midpoint of $[l,L]$ from $n^2$. It excludes constant $n$ and a turn of just one sign. For a whole regular periodic strip with the full scalar law, $Q$ cannot vanish anywhere, and $b'=2Q\psi$ therefore forces $\psi=0$ at any interior extremum of $b$. The transposed conditions hold around the other direction. None of these tests forbids leaving that law at a seam, passing through a singular net on a regular surface, or changing the topology of the coordinate pattern.
