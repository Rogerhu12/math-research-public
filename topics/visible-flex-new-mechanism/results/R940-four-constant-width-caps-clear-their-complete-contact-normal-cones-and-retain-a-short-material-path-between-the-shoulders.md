# Four constant-width caps clear all their contact normals and retain short paths between the shoulders

Fix the central annulus at $\lambda_0=261125/262144$, the outer rolling radius $r_p=.998$ and the planar inward parallel $D$ used in [the two spherical comparisons](R940-a-projected-vertical-material-ray-and-a-verified-short-shoulder-path-exclude-the-remaining-marked-window-on-two-different-initial-crowns.md). Each of the four initial bodies below uses a different convex top. In the same material annulus the terminal angle parameter $\lambda$ prescribes the same hard meridian as in the spherical comparison.

Take a convex body $C$ of revolution with support relative to $O=(0,0,3.1212)$ given by $h(u)=S+t u+A u^3+B u^5+E u^7$, $u=n_z$. Its opposite supports sum to $2S$. The two principal radii are $P=h-u h'$ and $M=P+(1-u^2)h''$. The meridian is $\rho=P\sqrt{1-u^2}$, $z=O_z+uP+h'$, with $z'=M$. Consequently at a planar material foot $(x,z)$ the upper height is $b=\sqrt{P^2(1-u^2)-x^2}$ and the actual upper normal is $(x/P,b/P,u)$. This formula sets both the real contact and the rolling arc.

| $S,t,A,B,E$ | Certified support radii interval | Complete boundary boxes | Initial diameter before smoothing |
|---|---|---:|---:|
| $3.988,.76,-2.1,1.5,-.3$ | $[1.323441,6.652559]$ | 524 | 9.972 |
| $3.970,.76,-2.1,1.5,-.3$ | $[1.305441,6.634559]$ | 682 | 9.936 |
| $3.940,.57,-1.55,1.05,-.25$ | $[1.931634,5.948366]$ | 774 | 9.876 |
| $3.925,.32,-.8,.3,0$ | $[2.721936,5.128064]$ | 644 | 9.846 |

The complete initial core is $(D\times\mathbb R)\cap C$. On every one of the thirteen meridian segments interval subdivision gives $b>.46$ and $n_D\cdot n_C+(1+r_p)/R_{\max}>0$, where $R_{\max}$ is the row's upper principal radius. The four uniform slack bounds are $.000184,.001344,.004179,.000621$. The convex horizontal sections at $y=\pm.46$ contain the boundary of $D$, hence contain $D$. The body between the two cap graphs over $D$ has ball topology. An exact winding test places both extremal $y$ support points over $(0,O_z+t)$ inside $D$. They attain the diameter $2S$ and the rolling disk increases it to $2(S+r_p)$.

For any $p,q\in C$ with supporting unit normal $n_C(p)$ we have $n_C(p)\cdot(q-p)\le-|q-p|^2/(2R_{\max})$. Indeed $R_{\max}-h$ is a convex support function, since its two support radii are nonnegative. The Minkowski sum with $C$ is a ball of radius $R_{\max}$ and the matching translate of that ball contains $C$. The planar cylinder contributes $n_D(p)\cdot(q-p)\le |q-p|^2/(2(1+r_p))$ from its original complete exterior balls. A unit edge normal $n=\alpha n_D+\beta n_C$ has nonnegative coefficients and $\alpha-(1+r_p)\beta/R_{\max}\le n\cdot n_D\le1$. Thus every exterior core normal has a clear ball of radius $1+r_p$. Offset by $r_p$ and smooth relatively to the central wall with Hausdorff error at most $2\cdot10^{-18}$ and normal radius at least $.9979996$. The central wall open neighborhood and its labels persist. These are properties of the four initial bodies.

Each row below uses twelve actual paths on its own surface. Four material templates are evaluated with three radial or angular choices for the true wall and the new rolling arc. Every upper-cap point has its own inverse meridian or is replaced by a certified rim point. Each chord between consecutive projected smooth points costs at most $2\rho\arcsin((d+2\delta)/(2\rho))$. The two finite-strain turning penalties come from the hard vertical rays and the actual initial endpoint heights, with $\rho_{\rm terminal}\ge [2(S+r_p)-2\delta]/10$. Signs in the table correspond to terminal horizontal chord minus those two penalties and minus the strain-inflated initial path. A positive lower bound precludes completion at the given $\lambda$ for one part per million. Values below have been rounded down.

| $S$ | $\lambda=.817$ | $\lambda=.818$ | $\lambda=.820$ | $\lambda=.826$ |
|---:|---:|---:|---:|---:|
| 3.988 | .16066 | .14435 | .11143 | .01009 |
| 3.970 | .19190 | .17560 | .14267 | .04134 |
| 3.940 | .22489 | .20859 | .17566 | .07433 |
| 3.925 | .24115 | .22485 | .19192 | .09059 |

The smaller two bodies also have strict excess $.00458$ and $.02084$ respectively at $\lambda=.830$. These tests concern the stated fixed phases. Each computed material path and interval cost is in the artifact. Changing the upper support while preserving the straight vertical shoulder leaves this obstruction at each listed candidate phase.

The [source](../scripts/r940_build_four_constant_width_support_surfaces_and_certify_their_complete_edges_before_measuring_actual_high_material_paths.py) is commit 820d4e393f7848bdd2dc09136cd4d22c938fc0c6, blob 8e4183adb9314e751ac556ebaf800ac45f3cdd39. The [input](../computations/r940-four-constant-width-caps-real-shoulder-and-edge-20261207.json) triggered run 47739139653, job 146366057046. Artifact 16025460955 has 474056 bytes, SHA-256 6566de94afadbf2fa76f5f86f280a6159a68976385d6d038486c651b539bef77. The source verifies support radii on 4096 intervals per body and checks each inverse bracket with directed arithmetic before use.
