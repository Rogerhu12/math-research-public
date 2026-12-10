# One global rotation gives exact metric rows and sufficient focal and chord rows

Let $F$ be a space immersion of a material surface, let $V$ be a three-component material field, and put $Y_R=F+RV$, using one rotation $R\in SO(3)$ on the entire surface. Fix a positive tensor $g$. For any material direction $v$ with $g(v,v)=1$, write $a=dF(v)$ and $b=dV(v)$. The two signed contributions to the relative Gram error are
$$
\pm\bigl(|a|^2+|b|^2+2a\cdot Rb-1\bigr).
$$
Both are affine functions of $R$. Taking the maximum over points, directions and signs gives the true full spectral error for this orientation. This includes the quadratic metric contribution of the installed field at its actual finite amplitude.

Every affine scalar in $R$ has the form $q^TCq$ for a unit quaternion $q$ and a symmetric real $4\times4$ matrix $C$. For example, its diagonal entries are evaluations at the four standard unit quaternions. Its off-diagonal $(i,j)$ entry is the evaluation at $(e_i+e_j)/\sqrt2$ minus half the sum of the two diagonal entries. For any finite collection of spectral rows $C_i$ and nonnegative weights of sum one,
$$
\inf_{|q|=1}\max_i q^TC_iq \;\ge\;
\lambda_{\min}\Bigl(\sum_i w_i C_i\Bigr).
$$
Every actual quaternion yields the opposite, feasible side of this finite minimax problem. The convex relaxation replaces $qq^T$ by a positive matrix of trace one. A rank-one solution gives a real proper rotation, and a strict relaxation gap may remain otherwise. The lower bound on a subset of the rows is also a lower bound on the full spectral optimum. A finite upper price still requires evaluation on the complete intended domain.

There is compatible finite-amplitude geometry in the same variables. The raw normal $N_R=(F_1+RV_1)\times(F_2+RV_2)$ is affine in $R$, since the two-rotation term is $R(V_1\times V_2)$. For any three pairs of vectors $(a_i,b_i)$ the determinant with columns $a_i+Rb_i$ is affine on $SO(3)$. The zero- and three-rotation terms are constant, and cyclically permuting the triple product moves any two-rotation term into $a_i\cdot R(b_j\times b_k)$. In particular $N_R\cdot Y_{vv}$ and $N_R\cdot (Y_R(p')-Y_R(p))$ are affine, even when $p'$ is far from $p$.

At a fixed actual contact choose a unit reference normal $n$ and positive constants $a_0,b_0$. Put $A(R)=n\cdot N_R$. For a focal direction take $B(R)=|dY_R(v)|^2$ and $C(R)=rN_R\cdot Y_{vv}$. For a directed chord $d=Y_R(p')-Y_R(p)$ take $B(R)=|d|^2$ and $C(R)=2rN_R\cdot d$. In both cases the following four affine inequalities are sufficient:
$$
 A\ge a_0,\quad B\ge b_0,\quad
 a_0B+b_0A-a_0b_0\ge C,\quad
 a_0B+b_0A-a_0b_0\ge -C.
$$
Indeed $|N_R|B\ge AB\ge a_0B+b_0A-a_0b_0$ follows from $(A-a_0)(B-b_0)\ge0$. These inequalities retain correlation of the true tangent and normal changes. They enforce the two signed focal or rolling-ball tests at the specified contact. They are available for a fixed phase even when $V$ itself depends on time. A full moving family additionally needs an actual continuous rotation path, its complete metric, and all physical geometric and endpoint tests.

## Four measured orientations of the accepted quarter field

Run 48478236802 (job 148918996324, trigger `3e6d64831afcbc3124b56c90ca8e6f40f781f3c2`) kept the incoming material metric equal to the average of the six original quarter-step sections. The held set contained 810 times and 12,412 material labels. The identity orientation had relative spectral defects $0.3649971463$ and $0.4308430380$. Full rotation kept the lower defect and reduced the upper to $0.4294603432$. The $1/2,1/4,1/8$ rotations gave upper defects $0.4300432486,0.4304223018,0.4306286728$. Against the separate old product target, the incoming and full-rotation peaks on those same sites were respectively $0.3411956457$ and $0.3411900768$.

The peak marked harmonic distance to the fixed six-section target was $0.1056454086$ for each orientation. The maximum distance between two phases changed from $0.1324303248$ to $0.1325201428$ for full rotation. The original code retained the identity when all four orientations increased the latter quantity; it performed zero physical curvature or normal-chord tests on the four gains. For the fixed-target problem the follow-up evaluates these missing quantities directly from the saved paths. The frozen-target spectrum and harmonic matrices already reside in the original artifact 16371087165 (102,269 bytes, SHA-256 `be7714fa270b29d2e072245c1c034de09f96c8ae008e14068ce35c7834bd963d`). Source blobs `8d001f0f0aa37bc6cf5a3df1ef7e9b037384659e` and `df23775802c6963a23d1c00444f00c6259803c13` reproduce the original and the outstanding physical comparison.

## The stored curvature contact at the first time

Run 48484101289 (job 148938587235, trigger `deb9a18ff47f195afea1f577396705cac386fa46`) loaded the five saved quaternion paths. Its spatial set had 9,735 sites and its proposed time set had 570 members. Every path, including the input, reached normalized focal ratio $1.0000608559503725$ at time zero at material coordinates $(0.21228571428571427,0.5681395348837209)$. All five stopped there, so the run added one actual time evaluation per path. This supersedes the earlier finite geometric status of the ruled quarter on its smaller set. The factor used $D_{\rm cap}=2.5914910796905942$ and the test alone gives no strict violation relative to the actual initial diameter. For this measured contact a bound below $2.5913333816$ would suffice to resume the remaining times. The marked and fixed-target spectral evaluations in the preceding section stand. Artifact 16371209595 has 1,351 bytes, SHA-256 `92e1e1e02b2fbfb2c1943e0c11860fac529d8ef928b43d0cc6ffaab1b58b8632`, source `df23775802c6963a23d1c00444f00c6259803c13`.

### Initial diameter after the five material disks

The original quarter bound was the sum of its stored disk diameter bound and twice the ruled displacement bound. The disk bound used the full-step diameter bound $D_{\rm old,0}$ plus twice a nonnegative displacement bound. Run 48457660834 (job 148849751242) printed $D_{\rm old,0}=2.586651418343507$ to binary64 precision. The proof for the five actual disks gives the **same initial diameter** as the original surface, and its refined upper endpoint is below $2.586415028166322$. Consequently the quarter admits the smaller upper bound $2.591491079690595-2.58665141834350+2.586415028166322<2.591254690$. The same bound holds for all five orientations because their initial additive fields differ by a rigid rotation of the displacement. The original curvature and signed chord ratios are linear in the chosen radius, so the common measured zero-time maximum is now below $0.99996964$. This deduction settles the previously measured first-time contact. The remaining 569 times require their own evaluations. The two diameter inputs were certified in runs 48470990561 and 48474922110. The continuation uses the recorded directed endpoints of all terms.

### Five complete finite geometry returns

Run 48489048598 (job 148955115182) used the actual stored disk bound in the subtraction and obtained $D_0<2.590915023491$. After reweighting the previously reached zero time, each of the five orientation paths completed all 569 remaining times on 9,735 sites, with no failed sample. The largest normalized curvature or chord value for each path was $0.999838554874$. The selected full quaternion path has the four maxima $0.9639840884,0.9998385549,0.9479966296,0.9947197429$. Its two signed bounds exceed $0.30704053D_0$ and $0.57479209D_0$; its absolute image bound exceeds $0.19058869815$.

The selected full gain is index 1. Its existing fixed-six-section peak decreases from $0.4308430380$ to $0.4294603432$, and its maximum marked distance to that fixed target is unchanged at $0.1056454086$. Its existing all-pairs marked span increases from $0.1324303248$ to $0.1325201428$. The geometric conclusion is a complete return on the stated finite panel. This quaternion family has its own fixed comparison target and its own diameter. Trigger `8172618b89977835ad2a2ab3427100ad64876710`, source `c22765cc356cd8066b887d1dfcb9f90ee9988c2a`, artifact 16376050713 (1,552 bytes), SHA-256 `f49ed6fefd9839513ebc8578bc7f2eb4ef4fa1f6cb018bfed002c952038fa56b`.
