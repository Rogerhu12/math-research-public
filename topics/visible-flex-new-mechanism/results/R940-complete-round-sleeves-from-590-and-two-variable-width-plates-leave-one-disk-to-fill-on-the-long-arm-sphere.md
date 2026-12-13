# Complete round sleeves from 5.90 and two variable-width plates leave one disk to fill on the long-arm sphere

**Proved.** In the [long-arm construction with both inner returns](R940-a-common-disk-of-area-over-28-on-the-long-arms-with-both-inner-returns-and-all-parallel-volumes.md), all of every terminal sleeve from $x=5.90$ onward can be retained, including the previously missing half of each cylinder. The retained connected disk has area **greater than 31** and an exact common metric. Its material pairs obey both initial-distance inequalities of that proof. On the full $C^2$ sphere one has
$$
 D_0<9.9304,\qquad \inf\operatorname{reach}>1,\qquad
       \delta_{\rm mat}>3.052,\qquad\delta_{\rm E}>.487 .
$$
The clock is $0\le q\le .63$. The material area form and the entire polynomial of parallel volumes are fixed. In particular the volume, area and total mean curvature are respectively in $(56.786,56.788)$, $(110.055,110.056)$, $(57.494,57.495)$. Control of the full metric on the remaining disk is open.

We place the whole change of the added plates before $5.885$. This gives four disjoint edge regions on which one principal curvature is exactly $1/b$ in the limiting model. The other one can be changed by normal displacement along the planar edge direction. These regions are available for imposing further integral constraints.

## 1. A width variable to shorten the supports

Use $b=1.005$, $H=2.4$, $L=6.30$, $x_L=3.415$, and the arm coordinates $x n_{\sigma q}+\sigma u e_{\sigma q}+\sigma y E$ of the linked proof. On each rod take **both** signs of the plate. The cross interval in the center set at $y=H$ is
$$
       -F_q(x)\le u\le F_q(x),\qquad x_L\le x\le x_L+2l .
$$
Use the two-arc profile of the [plate equations](R940-two-lateral-plates-pay-all-three-parallel-volume-coefficients-on-the-pinched-strip-with-two-long-arms.md), now with a fixed first radius $R=2.017$, a variable second radius $m=r-R>0$, and variable half length $l\le 1.235$. For clarity, the positive graph on its first half runs from angle zero up to $t=\arcsin(l/r)$ on
$$
       (x-x_L,F_q)=(R\sin z,R(1-\cos z))
$$
and back to zero on
$$
       (x-x_L,F_q)=(l-m\sin z,r(1-\cos t)-m(1-\cos z)).
$$
Reflect in the midpoint. Its excess length and the area below it are
$$
  E(r,l)=2r t-2l,\qquad
  S(r,l)=2lr-l\sqrt{r^2-l^2}-r^2t+(r-R)E(r,l).
$$
Subscripts $0$ refer to $r_0=2.021$, $l_0=1.17$. Using the one-end increases $A(q),D(q)$ in (3) of the plate equations we require
$$
    E=E_0-D(q)/2,\qquad S=S_0-A(q)/2 .                                 \tag{1}
$$
The two signs exactly account for the factors of two. We use $D<.211$ and $.25D\le A\le .31D$ proved there.

Here is a uniform inversion of (1). At fixed $l$, $E_r=2(t-\tan t)<0$ and $S_r=(r-R)E_r$. At fixed $E$, $S$ increases strictly with $l$ since
$$
         S_l-(r-R)E_l=2(r-\sqrt{r^2-l^2})>0 .
$$
For each required $E$ the shortest possible $l$ is given by $r=R$. On this boundary $dS/dE=R\cos t>1.5$ for $l\le1.235$. At $E=E_0$ the boundary value is strictly below $S_0$ since $r_0>R$. Hence it remains below the desired $S$ as $E$ decreases. On the other boundary $l=1.235$ the value of $S$ is concave as a function of $E$, by $dS/dE=r-R$. It exceeds the line $S_0+.25(E-E_0)$ throughout $[E_0-.1055,E_0]$ by the endpoint bounds below.

| Parameters | Bounds |
| --- | --- |
| $r_0,l_0$ | $.15555<E_0<.15556$, $.27997<S_0<.27998$ |
| $l=1.235$, $E=E_0$ | $2.181<r<2.183$, $S>.329$ |
| $l=1.235$, $E=E_0-.1055$ | $3.638<r<3.640$, $S>.2567$ |
| $r=R$, $l=1.120$ | $S<.2444$ |

These inequalities follow by substitution, for instance using the positive power series for $\arcsin z$ through degree 61 and bounding the tail by $z^{63}/(1-z^2)$, with square roots enclosed to $10^{-10}$ by squaring. The last row and $S\ge S_0-.31\cdot.1055$ force $l>1.120$. The solution is continuous, has $R<r<3.65$ and gives $t<.659$, $F_q<.43$, $|F_q'|<.78$.

The normal comparisons apply on both sides. In fact for a point of a planar graph the other point on that plate would have to be still farther on the same side in order for the chord to be normal in the admissible direction. It cannot have the opposite admissible normal. At a taper the two graphs grow quadratically from the common line with the same radius $R>2b$. The bound from a graph point to the other graph follows by comparison with the chord to its own graph at the new abscissa. These are the local estimates of Section 3 of the plate equations, reflected as needed. Against an old point, the positive edge has the direct positive axial pairing there and the negative edge uses Section 1 of the inner-return proof. Both arguments apply in the shrinking used to check topology. Thus the radius-$b$ parallel spheres have the required tube and initial diameter. The volume polynomial follows from (7) of the plate equations with
$$
 A_*=2[H^2(1-\pi/4)+2S_0],\qquad
 P_*=2[H(1+\pi/2)+2(L-H)+2E_0].
$$
The terms $2E_0$ count replacement of **both** copies of the line in the boundary. Substitution gives the three stated numerical windows.

## 2. A common flat passage through both tapers

The rigid outside meridian no longer has a fixed cylindrical side at the taper. We give a smoothing which retains the same center curve with a common open neighborhood there. Let $\epsilon=2H/N$ be the saddle cell size as in the [axial installation](R940-one-fixed-disk-from-tip-to-tip-of-the-long-radial-arms-with-a-saddle-strip-through-the-pinched-core.md). Smooth distance as in that proof with kernel radius $o(\epsilon^4)$. Let $b_*$ be the resulting cylindrical radius on an unchanged straight piece of rod. It differs from $b$ by $o(\epsilon^4)$.

Near $u=0$ over $3.410\le x\le5.895$ the two sheets are graphs
$$
             y=H\pm b_*+Z(x,u).
$$
On the limiting sheets the corresponding function with $b$ in place of $b_*$ vanishes together with its first derivatives along the line. Indeed both axial normals remain admissible there. The same uniform signed distance estimates as in the installation give
$$
 |Z|\le C u^2+o(\epsilon^4),\qquad
 |DZ|\le C |u|+o(\epsilon^4),\qquad
 \|D^2 Z\|\le 1/b+o(1)\quad (|u|\le\epsilon).
$$
The last estimate follows from the principal curvature bound and vanishing slope. These sheet descriptions apply separately at each end.

Choose a smooth $\psi(x)$ equal to one on $[3.413,5.887]$ and zero outside $(3.410,5.895)$. Choose $\chi(u)$ equal to one up to $|u|=\epsilon^2$ and zero from $|u|=\epsilon$, varying smoothly as a fixed cutoff in $\log|u|$ scaled by $|\log\epsilon|$. Take both between zero and one. Replace $Z$ by $(1-\psi\chi)Z$. In the annulus of change,
$$
       |u\chi'|+|u^2\chi''|\le C/|\log\epsilon|,
$$
so the second derivative differs from $(1-\psi\chi)D^2Z$ by $o(1)$. This keeps the uniform curvature margin and first jet convergence. Outside the plate interval where $\psi$ changes, the distance in a neighborhood of each line is exactly distance to the rod, hence the transition is rigid. At $u=0$ for all $x$ in the modification the actual line has height $H\pm b_*$ and horizontal tangent plane. It is geodesic there. This gives a common open passage even where the plate starts and ends at moving abscissas. Near each whole terminal cap from $5.90$ onward the original cylindrical and spherical smoothings are rigid, including a collar across $5.90$.

Apply the axial installation and the three variations of [the fixed parallel volume proof](R940-all-parallel-volumes-the-whole-area-form-and-the-exact-tip-to-tip-disk-on-one-smooth-long-arm-sphere.md). We specify their locations to leave both shoulder regions free. Use a planar patch of the inside face near $x=4.00,u=.02$, and the old spherical patch near the radial root. For the cylindrical patch use the rod at $x=1.50$ with normal $(E+e_q)/\sqrt{2}$ on the upper end. Its pairing with $F_y$ is $(1+x\theta'(H))/\sqrt{2}>0$, so the rod gives the local distance there. The planar patch is indeed in the common interior by the width estimate below. All neighborhoods can be taken fixed, small and disjoint from the assigned regions. The independent three variation columns restore the exact coefficients by amplitudes tending uniformly to zero.

## 3. Area retained and the distance checks

Keep the entire outside meridian, both tips, the axial connection and both full terminal cylinders and hemispheres from $x=5.90$. Keep also the inner line from $x=4.20$ to these cylinders on each end. For each sign of the end register the following additional pieces on the two plane faces.

* Use $0\le -u\le f(d)$, where $d=\min(x-x_L,x_L+2.24-x)$ for $0\le x-x_L\le2.24$. On the outside face take all these $x$, on the inside take $x\ge4.20$ only. With $f_a(d)=a-\sqrt{a^2-d^2}$ use $f=f_R$ up to $.61$ and $f=f_{3.65}$ thereafter.
* On the inside take also $4.24\le x\le5.00$ and $0\le u\le .05$.

The first and last arc widths are available for $d\le .61$ since $R l/r> .61$. For the right half of the shorter interval the true distance to the nearer end is at least $d$, and the plate width increases with this distance. The rest of the width estimate follows by the concave second-arc argument in Section 2 of the inner-return proof. The extra rectangle is available since there $d\ge .655$ and $f_{3.65}(.655)>.05$.

These are limiting descriptions with arbitrarily small trims. Retain the faces over compact subintervals of the common plate interior, staying slightly short of the width bound if necessary. The steps in width can be rounded with arbitrarily small loss. Here the convolved plane is common and so is the small change near $u=0$. These faces attach along the two passages and both passages run into the same complete terminal disk along separate arcs. The inner one ends freely at $4.20$. Thus this gives one disk on each arm, and after the axial connection just one disk. All prescribed sets can be taken with a common open collar. In the limit the following is a lower bound for the area available to these disks, with $G_a(x)=\int_0^x f_a(t)\,dt$:
$$
 2\big[2\pi b(8.31-5.90)+4G_{3.65}(1.12)-G_{3.65}(.785)
   +3(G_R(.61)-G_{3.65}(.61))+.76\cdot.05\big]>31.03 .
$$
For instance $G_{3.65}(1.12)>.06508$, $G_{3.65}(.785)<.02225$, $G_R(.61)>.01902$, $G_{3.65}(.61)<.01041$. Thus for small fixed trims and large fixed $N$ one keeps area greater than $31$.

The distance checks need no new grid. The negative-$u$ outside face is inside the $F$ tests of Section 4 of the inner-return proof. The new inside face and line are inside its $I$ tests, which allowed $-.8\le u\le .061$ at $y=h$. Every point of the full cylinder or cap from $5.90$ satisfies its $O$ tests. The initial excluded disk and middle crossing bound are unchanged. Thus all those strict slacks persist. Against the axis the initial normal still rules out equality with the initial chord. Comparisons inside a rigid arm use initial reach, and near the axial strip and the center curve use the same center geodesic and unchanged axial neighborhoods as before. This proves both inequalities for the full smooth disk. The relative area adjustment in the fixed parallel volume proof then fixes the material area form on the whole sphere. The new reach and discrepancy bounds follow by the same strict margins on the limiting normal comparisons and tips.
