# R2982. A necessary change of the Gauss map at four actual poses, without fixing the in-plane rotation

For each time in the table let $F$ be R2151 and $g$ its original initial metric. A $C^2$ immersion $Z$ with relative metric error $\le10^{-11}$ and $\|Z-F\|_\infty\le .000137$ cannot satisfy both
$$
 \|n_Z-n_F\|_\infty\le10^{-6},\qquad
 \|dn_Z-dn_F\|_{\infty,g}\le10^{-11}
$$
for the material orientations. This allows arbitrary in-plane rotation. In particular the original prescribed Gauss map in R2930 has to change even without its convex restriction.

**Angular test.** Use R2934 with $W$ the isometric polar frame of $dF$. At the following binary64 shoulder labels the directed bounds are $|k|<2\cdot10^{-11}, |D|<2$ and the stated lower bounds on $10^9|p|$.

Time|Radius|Angle|Lower
---:|---:|---:|---:
.015225383132953851|1.4210026645781832|.5252444305638411|1.0740
.637884375|1.5497400099145375|.758765372643248|.4150
.986|1.5210477157409956|.8797297142624525|.1915
1|1.0758092879894159|1.067488561051126|.3621

Indeed in the initial Gram-Schmidt frame compute $C=((dF)^TdF)^{-1/2}\mathrm{II}_F$. The test gives $\operatorname{tr}C$, the Euclidean norm of $(C_{11}-C_{22},C_{12}+C_{21})$ and $C_{12}-C_{21}$, up to signs as in R2934. The program evaluates the true repaired power series with directed balls. For the small trace use the last column of each output row, also enclosed within $10^{-7}$, namely
$$
 .99999999999\,(10^9|p|)-16000|k|-.005001|D|.
$$
More directly subtract this column from the preceding one to get $11527|k|$ with error below $2\cdot10^{-7}$. The printed differences have modulus below $5\cdot10^{-10}$, proving the trace bound.

These inequalities, with $10^{-13}$ added to the upper bounds and subtracted from the unscaled lower bounds, hold on the next $10^{-40}$ radians at fixed radius. Here is a deliberately loose check. Each chart derivative column has trigonometric degree 57 and norm below 1.554 by R2159. The entries of $(F_x\times F_q)\cdot F_{ij}$ have degree at most 171 and norm below 20 by R2245. Thus angular derivatives of these numerators are below 3421 by Bernstein. Dividing by the area element $>.05187$ gives $|\partial_q\mathrm{II}_{ij}|<10^6$ since the area derivative is below 280. The initial Gram-Schmidt change $T$ has norm below 5 and derivative below $10^6$ by normalizing first one column and then its orthogonal complement, each of length above .22777. For $U=dF\,T$, the singular values lie in $(.999,1.001)$ by R2292. Differentiating the square root via its Sylvester equation gives $\|\partial_q(U^TU)^{-1/2}\|<10^8$. These bounds give derivatives below $10^{13}$ for the entries of $C$.

Rotate $W$ by the shortest rotation of the two normals to get the frame for $Z$. The restriction of the rotation to the old plane followed by projection back differs from the identity by at most $|n_Z-n_F|^2/2$. Since $dn_F$ is tangential with norm below 3.024, the R2934 matrix $B$ changes by less than $1.2\cdot10^{-11}$ in operator norm. Each scalar $p,k$ therefore changes by less than $2.4\cdot10^{-11}$ and the new $|D|<2.01$. Equation (1) of R2934 with $\rho<5.001\cdot10^{-12}$ now forces $|\cos\theta|<.34$ throughout the arc. Consequently the projection of $Z_q$ along the fixed unit direction $v$ of the starting $F_q$ has modulus below $.35|F_q(\mathrm{start})|$. This uses R2292, the singular bounds on $dZ$, the $10^{-6}$ rotation and $\|\partial_q F_q\|<89$.

**Contradiction by finite chords.** No modulus of $dZ$ is assumed. Let $\gamma$ be any unit-speed geodesic of the moving metric of $F$ starting in direction $v$, and put $V(s)=(Z(\gamma(s))-Z(\gamma(0)))/s$. For $0<s\le.01$,
$$
 1-3\cdot10^{-9}-4s^2\le |V(s)|\le 1+3\cdot10^{-9}.
$$
Indeed the two metrics compare in length to within $3\cdot10^{-9}$ by R2292. The old chord is at least $s(1-2s^2)$ since the old unit tangent changes at speed below 3.1. Project onto its initial direction and integrate. The minimizing intrinsic length for $Z$ is at least this chord times $1-3\cdot10^{-9}$ and at most $s(1+3\cdot10^{-9})$. Its minimizing geodesic has ambient curvature below 3.1 by the assumed normal derivative bound, so the same projection proves the estimate. The two consecutive half chords have speeds at most $1+3\cdot10^{-9}$. The parallelogram identity then gives
$$
 |V(s/2)-V(s)|<.00011+3s .
$$
At $s=.01$ the distance of $V$ from $v$ is at most $.0274+.0155$ by position closeness and old curvature. After 134 halvings it is still below $.12$.

Set $s=.01/2^{134}$ and advance the angle by $h=s/|F_q(\mathrm{start})|<10^{-40}$. The old endpoint is within $10^3s^2$ of $F(\gamma(s))$ by the angular second derivative and curvature estimates. Intrinsic distance is at most twice this bound by projecting their chord to the old surface of reach at least .3308. Thus the new endpoint divided difference by $s$ differs from $V(s)$ by less than $3000s$. Its projection on $v$ exceeds $.87$, contradicting the integrated angular estimate.

[Run 49005616005 source](https://github.com/Rogerhu12/math-research-public/commit/122ea5d448ac10d8a461ee2608fe58e69ebe5f70), part 0 with the pinned R2151 inputs. Report SHA-256 `354f4fcd1de2f5acfab2d458800f9e02fdf823776093400419497fb5688f32ff`.
