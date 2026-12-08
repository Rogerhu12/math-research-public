# The actual exact nineteenth closed waist is strictly convex

**Status: proved.** This concerns precisely the exact primitive definition and four retained binary controls in [the complete waist certificate](R940-the-exact-closed-nineteenth-waist-and-its-position-primitives-have-a-complete-continuous-certificate.md), without a new fit or reintegration. In particular it supplies the convex-section hypothesis of [the radius-.965 moving-panel theorem](R940-the-unchanged-circular-seat-carries-the-moving-panel-through-radius-0965-on-a-convex-periodic-waist.md). The complete bare cap tube is still a separate requirement and has not passed.

## Uniform positive curvature

Let $s_0$ denote the strong-quarter length and $v=(s/s_0)^2$. Its unchanged base angle has derivative
$$
\frac{d}{ds}\left[s\{1-\tfrac2{25}(1-v)^6\}\right]
=1-\tfrac2{25}(1-v)^5(1-13v)\ge .92
\qquad(0\le v\le1).
$$
The four retained angle coefficients $a,b,c,d$ satisfy the rational bounds
$$
|a|<.004878,\qquad |b|<.001036,\qquad
|c|<.000578,\qquad |d|<.000191.
$$
These follow directly from the saved exact binary coefficients
$ .0048775762126470786,\ .0010355415303406517,\
-.000577768267180874,\ .00019015436204441118$.

The first compact angle is $a s(1-(s/.48)^2)^8$ on its support. Its derivative has magnitude at most $17|a|$. For the second write $q=4u(1-u)$, $u=(s-.36)/.76$; its angle is $(b/5)(2u-1)q^8$, so the derivative magnitude is at most $34|b|/(5\cdot.76)$. The other two are $c q^8$ and $d q^8$ on intervals of lengths $.47$ and $.45$ and have derivative magnitudes at most $32|c|/.47$ and $32|d|/.45$. All these estimates include endpoints; the extensions by zero have the stated derivatives there. Thus, throughout the strong interval,
$$
\begin{split}
|\theta'(s)-\theta'_{\rm base}(s)|
&\le17(.004878)
 +\frac{34(.001036)}{5(.76)}
 +\frac{32(.000578)}{.47}
 +\frac{32(.000191)}{.45}\\
&<.146,\qquad \theta'(s)>.774 .
\end{split}
$$
The transition curvature is the specified logistic interpolation between $1$ and $1/300$ and remains in $[1/300,1]$. The final circular segment has curvature exactly $1/300$. Consequently every point of the exact quarter has positive curvature, with the global lower bound $1/300$.

## Convexity and the exact panel geometry

The exact primitive has
$$
\Gamma'(s)=(-\sin\theta(s),\cos\theta(s)),\qquad
\theta(0)=0,\quad \theta(q)=\pi/2,\quad \theta'>0.
$$
Its two coordinates strictly decrease and increase, respectively, through the open first quadrant from $(A,0)$ to $(0,B)$. The two prescribed reflections therefore give a simple closed unit-speed curve. The tangent makes exactly one turn and its direction is strictly monotone. For any fixed nonzero planar vector $u$, the derivative of $u\cdot\Gamma$ has precisely two zeroes, one maximum and one minimum. Each supporting line thus meets the curve at one point, and the bounded planar region is strictly convex. This also proves the claim without presupposing global convexity from a finite curvature sample.

The already enclosed halfwidth is
$$
1.0224382153596518 < B < 1.0224382153596523,
$$
so $1.014<B<1.04$. The reflected weak arcs have radius exactly $300$ and each has length $6.20$. The panel centers range over $[-2,2]$ and its support radius is $1.04$, hence its entire support lies within the same unchanged weak arc since $2+1.04<3.10$. The retained hard product cylinder contains $|y|\le27/25$, because its binary height $1.08$ is at least that rational value.

Accordingly all these fixed-waist prerequisites of the existing moving-panel theorem hold for this exact physical curve. Applying the theorem still requires an actual complete bare reach bound $r_0\ge.943$; neither this convexity proof nor a set of passed cap boxes supplies that missing global hypothesis.

## Source identity and remaining scope

The exact curve was fixed by native run **48111746142**, trigger
**956aa29b53d54738bbcbc6376130778394f7244d**, source blob
**7a5add6e7cc084c3d9304ad9f3fbe6867fdce321** and configuration SHA-256
**e644e3a777c8d624861873b89a0fcfc1e18182fbced34a30001fa9e76fec0ceb**.
The retained primitive table has SHA-256
**06a3eaff339310bd6cc213b337636152b18c66b56328f3ac8cf39c63b82bea98**.
The proof above uses only its exact angle definition, controls and already certified halfwidth, and performs no old scientific calculation again. It makes no claim of a common metric or of completion.
