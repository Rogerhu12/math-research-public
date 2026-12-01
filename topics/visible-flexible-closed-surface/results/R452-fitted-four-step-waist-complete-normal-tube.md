# R452. The four-step fitted R447 waist has a complete normal tube

Fix the complete material metric $g$ with SHA-256 `b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db`. Use the R447 four Frenet disks and their prescribed time-dependent motions, with the four-step fitted exterior defined below. The resulting $C^2$ closed family $Y_h$, $0\le h\le\pi/3$, satisfies

$$
D=\operatorname{diam}Y_0<3.687449916231,\qquad
\inf_h\operatorname{reach}Y_h\ge 59/160,\qquad
\delta_{\rm mat}>.18831791086,\qquad \delta_E>0.
$$

Consequently $\inf_h\operatorname{reach}Y_h/D>.10000135$ and $\delta_{\rm mat}/D>.05106995$. For this same family and this same prescribed metric,

$$
 .00443581215<\sup_{h,p}\big\|g^{-1/2}(I_{Y_h}-g)g^{-1/2}\big\|_{\rm op}<.005541727645 .
$$

The lower bound identifies the remaining error of this finite field. Its wholly payable geometry supplies a physical starting family for work on the metric.

## The physical field

The exterior is the R418 cooriented `13b7ec9a` position with a Cartesian, 16-span, degree-five radial B-spline additive position field, equator knot multiplicity three and all real angular Fourier slots through 13. The actual solver accepted four steps, successively with coefficient digest prefixes `30437bd9`, `3690a152`, `902d9c42` and `8ac9e49a`. The final coefficients have SHA-256 `8ac9e49a0b6ce3a146817e7a418dd76bacf3f397897d4b31f7d9825e51a65e4a`. The NPZ archive is `ad723dcf526ca963ad34e5c0d4090e916e42d93f0922e2bdd4dc40d4446d13e0`. The exterior at phase $h$ is $R_hY_0(s,u-h)$. Its two open ends have the original zero correction in position and both derivative orders.

The function `3f95_root_r447_complete_family.py` mounts this exterior against the R447 local definitions. Its reference manifest hashes to `2416877783d4f22116c0a7aa5e58bd174e5070bcc38579c7fc00b902e44df3ea` and the resulting physical family to `0d57aa078722ddc8b0f5c5e89859d3dfbf16a02efdbdd091d932ac515743f0ad`. Four changing exterior charts, the two original fixed inner walls, and both planar collars give the full torus. Each collar includes its actual R447 local replacements. Their four disks have centers at radius $1.01$, support radius $.0099$, and core radius $.0031$. They lie strictly between $r=1$ and $r=1.02$, before either active flat chart begins. On the disks the native fitted exterior is the uncorrected plane in the formula of [R447](R447-four-locally-movable-frenet-marks-and-closed-refinement.md). The entire changed-position and target definition of each disk is consequently identical to R447. All original chart seams and both boundaries of each local transition match through two derivatives. The phases covered by rotating the active exterior range over the full circle in material azimuth; each of the four disks has its own R447 motion.

## Four exterior charts

The calculation evaluates both halves of the angular circle on both outer walls and both active flat annuli. The original R395 implicit root, its two primitive functions and the actual B-spline/Fourier coefficients supply the six spatial vectors $p,V,U,A,M,L$. Each vector is formed in the rotating orthonormal cylindrical frame, with its basis derivatives included. The arclength on an unfinished primitive cell uses the true speed enclosure. From $n=\pm(U\times V)/|U\times V|$ with the outward sign on each chart, write $I=(E,F;F,G)$ and $II=(n\cdot A,n\cdot M;n\cdot M,n\cdot L)$. Both leading principal minors of both forms $(267/100)I\pm II$ have strictly positive lower endpoints.

Put $a=69/80,\ b=59/160,\ \rho=|p_{xy}|$ and $W(p)=(\rho-a)e_\rho+ze_z$. For each accepted cell the directed consumers enclose the following quantities.

| Exterior quantity | Whole bound |
|---|---:|
| Minimum of four two-sign Sylvester tests | $>.00045674594$ |
| $W(p)\cdot n$ | $>.37999085865$ |
| $a(p_xn_y-p_yn_x)^2/(\rho-b)^3$ | $<.061553009$ |
| $|p|^2$ | $<3.399321721177$ |
| $\rho$ and $p\cdot e_r(u)$ | both $>1.01999972039$ |
| Ambient material second derivative as defined below | $<3.528707334$ |

The angular cell counts on **each half-circle** are 192, 384 and 768. At radial denominators 1000, 2000 and 4000 the newly paid radial rows number 7798, 372 and 64. Only the two children of each unpaid row enter the next stage. The remaining rows number 202, 32 and zero respectively. Their exact union has radial weight $7798/1000+372/2000+64/4000=8$, one unit for each chart and half-circle. The consumer evaluated 1,740,288 angular/radial boxes including parents. The degree, Cartesian positions and signed test functions have the same extrema after the native rotation at every phase.

For the derivative bound let $s$ denote bare meridian arclength, keeping the local angular scale $r$ fixed at the point of evaluation. The consumer bounds
$$
H_{\rm ext}=\max(|Y_{ss}|,|Y_{uu}|/r^2)+|Y_{su}|/r .
$$
It uses $Y_{ss}=A/s_v^2-Vs_{vv}/s_v^3$ and $Y_{su}=M/s_v$. This estimate bounds the norm of the ambient second derivative on every unit material direction in the local frame $(ds,r\,du)$.

## Gluing and the two-sided normal tube

The fixed inner walls are the original R395 inner profiles at every time ($y\in[-1,0]$, $r=1+3y/4+y^6/5\le1$, $|z|<1.2$). Their squared norm is below $2.44$, their absolute curvatures are below $100/37$, and R395 supplies $W\cdot n>.3877488$, $\rho>.4304575$ and an offset factor below $.064920$ even with radius $.370$. On the fixed planar collar outside the disks $r\le1.02,\ |z|<1.2$, the curvatures vanish, the normal is vertical, and $W\cdot n=|z|>1.19$.

On each actual replaced disk [R447](R447-four-locally-movable-frenet-marks-and-closed-refinement.md) gives $|p|^2<2.51$, $\rho>.999$, $W\cdot n>1.18$, and the two-sided offset transversality for the same $a,b$. Its curvature bounds are $200/81$ on the core and $.431214$ on the transition. All these local tests apply to the physical maps and derivatives used here. In particular the exterior squared-norm bound dominates the remaining pieces, giving the displayed bound on $D$.

For completeness write $p_s=p+sn$, $\rho_s=|(p_s)_{xy}|$, $C(s)=W(p_s)\cdot n$ and $J=p_xn_y-p_yn_x$. Differentiation gives $C'(s)=1-aJ^2/\rho_s^3$. The lower bounds for $\rho$ keep $\rho_s>0$ for $|s|\le b$. The offset factor bounds give $|C'|\le1$ and $C(s)\ge C(0)-b>0$ on all pieces. Thus every normal offset avoids the generating circle, is regular by the curvature bounds, and is transverse to the radial fibers of the two-angle projection
$$
 (\arg(p_x+ip_y),\ \arg(\rho-a+iz)).
$$
At $s=0$ the exterior can be linearly deformed to the original axisymmetric meridian without hitting either singular set, since both ends of the homotopy have positive radial component exceeding $a$ in the same material frame. The disks can be deformed to their planes keeping $|z|>1.19$ and $\rho>.999$. The two inner walls are fixed. The meridian winds once about $(a,0)$. The regular projection of each compact connected offset torus is therefore a one-sheeted covering. On a fixed fiber its radial coordinate has positive derivative with respect to $s$ since $C(s)>0$ and $\partial_sp_s\cdot n=1$. All offsets are disjoint and each is embedded. Nearest points on the compact surface lie on normals. These facts give $\operatorname{reach}\ge b$ across the complete closed family.

## The material and image displacements

Use the six equatorial material angles $j\pi/3$ at the two endpoint phases. For every triple of labels compute its three-point centered RMS radius
$$
 s(P)=\sqrt{\tfrac19\sum_{i<j}|P_i-P_j|^2}.
$$
For any rigid motion, including every reflection and every translation, $|s(P)-s(Q)|$ is no greater than the RMS residual of the three labeled points and hence no greater than their greatest residual. This follows by centering in the product Euclidean space and applying the reverse triangle inequality. At the true equatorial knot, the consumer uses rational de Boor recursion on all literal coefficients and intervals for $\sqrt3$ and both original equatorial radii. Taking the largest certified separation over all triples gives
$$
 \delta_{\rm mat}\ge23539738857934463829323/125000000000000000000000>.18831791086 .
$$
No proper-rotation registration or fixed holding region is required for this bound. In the two endpoint images the four centers remain distinguished by the four second-form Hölder exponents $j/6$ of R447. The rest of the surface is locally $C^{2,1}$. The chord between the distinguished upper and lower centers at argument zero changes by $33/16000000$. The two compact images cannot be congruent. Compactness of $O(3)$ and boundedness of relevant translations give $\delta_E>0$.

## Reproduction and fixed-metric error

Use the scientific tree `6d55be2871df407a00e9e37df26efad55166dd0c` for the geometry and runner `1c8327a7d6da8750da1bba1235e7c944b91b120d`. The actual workflow was `8d9c6013f26b261a8ee38af3fe5b73878768d784`. From the topic's `scripts` directory run the following commands in one temporary working area.

~~~sh
python 3f95_short_waist_cooriented_full_xyz.py --spans 16 --degree 13 --steps 8 --rad 33 --angles 74 --out /tmp/actual16.npz
python 3f95_root_r447_complete_family.py --parent /tmp/actual16.npz --reference-out /tmp/actual-reference.json
python 3f95_r262_actual_r447_exterior_geometry.py --exterior /tmp/actual16.npz --rad 1000 --angles 192 --arc 16000 --levels 5
~~~

Run `46605043742`, job `142495581222`, regenerated the stated archive, manifest and physical identity; its geometry-consumer source SHA-256 is `aedd434cf74d4e4d488dc2aed2c195b362b8f29e7523fcc0a1551a48aee0aade`. The full decoded job log has SHA-256 `a0e3f032864a9eba287dc78f58c4d966db59c239a61538e82743e6793d8319fb`.

The independent native metric comparison in run `46598153422`, job `142472356462`, bound this exact exterior archive and R447 manifest. Its correlated first-form consumer made 200,448 tests, with a true native lower witness above $.00443581215$ and whole exterior upper bound $.005541727644311877$. On the inner walls and marked plateaus the metric error is zero, and on each transition it is below $5.791136\,10^{-7}$. The native rotations and the azimuth-independent prescribed exterior metric give the stated complete error on $g$ at all phases. The comparison made there to an additional 756-coefficient field is a separate physical instance. The bounds in this result apply to the four-step native family itself.
