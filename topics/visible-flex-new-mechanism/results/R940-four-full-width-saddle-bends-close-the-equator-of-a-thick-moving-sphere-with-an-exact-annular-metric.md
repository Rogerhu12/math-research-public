# Four full-width saddle bends close the equator of a thick moving sphere with an exact annular metric

**Proved.** There is a continuous $C^2$ family of closed embedded spheres with
$$
        D_0<9.98,\qquad {\rm reach}\ge1,\qquad
        \delta_{\rm mat}>.305 D_0,\qquad \delta_{\rm E}>.019 D_0.
$$
Both changes hold at the final time. The sphere contains a complete annulus with **one exact metric** throughout the motion. Its middle geodesic has length $20.4$, the transverse width is $3.8$, and its area exceeds $77.52$. Four strict saddle rectangles of length $3.55$ alternate with four moving rigid plates of length $1.55$ around the circle. The straight interfaces have vanishing second form. This construction keeps the large motion on the same exact annulus while providing sufficient room for the rest of a thick closed surface.

The two complementary disks are geometric fillings. Their metrics vary, and the construction does not give a closed isometric motion. The transition used to preserve the annulus is also part of those complementary disks.

## 1. Closed middle curve

Write $l=3.55$, $b=1.55$, $P=4(l+b)=20.4$. Around a circle of arclength $P$ alternate bends of length $l$ and plates of length $b$. On each bend use its own arclength $x\in[0,l]$,
$$
        d=x(l-x),\qquad f(x)=\left(\frac{d}{d+10^{-12}}\right)^2,\qquad
                     I=\int_0^l f(x)\,dx .
$$
The turn angles of the four bends, in order, are
$$
     \alpha,\quad\pi-\alpha,\quad\alpha,\quad\pi-\alpha,\qquad
       \alpha=(1-t)(\pi-.002)+t\, .17,\quad 0\le t\le1 .
$$
Give each bend curvature its turn times $f/I$ and the straight pieces curvature zero. The curvature is $C^1$, even about the middle of each bend and periodic under $P/2$. Its integral over half the period is $\pi$. Integration of the unit tangent therefore closes a centrally symmetric plane curve $\Gamma_t$, which we center at the origin. The curve is convex and simple. Indeed for each starting tangent the signed inward normal projection of the rest of the curve first increases then decreases back to zero, with equality only on the same straight face. Its two axes of reflection pass through opposite bend midpoints.

We have $l-I<5\cdot10^{-6}$ by keeping $10^{-6}\le x\le l-10^{-6}$, where $d>3.549\cdot10^{-6}$ and $1-f\le 2\cdot10^{-12}/d$. In particular the plane curvature is below $1/1.12$. The convex region enclosed is a sum of a centrally symmetric planar convex set with a disk of radius $r_*=1.12$. For a direct verification use the support function
$$
                  h(\phi)=\tfrac14\int_0^P
                       |\sin(\nu(x)-\phi)|\,dx,
$$
where $\nu$ is the outward normal angle and $x$ now denotes arclength around the full loop. This follows by total variation of the projection onto direction $\phi$. Subtracting the constant $r_*$ replaces $dx$ by the nonnegative measure $dx-r_*\,d\nu$, so the difference remains a support function by the same integral of segment supports. Thus the planar diameter is bounded throughout by
$$
                    D_p\le 2r_*+P/2-\pi r_*<8.922 .                         \tag{1}
$$
All inward parallels at distances $0\le d_0<r_*$ are simple with normal parameterization $\Gamma_t-d_0 N_t$, where $N_t$ is the outward plane normal. Their support functions are $h-d_0$, as is seen either from the disk sum or by integrating the tangent with speed factor $1-d_0\nu'$. Outward parallels work in the same way. These level curves are disjoint at different distances.

## 2. The axial data

For a profile with a larger turn $a=\pi-\beta$ on one pair and a smaller $\beta$ on the other, denote the distances to their respective midpoints by $A,B$. Replacing $f/I$ by $1/l$ changes the integrated angle on each bend by at most $\pi(l-I)/I<5\cdot10^{-6}$. Hence the errors in $A,B$ on a quarter period are each below $.00003$, since the tangent at the starting midpoint agrees and each half-bend has the same total turn as before. For the constant rates the two integrals are
$$
 \begin{aligned}
      A_*&=(l/a)(1-\cos(a/2))+b\sin(a/2)+(l/\beta)\sin(\beta/2),\\
      B_*&=(l/a)\sin(a/2)+b\cos(a/2)+(l/\beta)(1-\cos(\beta/2)).
 \end{aligned}
$$
Here the larger turn starts the quarter at its midpoint, with the initial tangent along the other axis. Inserting the two endpoint values gives
$$
 \begin{array}{c|cc}
       \beta&A&B\\\hline
       .002 &(4.454,4.455)&(1.133,1.134)\\
       .17  &(4.410,4.411)&(1.397,1.398)
 \end{array}                                                              \tag{2}
$$
For example one can use $\sin(a/2)=\cos(\beta/2)$, $\cos(a/2)=\sin(\beta/2)$ and the alternating sine and cosine series through degree ten with the first omitted term bounds and $3.14159265<\pi<3.14159266$.

## 3. Shared metric through the four bends

Take the [full-width saddle construction](R940-a-full-width-saddle-bend-between-two-straight-flat-edges-with-exact-plate-poses-and-thirty-eight-percent-motion.md) on each bend with $p=4$, $L=l$, transverse coordinate $y$, and one positive $\epsilon$ small enough for all four strips through $|y|\le1.91$. Its middle data here are
$$
           k=\text{turn}\cdot f/I,\qquad m=0.
$$
They meet the hypotheses since $k/d^2$ has a uniform positive lower bound and is smooth up to each endpoint. The frames and positions of both end plates of every bend are exactly those of the product surface $\Gamma_t\times[-1.91,1.91]$. Thus the four strips with the shared plates close with the original labels, with no discrepancy of either position or derivatives. The full closed annulus converges in $C^2$ to that product as $\epsilon\downarrow0$, uniformly over time.

Keep the exact metric on $|y|\le1.9$. On the plates it is Euclidean, and on the bends it is
$$
           H^2 dx^2+dy^2,\qquad H=1+\tfrac12\epsilon^2 y^2 d^6 .
$$
It has area strictly above $3.8P$. On $1.9<|y|<1.91$ interpolate the difference from the product using a fixed smooth cutoff equal to one near the inner end and zero near the outer end. This gives the exact product near the geometric filling, with a perturbation tending to zero in $C^2$. No common metric is claimed in this interpolation.

## 4. Geometric disk fillings and all normal layers

First close the unperturbed product. Put $y_0=1.91$, $r=1.03$. At its top use a quarter turn parametrized by arclength $u$ and tangent angle $\varphi$ from vertical. Set $\varphi(0)=0$, and take $\varphi'$ to ramp linearly from zero to $1/1.04$ over $.005$, stay constant, and ramp linearly down to zero over the last $.005$ of $0\le u\le u_f=1.04\pi/2+.005$. Then $\varphi(u_f)=\pi/2$. Put
$$
     d_0'=\sin\varphi,\qquad h_0'=\cos\varphi,\qquad d_0(0)=h_0(0)=0 .
$$
Both final values $d_f,h_f$ lie in $[1.04,1.045]$. Indeed subtract the integral with weight $1.04\varphi'$ and use $\int(1-1.04\varphi')=.005$. The new part and its exterior unit normal are
$$
        X=(\Gamma_t-d_0 N_t,y_0+h_0),\qquad
                      N=(\cos\varphi\,N_t,\sin\varphi).
$$
Fill the remaining inward parallel by its planar disk. Reflect at height zero for the other end. These joins are $C^2$ since $\varphi'$ is continuous and zero at the endpoints, $\Gamma_t$ is $C^3$ and the last inward parallel is regular.

For completeness, the planar disks can have continuous material charts preserving the exact angular labels of the joining curve. Continue the last straight normal lines slightly inside each disk, with $d_0$ increasing at speed one and height constant. In the plane, the moving collars $\Gamma_t(x)-(d_f+v)N_t(x)$ for $|v|$ small are $C^2$ coordinate charts on their images, with time derivative also $C^2$ in space. Take their time velocity in moving planar coordinates, multiply by a smooth cutoff in $v$ equal to one near zero and zero near the ends, and extend by zero in the plane. The resulting $C^2$ flow carries the initial planar disk to the required disk and respects these charts near its boundary. This supplies a fixed sphere of labels and continuous $C^2$ dependence.

For $|\lambda|\le r$ the signed normal layers in the quarter turn have inward distance and height
$$
            d_\lambda=d_0-\lambda\cos\varphi,\qquad
                  Y_\lambda=y_0+h_0+\lambda\sin\varphi .
$$
All inward distances are below $r_*$, since $d_0+r\cos\varphi$ is nondecreasing with final value $d_f$. The meridian speed factor is $1+\lambda\varphi'>0$, the longitudinal factor is positive by (1) and the curvature bound, and height increases up to the final plane. At a fixed height above $y_0$ in the open turning portion,
$$
                 \left.\frac{\partial d_\lambda}{\partial\lambda}
                                  \right|_{Y_\lambda}=-1/\cos\varphi<0 .
$$
The allowable values of $\lambda$ at this height form an interval cut out by $Y\le y_0+h_f+\lambda$. Thus different layers give strictly nested planar parallels. At equality the layer is a full inward disk and all layers of larger $\lambda$ at that height lie outside its boundary. The product part and its displaced levels occupy $|Y|\le y_0$ and are already separated by the planar parallels. This proves that the full signed normal map through $[-r,r]$ is an injective immersion, including all joins.

In particular the layer at $-r$ lies horizontally in the planar parallel at inward depth $r$, including its interior, and vertically between $\pm(y_0+h_f-r)$. The original diameter is at most that of this inner layer plus $2r$, hence
$$
            D\le\sqrt{(8.922-2r)^2+4(y_0+h_f-r)^2}+2r<9.93 .                \tag{3}
$$

The perturbed spheres from Section 3 converge in $C^2$ on the whole fixed material sphere, uniformly in time. Their signed normal maps through $[-1,1]$ consequently converge in $C^1$. They stay injective immersions for all times and sufficiently small $\epsilon>0$. Indeed any collision with different limiting labels contradicts the limiting injectivity, and collisions with coincident limiting labels are excluded by uniform local invertibility in fixed charts. This gives the reach bound since any nearest point at distance below one is a normal foot. The diameter is below $9.98$ by (3).

## 5. Two motion tests on the closed surfaces

Opposite material midpoints of the first and third bend on $y=0$ change half their chord from the initial $A$ to the final $B$. By (2) the change exceeds $4.454-1.398=3.056$, giving the marked assertion on the whole sphere.

For the unmarked comparison use the minimum width, which changes by at most twice the Hausdorff distance under any rigid alignment. At the initial time the short-axis width of the unperturbed sphere is $2B$ since all added planar curves are inward parallels. Thus the perturbed sphere has minimum width less than $2.27$ for small $\epsilon$. At the final time the four marks in (2), with both signs, occur on the unperturbed product at each height $|y|\le1.9$. Their convex hull contains the product of a disk of radius
$$
                      AB/\sqrt{A^2+B^2}>1.33
$$
with that interval. The perturbed minimum width is consequently greater than $2.65$ for sufficiently small $\epsilon$. This gives unmarked distance greater than $.19$, hence greater than $.019D_0$, at the same time as the marked test.
