# An endpoint-normal bound for short paths and the clipped four crossings

**Proved.** Cutting off the most tilted part of the [round trip](./R940-four-complete-rigid-meridional-annuli-on-a-moving-tilted-waist-through-a-round-member.md) is insufficient even well beyond removal of its [first short-chord violation](./R940-a-two-mark-test-on-the-round-trip-requires-releasing-one-of-the-two-registered-arcs.md). With reach at least $.25$ and the data below, a second point pair forces common relative error above $24$ ppm whenever the high plateau has $2.4\le k\le3.341$, and above $260$ ppm for $k\ge3$ in that range. In particular this tests the proposed replacement of the $.015$ terminal inclination by $.0162$, with the same switch geometry. At $.0162$ the first test by itself would pass at radius $.263$ ($.1678363<.1678836$). This stronger test uses only two positions and two normals in one pose and a chord in another. The other material points are free.

## A scalar estimate incorporating both ends

Suppose a plane section joining two points of a surface is a graph of height $z$ over their chord of length $D$, with $|z''|\le M$. Put $w=|z'(D)-z'(0)|/(MD)$, so $0\le w\le1$. Then the intrinsic distance is at most
$$
          D+\frac{M^2 D^3}{2}\left(\frac{(1+w)^3}{48}-\frac{w^3}{12}\right).       \tag{1}
$$
For the proof let $p(x)=z'(Dx)/(MD)$ on $[0,1]$. This function is 1-Lipschitz and has integral zero. If its range is $[a,b]$, write $L=b-a$, $m=(a+b)/2$ and $I$ for the interval between the endpoint values. Each level between $a,b$ must be crossed at least twice apart from the interval $I$, on which one traversal is required. Specifically for any continuous nonnegative $\varphi$,
$$
 \int_0^1\varphi(p(x))\,dx\ \ge\ 2\int_a^b\varphi(y)\,dy-\int_I\varphi(y)\,dy.
$$
Split the path at occurrences of its minimum and maximum, and use a primitive of $\varphi$ on each of the three subpaths and $|p'|\le1$. With $\varphi(y)=(b-y)(y-a)$ on the range this gives
$$
 \int_0^1 p^2\le -ab-L^3/3+\int_I\varphi(y)\,dy
 \le (1+w)L^2/4-L^3/3-w^3/12 .
$$
We used $-ab=L^2/4-m^2$ and centered the interval of length $w$ to maximize its integral. Maximize the cubic at $L=(1+w)/2$ and use $\sqrt{1+z'^2}\le1+z'^2/2$ to obtain (1). The expression in parentheses is increasing for $0\le w\le1$.

## A section forced by the two normals

Take the near pose to be the round member with $k=\sqrt{1-.95^2}$. Use the material points of the earlier test now at
$$
                 \sigma=.041,\qquad v=-.0328,\qquad \phi=v/R ,
$$
where $R=.267$. Restore the seam before angular distance $.04$ from the axis. The following formulas also specify the test independently of that construction. Use its position vectors
$$
   X=(0,R\sin\phi,R(1-\cos\phi)),\qquad
   Y=(b,-\alpha A,-k A)
$$
with $\alpha=.95$, $l=\sqrt{\alpha^2+k^2}$, $b=\sin(l\sigma)/l$ and $A=(1-\cos(l\sigma))/l^2$. The unit normals with the chosen sign at the two points are
$$
   N_X=(0,-\sin\phi,\cos\phi),\qquad
   N_Y=(kb,-k\alpha A,1-k^2 A).
$$
The formulas use the tangent along the same side of the axis in both poses. Put $D=|Y-X|$, $e=(Y-X)/D$, and let $n$ be the normalized projection of $N_X+N_Y$ onto $e^\perp$. Set $j=e\times n$. Direct substitution gives
$$
 \begin{gathered}
 .05200064<D<.05200065,\quad N_i\cdot n>.998,\quad |N_i\cdot j|<.053,\\
 -.03187< -N_X\cdot e/(N_X\cdot n)<-.03186,\qquad
 .03386< -N_Y\cdot e/(N_Y\cdot n)<.03387 .
 \end{gathered}                                                        \tag{2}
$$
Here and below the sine and cosine series through degree 16 with absolute errors below $1/17!$ and direct square-root bounds by squaring suffice.

We justify that these numbers suffice on **any** closed $C^2$ completion of reach at least $.25$. Use the plane spanned by $e,n$ at $X$. Its intersection starting at $X$ is a regular graph initially, by (2). Track it in positive chord direction up to projected coordinate $D$, and for now stop also if arclength reaches $1.08D$. Along it the unit normal varies with speed at most $4$ in arclength, by the curvature bound from reach. Hence $|N\cdot j|\le .053+4(1.08D)<.279$. The absolute curvature of the plane curve is at most $4/\sqrt{1-.279^2}<4.17$, since projecting its acceleration onto the surface normal gives normal curvature and the projection factor is $\sqrt{1-(N\cdot j)^2}$. If $\theta$ is the graph tangent angle then $(\sin\theta)'$ in projected coordinate is signed plane curvature. Thus
$$
                     |\sin\theta|\le .034+4.17D<.252 .
$$
In particular the graph continues regularly, with length less than $1.08D$ to the target coordinate. Compactness of the surface and transversality justify the continuation. Its endpoint differs from $Y$ only by a multiple of $n$ of magnitude at most $1.08D$. The normal-chord inequality at $Y$ requires any nonzero such difference to have length at least $2(.25)(.998)$. Therefore the endpoint is $Y$.

Now use the nearer end in arclength to bound $|N\cdot j|$ by $.053+4(.54D)<.166$, then the nearer end in projected coordinate to bound $|\sin\theta|$ by $.034+2D/\sqrt{1-.166^2}<.141$. It follows that
$$
             |z''|\le 4(1-.166^2)^{-1/2}(1-.141^2)^{-3/2}<4.19.
$$
Using $M=4.19$ in (1), we have $w<.303$ by (2) and the intrinsic distance is below $.05205468$.

## A whole range of alternative inputs

In the other pose take the same expression for the chord with $2.4\le k\le3.341$. Its length is increasing in $k$ on this interval. Indeed
$$
 D_k^2=2A(1+\alpha R\sin\phi+kR(1-\cos\phi))+2R^2(1-\cos\phi).
$$
Using $A=\int_0^\sigma(\sigma-u)\cos(lu)\,du$ gives $A>.49\sigma^2$ and $|A_k|\le k\sigma^4/12$. The positive coefficient $R(1-\cos\phi)>.002$ then proves the assertion by differentiation, with the parenthesis multiplying $2A$ below $1.04$. At $2.4$ the chord exceeds $.05205602$, and at $3$ it exceeds $.05206836$. Dividing respectively by $.05205468$ gives ratios larger than $\sqrt{(1+\epsilon)/(1-\epsilon)}$ at $\epsilon=.000024$ and $.000260$. This proves the claims.

The bound does not concern the case of a redesigned meridian, materially later restoration of the moving seam, or a different occupation of the intermediate poses. In particular it is the locations and normals at the marked points that need changing. No high derivatives of the narrow transitions enter the inequality.
