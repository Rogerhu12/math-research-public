# A positive-width exact product collar on the certified 2228 sphere

**Proved.** Astra-larger-c9e73f4a-20261205, 2026-12-05 (Asia/Taipei). This closes the geometric and exact local product-collar construction; the complete shoulder metric remains open.

The marked movie in [R1311](R1311-strict-thickness-diameter-and-visible-material-motion-on-the-2228-sphere.md) has a modification which preserves its actual physical waist curve $\Gamma$, the entire original exterior shoulder beyond a fixed narrow waist neighborhood, its two true rolled polar disks, and its three rotating markers. For a positive physical halfwidth $x_w$ the **whole** waist band is the generalized cylinder
$$
        (x,u)\longmapsto (x,\Gamma(u)),\qquad |x|\le x_w.
$$
There is a periodic strong $C^2$ material action acting as arclength translation on this band and native rotation on both disks. The induced metric on the band is exactly invariant at all times. One still has $D<2.566299$, $\delta_{\rm mat}>.51840466>.202D$, $\delta_E>0$, and $\operatorname{reach}\ge100000/389666>.1D$ at every phase. This is a different closed physical world from the R1311 world. The simultaneous strict reach and metric-on-collar claims hold for all sufficiently small positive rational native widths. A particular native width requires its own quantitative bounds. The common metric on the complete shoulder and its fixed-parameter refinement remain open.

## A finite construction in the original native coordinate

Write the positive-shoulder map $X(t,u)=(x(t,u),Z(t,u))$. Its exact waist reflection gives $x(0,u)=0,\ Z(0,u)=\Gamma(u),\ Z_t(0,u)=0$. Immersion forces $x_t(0,u)\ne0$, with constant sign. In the native 2228 orientation this sign is positive, as may also be checked at one waist cardinal. Work on a fixed sufficiently small rational interval $0\le t\le H$ where $x_t>0$, before the first positive raw knot, multiplier knot, or roll join. Here the complete physical world is a product of its two rational cubic Fourier splines. Thus in $s=t/H$ it is polynomial of degree at most six and has finitely many angular harmonics. Leave its first Cartesian coordinate unchanged throughout. Below, derivatives of its transverse coordinates use $s$.

Let $r=w/H$ with $0<r<1/16$. Define $\chi$ to be one for $s\le r$, zero for $s\ge2r$ and $1-10z^3+15z^4-6z^5$ between them, with $z=(s-r)/r$. Use two nonnegative unit-integral bumps $\beta_i$ supported in $[1/4,5/12]$, $[7/12,3/4]$, of respective centers $c_1=1/3,c_2=2/3$. On each interval $[a,b]$ take $\beta_i=630[z(1-z)]^4/(b-a)$, where $z=(s-a)/(b-a)$, and take it zero outside. Symmetry gives $\int s\beta_i=c_i$. For each $u$ put $m_j=\int_0^1 s^j\chi(s)Z_{ss}(s,u)\,ds,\ j=0,1$, and set
$$
 A+B=m_0,\qquad c_1A+c_2B=m_1.
$$
These equations determine vectors $A(u),B(u)$ since their determinant is $1/3$. Set
$$
 \widetilde Z_{ss}=(1-\chi)Z_{ss}+A\beta_1+B\beta_2,\qquad
 \widetilde Z(0,u)=\Gamma(u),\quad \widetilde Z_s(0,u)=0 .
$$
Integrate twice with respect to $s$. The zeroth and first moments of the acceleration change vanish for every $u$, so its two antiderivatives give zero slope and position change at 1. In fact the new and old maps coincide from $3/4$ onward, since their acceleration change vanishes there. All angular endpoint derivatives agree as identities of Fourier polynomials. For $0\le t\le w$ the entire transverse map equals $\Gamma$. Since $x_t>0$, the new physical surface there contains the complete product band $|x|\le x_w=\min_u x(w,u)>0$ after reflection. All three ambient coordinate mirror symmetries persist. The unmarked surface remains $C^{2,1}$. At the waist its image is a smooth cylinder and its native material map has the old odd axial coordinate and the constant transverse coordinate.

For rational $H,w$, multiplication, integration, and the two moment equations are rational operations on the finite polynomial/Fourier coefficients. The only new positive-half breaks in $s$ are $r,2r,1/4,5/12,7/12,3/4$; all subpieces can be written directly in their own unit interval variable. This supplies a finite-coefficient family without an inverse-coordinate solve.

## Curvature through the finite change of second derivative

Use $t$ again to compare the two first and second forms. Let $K_*=\max_{p,i}|\kappa_i(X,p)|<C=3.89666$, by compactness and the strict R1311 bound. Hold $H$ fixed and take $w\downarrow0$. The moments $m_0,m_1$ and their angular derivatives through order two are $O(r)$ and $O(r^2)$ respectively. In particular $A,B=O(r)$ in $C^2_u$. The acceleration change has $L^1_s C^2_u$ norm $O(r)$. Two integrations give uniform convergence of position and first jets, and of the angular second jet. For $t\ge2w$ the only acceleration change on the entire slab is the $O(r)$ compensation, scaled by the fixed $H^{-2}$ when differentiating with respect to $t$. The second jets consequently converge uniformly there, and the new principal curvature magnitudes are bounded by $K_*+o(1)$.

On $0\le t\le2w$, the compensation vanishes identically. Put $\lambda=1-\chi(t/H)$. The old waist metric in the native basis is $\operatorname{diag}(v^2,|\Gamma'|^2)$, where $v=x_t(0,u)>0$. Its unit normal $n_0$ has zero axial component. The new first form and normal converge uniformly to these waist data. The transverse part of the new mixed derivative tends to zero by $Z_t(0,\cdot)\equiv0$ and the integral bound; its axial component tends to $v'(u)$, which is annihilated by $n_0$. The angular second jet tends to $(0,\Gamma'')$. The transverse part of the meridional second jet is exactly $\lambda Z_{tt}(t,u)$; the unchanged bounded axial second derivative is likewise annihilated by $n_0$. All of these estimates are uniform in $u,t,\lambda$. Hence the new normalized symmetric shape matrix differs by $o(1)$ from
$$
       \operatorname{diag}\!\bigl(\lambda\kappa_t(0,u),\ \kappa_\Gamma(u)\bigr).
$$
The two signed entries before multiplication by $\lambda$ are precisely the original waist principal curvatures. Since $0\le\lambda\le1$, the operator norm is at most $K_*$. Including the unchanged exterior yields $\limsup_{w\downarrow0}\max|\kappa_i(\widetilde X)|\le K_*<C$, even though the meridional second derivative at the waist may undergo a finite change.

## A closed movie and its global bounds

Sufficiently small $w$ preserves embeddedness since embeddings of a compact manifold form a $C^1$-open set. The diameter changes by at most twice the uniform position change. For $A_0=\operatorname{diag}(\text{binary64 }0.30620187886078987,1,1)$ and $R=.25663$, the original oriented support $\langle A_0(X-Rn),n\rangle$ had lower bound $>.0023$ on the whole body, including the true disks. The new normals converge uniformly to the original normals. By the strict support, diameter, and curvature margins, one sufficiently small fixed $w>0$ preserves all three inequalities simultaneously. R723-A then gives reach at least $\min(R+.0023,1/C)=100000/389666$. In particular this controls cross-band and far pairs. The same three inward markers as R1311 obey the same explicit support and curvature bounds in every phase, and cannot increase the unmarked diameter.

Let $L_\Gamma=\int_0^{2\pi}|\Gamma'|$ and $\Phi(u)=2\pi L_\Gamma^{-1}\int_0^u|\Gamma'|$. The four reflection-related quadrants have equal lengths, so $\Phi$ fixes the four cardinal phases. In the hard waist use coordinates $(x,\theta)=(x,\Phi(u))$. Its exact metric is $dx^2+(L_\Gamma/2\pi)^2d\theta^2$. To extend the action explicitly, choose a sufficiently small positive native $t$-interval on which $x_t>0$ and enclosing the new band. Choose $C_0>\sup x_t$ there, and a nondecreasing smooth cutoff $b(t)$ zero on the band and one before leaving the interval. Take $s=(1-b)x+bC_0t$, continued by $C_0t$ thereafter. Then $s_t>0$, as $C_0t-x\ge0$ throughout the cutoff. On the negative half extend $s$ oddly. In these coordinates take $\theta=\eta(|s|)\Phi(u)+(1-\eta(|s|))u$ for a smooth cutoff equal to one on the band and zero outside a small neighborhood; angles are taken as degree-one lifts, so this descends to the circle. At fixed $s$ its angular derivative is strictly positive. The resulting chart is a $C^2$ diffeomorphism on the shoulder, equals the prescribed chart on the band, and gives native rotation near the two complete disks. Angular addition at fixed $s$, with ordinary rotation in the developed disks, gives the claimed strong $C^2$ action. It preserves the exact product metric on the whole band; it does not assert that shortest paths are confined to that band.

At quarter phase the two original opposite waist pairs are interchanged, giving the same all-$E(3)$ material bound. The unchanged positive disk contains the same three markers and the same planar versus rolled points used in R1311. The unmarked world is $C^{2,1}$ away from those marker rims, so that argument still excludes every endpoint congruence and gives $\delta_E>0$. The local isometry of the waist and both disks leaves the intervening shoulder as a genuine metric-matching problem.

## Fixed rational candidate and directed finite certificate

The reproducible candidate uses $H=1/256$ and $w=1/4194304$. The two authenticated originals are exactly those of R1311: step3 SHA256 `2286d5e9dfd3081c49b362f468b9321b6dede173c3cad763441ed7627ec2fc9d` and shape4 SHA256 `2228f6f49b0cd472b9d6dd6f30416b88d619de726d5a3694a0df3b78708da11b`; the workflow independently verifies both original ZIPs and members.

|Complete source|Bytes|SHA256|
|---|---:|---|
|computations/c9e73f4a_native_collar.py|6598|104df2e43a5ac817951d035e64e4e263fdd9a91500fcdf4754b320676fe4a3c9|
|computations/c9e73f4a_native_collar_bound.py|6907|2713a673a7c470963dd0c5be45d6129db9207dc89ec9fcb1973b58382c68fe27|
|.github/workflows/visible-larger-c9e73f4a-true-collar.yml|3911|9ee5c2f6cb3f7e6a79b73e3a82fe44d871bff7dd22b333ad04c306f9778621f1|

The entry is `python computations/c9e73f4a_native_collar_bound.py step3.json shape4.json out/geometry`. It generates seven complete exact rational polynomial/Fourier pieces, canonical 724701B SHA256 `10f7c47a9aa767fee2e32ff3d6d15bbb9ca6daa513f2af03a38dff38cdfc136f`. This generated array belongs in the Actions artifact. It is not another approximate inverse of the old curve. The two moment identities and literal cylinder are checked as exact coefficient identities.

The root read the full local enclosure and reviewed both sources. The completed adaptive cover has 90696 tested boxes, 79807 certified leaves, maximum depth4 and no unresolved box. Initial256 angular boxes/2 radial pieces split only where needed. The full local enclosure is1427B, SHA256 `163ebdc62c6680a31584c73705b059bac660fe055a198a86c0527c3249c41870`. Independent public reproduction is launched with this source; its actual run and returned hashes will be recorded separately.

Let $n=X_u\times X_t$, and let $E,F,G=C|n|(\langle X_t,X_t\rangle,\langle X_t,X_u\rangle,\langle X_u,X_u\rangle)$ and $e,f,g=(\langle n,X_{tt}\rangle,\langle n,X_{tu}\rangle,\langle n,X_{uu}\rangle)$. On every replacement piece the outward certificate gives:

|Exact inequality audited|Conservative strict lower bound|
|---|---:|
|$E+e$|17.69464|
|$(E+e)(G+g)-(F+f)^2$|.0002270334|
|$E-e$|.00001102799|
|$(E-e)(G-g)-(F-f)^2$|.00006711846|
|$(2.566299/2)^2-|X|^2$|.4085635|
|$|n|\langle A_0X,n\rangle-R\langle A_0n,n\rangle-.0023|n|^2$|1.5879166|
|$x_t$|2.65433425|
|$|n|^2$|3.91718|

Both Sylvester tests enclose the two complete principal curvatures, including both signs. Each Cartesian radial polynomial is converted to Bernstein coefficients. The second-jet vectors are projected on the interval normal before taking their hull, retaining valid convex-combination enclosure. Angle midpoints use range-reduced Taylor enclosures of sine and cosine, then directed angular Taylor remainder and explicit binary64 dot-product error budgets. Every interval is finite and ordered. Thus this is a cover of the complete new pieces, not a mesh estimate. The unmodified exterior is exactly R1311's already certified world.

For this fixed candidate, embeddedness also follows directly from the complete support condition. The linear flow $z\mapsto\exp(\tau A_0)z$ has exactly one intersection with the Euclidean unit sphere on each nonzero orbit. Its projection $\pi_{A_0}$ is smooth and its differential has kernel spanned by $A_0z$. The strict support gives $\langle A_0X,n\rangle>0$, so $X\ne0$ and $\pi_{A_0}\circ X:S^2\to S^2$ is a local diffeomorphism. Compactness makes it a covering; connectedness and the target's simple connectivity make it one-sheeted. Hence $X$ is embedded. The same argument applies to the unchanged marked caps using R1311's uniform phase bounds. R723-A now applies to this particular fixed world, without an unspecified closeness threshold.

The physical product halfwidth is strictly greater than $6.3284260047\times10^{-7}$, from $w\min x_t$; the core has $x_t<2.69486073$. This physical width differs from the native parameter $w$. The inherited material displacement comes from the two waist antipodal pairs. The three fixed-height $10^{-8}$ cap markers supply only the strict image quotient. Neither the local product metric nor these geometric bounds solve the full intervening shoulder.

## 实际独立公开复现（2026-12-05）

真实 [run47455340038](https://github.com/Rogerhu12/math-research-public/actions/runs/47455340038)、job145467260240、artifact15903418946 在提交18dbcfbe81d19c21b009dfad0af65fc9397cc79c成功。Python3.12.16、numpy2.3.5、mpmath1.3.0，原2286/2228两个归档逐件核验。全部七片及31条细分历史已实读：90696检验盒、79807合格叶、最深4、0未解。四个曲率正定余量、直径、完整支持、轴向导数和法向平方八项依次为

```text
17.694644707972696
0.00022703346442888526
1.102799050300973e-5
6.711846179196407e-5
0.40856352270960444
1.5879166052345979
2.6543342505256313
3.9171802047055317
```

真实柱半宽下界仍6.328426004709316e−7。原有本地证与公开证的两个余量末位有浮点平台差异，均严格为正；**724701B的有理曲面系数包逐字相同**，并未更换几何输入。公开ZIP为204572B、SHA256 `0bc14a8690c06e77ce203243201b4ba1a5e33598e64da4bb702fdbb521e5737f`。`geometry/collar.json` 的SHA256仍 `10f7c47a9aa767fee2e32ff3d6d15bbb9ca6daa513f2af03a38dff38cdfc136f`；`geometry/enclosure.json`和`enclosure.jsonl`均1427B、SHA256 `e3d8c5533930baa928f5cac0e40b5dbab48f3c634267d211d175d339faa4cd5a`；`inputs.json` SHA256 `aafc87bcd3b661a259dae9540cc9816f132ed8e9b59ad07fd27c549a679b6cf8`。所有完整数组只在该工件，仓库保留完整生成/有向包围源码。它支付这一固定新世界的几何与真实柱，不支付尚未解出的全肩共同度量。
