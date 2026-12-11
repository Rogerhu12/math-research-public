# R1972. One global Gauss chart for both balanced physical shoulders

**Status.** Proved on both entire R1808 endpoint shoulders for the full balancing bracket, with the actual marked material directions.

Write $X$ for either analytic R1808 boosted endpoint, $g=X^*e$, and orient the upper shoulder by $N=(X_q\times X_x)/|X_q\times X_x|$. For every $0\le x\le16/5$, every material angle, $b=.004$, and $d\in[.00000176,.00000668]$, one has
$$
 (X_q\times X_x)\cdot X_{qq}< -7.14894\,10^{-7}.
$$
The material central inversion identifies the two closed shoulders, with the induced outward normal on each. Thus both endpoint tensors share one strictly negative angular coefficient $n=N\cdot X_{qq}$ on the whole marked domain. This includes the actual total-mean-curvature balancing root. The nearer-to-flat endpoint directions by the waist are included.

### Actual polynomial and directed sign

Use the meridian quantities of R1808/R1964, with $r$ the radius, $a=.332\,rh$, $v=.332\,hw/L$, and $z$ the original meridian height. Set $u=\cos q$, $w=1-u^2$, $c=\sqrt{1+b^2+d^2}$, $A=(c+d)r$, $B=(c-d)a$, $p=2u^2-1$. Apply the same determinant-one ambient linear map $(X_1,X_2,X_3)\mapsto(\sigma X_1,X_2,(X_3-bX_1)/\sigma)$ with $\sigma=\sqrt{1+b^2}$. Its output coordinates are $(H,\sin q\,Y,Z)$, given by
$$
\begin{array}{c|ccc}
 &H&Y&Z\\ \hline
+ & Au+Bu^3-2bv p & r-aw & z+vp\\
- & Au-Bu^3 & r+aw & z-vp+2bBu^3/(1+b^2).
\end{array}
$$
Let $D=uY-wY_u$, $E_H=-uH_u+wH_{uu}$, and define $E_Z$ the same way. Direct differentiation gives the unnormalized second form numerator as the single polynomial
$$
 H_x(wD_uZ_u-E_ZD)+wY_x(E_HZ_u-E_ZH_u)+Z_x(E_HD-wD_uH_u).
$$
This computation preserves the original scalar triple product, including its sign.

The four native words divide the full closed $x$ interval equally. Each takes the entire closed $d$ bracket, both signs, and $-1\le u\le1$. The 170-bit meridian enclosure at each initial $x$ step of length $1/640$ comes from the original R1600 directed march. On each angular leaf substitute $u=u_0+(u_1-u_0)y$ before forming the polynomial. If $c_k$ are the power coefficients in $y$, the degree-$l$ Bernstein coefficient with index $i$ is $\sum_{k\le i}c_k\binom{i}{k}/\binom{l}{k}$. The range lies in their interval convex hull. Closed children are only needed when the parent fails the strict sign test, in which case angular or actual meridian interval subdivision is used. The four verified leaf counts were 7,320, 5,142, 3,517 and 2,801. Their largest outward upper bounds were respectively $-7.14894\,10^{-7},-5.56566\,10^{-5},-6.49906\,10^{-5},-.00066309$. Every box was decided.

### Interpolation on the original metric

Write the original coordinate coefficients as $(h,m,n)=(\mathrm{II}_{xx},\mathrm{II}_{xq},\mathrm{II}_{qq})$, with $\Delta=K\det g=hn-m^2$. For the two endpoints interpolate $m,n$ affinely in time and put $h=(\Delta+m^2)/n$. This defines smooth second forms on the entire real shoulder, on one fixed metric, satisfies Gauss exactly and hits both endpoint tensors. It gives the R1820 waist tensor at *every* phase. Indeed, $X_x$ there is one fixed vertical vector and $m=0$. The two endpoints have the same horizontal speed $v_0$ and the actual waist prescription interpolates the horizontal tangent heading derivative affinely, so $n=-v_0\vartheta_q$ interpolates affinely as well. Gauss supplies the prescribed $h$. The interior Codazzi equations and the true cap trace are further requirements for a physical development.

### Reproduction

Use `.github/workflows/larger-6b811939-osc-frozen-metric.yml` at each indicated revision. Run 48837422677 at `9c75939c40f8f875fc4beaa78d7f5490bfd9b662` tested four closed $d$ brackets and 32 common directions by ambient vector enclosures. It left 16,858 to 16,870 undecided cells per bracket. The four out-of-tree ZIP SHA256 values in section order are 8dc429d7a3882f98b5ca0570b5cb8ef500c3d866cab6f797a1c159a8f1583aca 196a5fa492ff62ec1117a457159d4e53cfb3fbcbb0e81e5d542efdfae0da1d54 80e60e3a9dd5b4cb4c70f7c08b9caf80137a5a4783d0d15523cf62b3730d5025 52f9f81a29af012c8718c942c3c88da59c655b2f25264f7efe8253862ad14810. The polynomial proof is run 48839813192 at `8ba01384a585966ff1fe07e8e0f102081f6733a0`. The four ZIP SHA256 values in section order are b8bdb53adef348f46e3ffe7259a3d362c0cb86dc649162729b81408f296987fb fa6fda1b8c05ec5ca5b1c6698abf8cd6aa4a343426f938315a8ed9b82b2d3d24 9725bfed4f06df3f915cf1724a34b03455c8d13d81339b18482491501a2c641b 2811fa37bd4fd40864a78adf5868c71656fb81d8de63e0028a99162769bd0831.
