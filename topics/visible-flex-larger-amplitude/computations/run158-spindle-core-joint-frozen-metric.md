# Run158: two exact spindle cores and one jointly designed, then frozen, closed metric

**Original complete input; unexecuted at preparation.** This is an independent public Actions calculation. It neither changes Run157 nor reclassifies that run's actual outcomes. The formulas below define two full analytic macroscopic cores and a finite closed $C^2$ world representation for their connecting shoulders. No shoulder solution, common-metric movie, embedding or reach bound has been obtained by writing these formulas. All original design seeds, stages, time samples and whole-body audits are due.

The scientific directory is scripts/run158_spindle_cores/, containing run158_spindle_geometry.py, run158_spindle_solver.py, and run158_spindle_audit.py. The accompanying parameters and request JSON are part of this one original input. Public Actions is the only scientific executor. There is no local run, import check, AST check, reduced budget, fixture, early trial run or preliminary science stage in this contract.

## 1. One material surface and the actual core family

Fix
$$
 a_0=27/40,\qquad R=23/20,\qquad \epsilon=1/4096,\qquad
 a(T)=a_0+\epsilon T,\quad 0\le T\le1.
$$
The interval and $\epsilon$ are fixed before design and remain identical at every refinement. For $s\in[0,R]$ and material $q\pmod {2\pi}$ put
$$
 v=\arcsin(\sin s\sin q),\qquad
 \phi=\arctan(\tan s\cos q),\qquad
 I_a(v)=\int_0^v\sqrt{1-a^2\sin^2 z}\,dz ,
$$
and
$$
 S_a(s,q)=
 \left(a\cos v\cos(\phi/a),\
       a\cos v\sin(\phi/a),\
       I_a(v)\right).                                             \tag{1}
$$
All inverse functions use their real principal branches; $s\le R<\pi/2$ makes $\cos s>0$. This is the entire exact R1243 geodesic disk. Its metric is
$$
 ds^2+\sin^2s\,dq^2,                                              \tag{2}
$$
independent of $a$. The disk is embedded: $I_a$ is strictly increasing in $v$, and the physical longitude range has width $2R/a<2\pi$. Near its pole use Cartesian material coordinates $(s\cos q,s\sin q)$; the usual spherical exponential coordinates in (1) are analytic there. The pole is a genuine smooth point, with absolute principal curvatures $a,1/a$.

Use the fixed world map
$$
 A(x,y,z)=(-x,z,-y),\qquad Q=\pi/2,
$$
and a real center function $c(T)$. The lower core is
$$
 C_T(s,q)=(-c(T)-S_{a(T),x},\ S_{a(T),y},\ -S_{a(T),z}).            \tag{3}
$$
Before translation this is a proper rotation of $S_a$, so $C_s\times C_q$ is outward. The upper core, with its own polar distance increasing from its pole, is $A C_T(s,q-Q)$. In the full increasing meridian its derivative has the opposite sign. One fixed material $q$ chart is used throughout.

The two full cores really are separate when $c(T)\ge.095$. For fixed $s$, $\cos v\cos\phi=\cos s$ gives
$$
 S_{a,x}=a\cos s\,\frac{\cos(\phi/a)}{\cos\phi}.
$$
This ratio decreases with $|\phi|$ on $[0,s]$. Before $\phi=a\pi/2$ use $\tan(\phi/a)/a>\tan\phi$; after that point both terms in the derivative numerator are negative. Thus the minimum over the whole core is $a\cos(R/a)$. Its $a$ derivative $\cos(R/a)+(R/a)\sin(R/a)$ is positive on the declared interval. The R1243 rational Taylor bounds give
$$
 S_{a,x}\ge a_0\cos(46/27)>-.09045.
$$
Consequently the lower core lies in $x<-.00455$ and the upper core in $x>.00455$. This is a true separation of the two cores. It is far smaller than the required whole tube and says nothing about a shoulder hitting a core. The old comparison closures are not used as reach certificates.

For these same exact cores, all-time radius and curvature follow from the stated center range. At fixed latitude the squared world norm is largest at longitude zero. Its value is $(c+a\cos v)^2+I_a(v)^2$. For $v>0$ its derivative is twice $e_a I_a-a(c+a\cos v)\sin v$. Using $I_a(v)\ge v e_a(v)$, $\sin v\le v$ and $\sin^2v+\cos v\le5/4$ bounds this bracket below by $v[1-(5/4)a^2-ac]>.14v$. Therefore the maximum is at $R$ and is below $(.42+.676\cdot.410)^2+1.062^2<1.28^2$. The larger principal curvature $e_a(v)/(a\cos v)$ increases with $|v|$ and decreases with $a$; R1243's bound at $a_0,R$ is less than $2.87$. These are bounds for the entire two cores, not just their rim points.

## 2. Both true mouth two-jets and a closed finite world representation

Let $W>0$ be the length of one shoulder and $u\in[0,1]$ its normalized meridian from the lower core to the middle circle. The six actual end fields for a full connector of length $2W$ are
$$
 P_0=C_T(R,q),\quad V_0=(C_T)_s(R,q),\quad D_0=(C_T)_{ss}(R,q),
$$
$$
 P_1=A C_T(R,q-Q),\quad V_1=-A(C_T)_s(R,q-Q),\quad
 D_1=A(C_T)_{ss}(R,q-Q).                                         \tag{4}
$$
The minus sign in $V_1$ is the genuine reversed meridian.

For $x=u/2$ use the six quintic Hermite polynomials
$$
 \begin{aligned}
 h_{00}&=1-10x^3+15x^4-6x^5,&h_{10}&=x-6x^3+8x^4-3x^5,\\
 h_{20}&=(x^2-3x^3+3x^4-x^5)/2,&h_{01}&=10x^3-15x^4+6x^5,\\
 h_{11}&=-4x^3+7x^4-3x^5,&h_{21}&=(x^3-2x^4+x^5)/2 .
 \end{aligned}
$$
The base half-shoulder is the restriction to $0\le x\le1/2$ of
$$
 H=h_{00}P_0+2Wh_{10}V_0+4W^2h_{20}D_0+
       h_{01}P_1+2Wh_{11}V_1+4W^2h_{21}D_1.                     \tag{5}
$$
At $u=0$ it agrees with the actual position, $W C_s$ and $W^2C_{ss}$. Angular and mixed derivatives are derivatives of those same fields. Formula (1) is evaluated using the incomplete elliptic integral and analytic jets through $F_{ssqq}$, not by differentiating sampled normals.

For the free world terms put
$$
 d_j=3+2j^2,\qquad
 P_j(u)=u^3\left(T_j(2u-1)-\frac{d_j}{d_{j+1}}T_{j+1}(2u-1)\right),
 \qquad M_j(u)=(1-u)P_j(u).                                    \tag{6}
$$
Both have a zero of order at least three at $u=0$. At $u=1$, $P'_j=0$ and $M_j=M''_j=0$. Add the following real modes to (5):

- For the $x$ coordinate, use $\cos(2m q)$, $m=0,\ldots,n_m$, with radial basis $P_j$ when $m$ is odd and $M_j$ when $m$ is even.
- For every odd $n=1,3,\ldots,2n_m-1$, the plus coefficient contributes $P_j(u)(\cos nq,-\sin(n\pi/2)\sin nq)$ to $(y,z)$.
- Its minus coefficient contributes $M_j(u)(\cos nq,+\sin(n\pi/2)\sin nq)$ to $(y,z)$.

All $j=0,\ldots,n_r$ occur. At every finite coefficient vector these satisfy at $u=1$
$$
 G(q+Q)=A G(q),\quad G_u(q+Q)=-A G_u(q),\quad
 G_{uu}(q+Q)=A G_{uu}(q).                                     \tag{7}
$$
The base (5) has the same identities by the actual half-turn of (3). Tangential and mixed jets follow by differentiation. The upper shoulder is $A G(2-u,q-Q)$ in the reflected coordinate and has exactly the upper-core end jets (4).

Thus each finite coefficient vector defines one closed $C^2$ world map on the material sphere. Poles, both mouth second jets, mixed jets and all middle seam jets belong to the representation. Immersion and embedding are not presumed. R1250 proves the corresponding holonomy statement for an already developed embedded rim; (7) imposes its world form directly.

## 3. One metric design, once-only freeze and the actual material clock

Use 26 metric coefficients $m=(m_0,\ldots,m_{25})$, with $W=\exp m_0$. Put
$$
 \begin{aligned}
 \alpha_1&=W\cot R,&\alpha_2&=-W^2/(2\sin^2R),\\
 \log f(u)&=\log(\sin R)+\alpha_1u+\alpha_2u^2
       -(\alpha_1+2\alpha_2)u^3(u-1)
       +\sum_{j=0}^{24}m_{j+1}P_j(u).                          \tag{8}
 \end{aligned}
$$
Then $f>0$, $f(0)=\sin R$, $f_u(0)=W\cos R$, $f_{uu}(0)=-W^2\sin R$ and $f_u(1)=0$. The common target is (2) on the cores and
$$
 W^2du^2+f(u)^2dq^2                                           \tag{9}
$$
on the reflected shoulders. The float-hex coefficient vector, its interpretation, physical input and hash freeze together. Changing $W$ or another metric coefficient afterward is forbidden.

Each free world coefficient and $c(T)$ uses
$$
 b_0(T)=1,\qquad b_j(T)=\epsilon T\,T_{j-1}(2T-1),\quad 1\le j\le n_t.
$$
The core uses the fixed exact $a(T)$. The same metric coefficients occur at every time, not just one shared label for independently fitted metrics.

The actual movie on the single material surface is
$$
 F_T(\sigma,q)=G_T(\sigma,q+\tau(T)),\qquad
 \tau(T)=\frac{\pi}{2}\eta(4T),                                \tag{10}
$$
where $\eta$ is zero for arguments at most zero, one for arguments at least one, and
$$
 \eta(z)=[1+\exp\{1/z-1/(1-z)\}]^{-1},\qquad 0<z<1.
$$
This is one fixed smooth step. In particular $\tau=\pi/2$ on $[1/4,1]$. Angular translation is an intrinsic isometry of (9). All exported material vertices, all normal-pair meshes and all audit quadratures use (10). No numerical inverse clock or later time-window change occurs.

## 4. Macroscopic material change and unlabelled image change

These are consequences for a successful complete realization, not a proof of existence of its shoulders.

At $a_0$ put
$$
 x_0=a_0\cos(R/a_0),\quad x_1=a_0\cos R,\quad
 y=a_0\sin(R/a_0),\quad z=I_{a_0}(R),
$$
$$
 X=x_1-x_0,\quad L=z-y,\quad G=2a_0-x_0-x_1.
$$
Use the core center and its four ordered rim labels. For $O\in O(3)$ write $j=e_x\cdot Oe_x$. After the best translation, the four-rim mean squared error of the quarter swap is at least
$$
 L^2+X^2(1+j)/2+yz(1-|j|).                                    \tag{11}
$$
The two singular values of the transverse compression of $O$ are $1,|j|$; its trace bound against the signed quarter swap gives this expression. If $j\ge0$ and $yz\ge X^2/2$, (11) is at least $L^2+X^2$. If $j<0$, give the center weight $2/5$ and the four rims total weight $3/5$. The between-group variance of the center-to-centroid vectors adds the missing axial contribution and gives the lower bound
$$
 \frac35\left[L^2+\frac{X^2(1+j)}2+yz(1+j)+\frac{G^2(1-j)}5\right]. \tag{12}
$$
It is affine in $j$, so check only $j=-1,0$.

The R1243 alternating-Taylor and integral bounds at these exact rational inputs are
$$
 X\in(.3638,.368),\quad L\in(.379,.394),\quad yz>.70,\quad G>1.16.
$$
At $j=-1$, (12) exceeds $.6(.379^2+.4\cdot1.16^2)>.40$; at $j=0$ it exceeds $.6(.379^2+.70)>.50$. Both exceed $.368^2+.394^2$. Thus the five-label worst error is at least $\sqrt{X^2+L^2}>.525$, for every Euclidean registration including reflections.

For fixed material labels, $\phi,v$ do not depend on $a$. The horizontal derivative in (1) has norm $\cos v\sqrt{1+(\phi/a)^2}$, while
$$
 |\partial_a I_a(v)|\le a_{\max}R/\min e_a.
$$
On the declared interval, $a<.676$, $|\phi|/a\le46/27$ and $e_a>.785$. Even using the looser horizontal bound $1+|\phi|/a$ gives $|\partial_a S_a|<2.9$. A change in $c(T)$ is a common translation of the five labels, already allowed in the registration. For every $T\in[1/4,1]$,
$$
 \inf_{B\in E(3)}\max_p|F_T(p)-B F_0(p)|
       >.525-2.9/4096>.524.                                  \tag{13}
$$
If the true complete bound $|F_T|\le1.30$ holds, diameter is at most $2.60$ and (13) exceeds one fifth of that bound. A sampled radius does not prove this continuous premise.

For image change use R1251. On a true open spindle core, the larger absolute principal curvature $k$ satisfies
$$
 k^2-1=(a^{-2}-1)\sec^2v,\qquad
 \frac{k^2-1}{1+k^2|\nabla k|^2/(k^2-1)^2}=a^{-2}-1.             \tag{14}
$$
This is an unlabelled Euclidean invariant, including reflections. Its differentiation is confined to the smooth core, so the remaining surface need only be $C^2$. Two different-$a$ cores in one embedded image cannot have an open intersection by (14). If infinitely many distinct $a$ phases were congruent to one initial compact embedded image, transporting their two cores there would give infinitely many pairwise disjoint open sets, each pair of area $4\pi(1-\cos R)>0$. Its finite area excludes this. Thus only finitely many $a$ phases can be congruent to the initial image. Strictly varying $a(T)$ on $[1/4,1]$ supplies a phase there with positive Hausdorff quotient by all $E(3)$; compactness of bounded registrations turns noncongruence into a strictly positive distance.

Both topic displacements are suprema over the complete family. No prescribed exceptional endpoint has been declared noncongruent and no interval is changed after freeze. The audit records (14) as an exact mechanism conditional on genuine whole embeddings, leaving the actual delta_E proof flag false until that premise is paid. It retains volume, Willmore and central-moment diagnostics but does not impose variation of those particular integrals as another necessary condition.

## 5. Twelve complete original designs and objective

The seeds are all combinations
$$
 W\in\{.55,.85\},\quad c(0)\in\{.12,.24,.36\},\quad p\in\{.10,.28\},
$$
in the declared JSON order. Initially $m_0=\log W$, $m_1=2.5p$, other metric coefficients and all free world coefficients are zero, and $c$ is constant. Since $P_0=.4u^3(4-3u)$, this is the specified radial bump. The initial world shoulder is the actual quintic (5), with no assertion of isometry.

| Stage | radial index | angular index | time index | outer steps | Krylov ceiling | metric |
|---|---:|---:|---:|---:|---:|---|
| D1 | 12 | 12 | 3 | 96 | 64 | shared design variable |
| D2 | 24 | 24 | 4 | 128 | 96 | shared design variable |
| D3 | 40 | 40 | 5 | 160 | 128 | shared design variable |
| F1 | 56 | 56 | 6 | 160 | 160 | frozen |
| F2 | 72 | 72 | 7 | 192 | 192 | frozen |
| F3 | 88 | 88 | 8 | 224 | 224 | frozen |

All twelve seeds finish D1--D3. Solve grids use $2n_r+5$ Chebyshev midpoint radial nodes, $4n_m+8$ full-circle nodes and $2n_t+5$ time Lobatto nodes. The independent holdout doubles radial and angular counts, offsets the angle by $.314159$ of a step and uses $2n_t+9$ time nodes. The known cores use 9/17 positive radial midpoint stations in the stage objective/holdout; their analytic metric also receives the complete much larger audit below.

The residual contains all three actual world Gram entries divided by $W^2,Wf,f^2$. Its balanced time form retains the base error at zero and $(E(T)-E(0))/\epsilon$ at every later declared node. It conditions the same fixed family, not a different shape or relaxed metric target.

The physical candidate inequalities are
$$
 .25\le W\le1.25,\quad .45\le f\le1.45,\quad .095\le c\le.42,
$$
$$
 |G_T|\le1.30,\qquad |G_u\times G_q|/(Wf)\ge.75,\qquad
 \|S_{\rm actual}\|_{\rm op}\le3.80.                            \tag{15}
$$
The radius includes the actual cores. The operator norm uses the same world first and second derivatives, not the target curvature. Only the optimization penalty uses a smooth upper approximation to that norm, differing by at most $10^{-6}$. Actual reports and hard gates use the unmodified norm. A denominator floor permits invalid zero-area trial maps to have a finite penalty; it does not grant immersion, and unguarded actual area is reported. Inequalities impose zero cost in their interiors, with no positive metric regularization floor.

Gram and pointwise shoulder penalties use the square root of the entire original node count. Radial metric violations use the complete radial count; full core-radius, center and length rows occur once. Fixed 24-radial-row blocks retain every original angle and time. Every JVP block is concatenated and every VJP block summed.

The optimizer is matrix-free JVP/VJP LSMR. It starts at damping $10^{-3}$ and trust 4, and has all ten original line-search trials. Every declared outer count runs; LSMR's declared backward-error criterion may end its Krylov solve before its ceiling, without shortening a stage. All damping/trust updates, forcing and preconditioners are fixed in the source and parameters.

## 6. Continuation, twelve-parent selection and one freeze

Each worker performs at most 32 further outer steps, saving an atomic current state after each actual iteration. States retain source, manifest, seed, stage, original declared/completed counts, the actual coefficient-byte SHA256, optimization state and frozen metric identity. The best state is saved separately. A short worker is not a shortened scientific stage. Resume verifies original identities and coefficient bytes before continuing. All original iteration records remain in the raw artifact.

Once all twelve D3 outputs return, choose by the complete independent holdout score
$$
 \max|\text{three Gram errors}|+
       100\max(0,\text{every declared inequality violation}),       \tag{16}
$$
breaking ties by lower seed. All twelve scores and full gates remain. A selected failed best attempt is labelled failed and still receives every F1--F3 step and the complete audit; freeze is not acceptance.

Save and verify the selected full state before atomically committing frozen_metric.json as the last completion marker. An interrupted partial freeze must complete that same choice. An existing freeze must match the entire original ranking and actual bytes. There is one freeze. F1--F3 prolong only the world and time/angular/radial resolution; all metric coefficients, $W$, $\epsilon$, $a(T)$, the clock and the complete interval remain fixed.

There is no inherited Run157 theta ODE, Newton anchor or inverse-clock solve. The analytic incomplete integral and its jets are checked in the real complete audit and at its fixed full grids. This is not a preliminary gate or a substitute anchor problem.

## 7. Whole audit, original time prefixes and all material meshes

A1 evaluates each of F1,F2,F3 at 96 radial nodes of each core and 96 of each shoulder, 384 angles and 33 time Lobatto nodes. A2 evaluates F3 at 160 radial nodes of each piece, 640 angles and 65 time nodes. Exact upper-world symmetry includes the upper pieces' norms and integrals, not a discarded independent half.

The full audit also bounds the actual center polynomial on every $T$ by $c_0\pm(1/4096)\sum_{j\ge1}|c_j|$, using exact rational arithmetic on the saved dyadic coefficients and $|T T_j(2T-1)|\le1$. If this enclosure lies in the declared range, it supplies true continuous separation, radius and curvature bounds for the two analytic cores just proved. A conservative enclosure failing that range is reported as inconclusive; it is not an added numerical admission test. It gives no shoulder or whole-surface certificate.

The scalar metric-area and independent core integral quadratures use 40 nodes at A1 and 64 at A2. The latter compares $I_a(v)$ with its defining integral at every core grid point of that actual complete audit. Record all six Gram maxima, actual area, signed and absolute volume, Willmore integral, central second moment, total Gauss curvature, actual curvature norms, both forced mean identities, every core seam jet and all middle world and second-form parity defects. Independent full-grid differentiation of the same analytic jets is retained as a representation diagnostic.

At each of the 17 fixed times $j/16$, construct the whole material mesh with 33 core radial stations, 17 shoulder radial stations and 192 angles. Each pole, mouth and middle circle occurs once. The full sphere has
$$
 (2\cdot33+2\cdot17-5)\cdot192+2=18242
$$
vertices. Every ordered off-diagonal pair, exactly $n(n-1)$, is evaluated. No near, far, neighboring, seam or symmetry pair is removed. Use 128 source rows per block, directly accumulating coordinate differences, squared chords and the normal dot chord. Retain the actual mesh diameter, minimum defined quotient, every undefined/coincident pair and the separate signed probe radius $.26$.

A sampled infimum is an upper test on the true continuous infimum, never a reach lower bound. Numerical ratios use one tenth of the largest sampled movie diameter and the analytic material lower bound (13). Neither sampled division proves the continuous ratio.

Every complete quadrature or pair time is atomic and immutable, binding source, manifest, frozen input archive, metric, actual stage archive and coefficient SHA256, original budget and exact time label. Resume skips only an identical consecutive completed prefix. An interrupted time runs again at its entire original budget. Another failed gate does not delete any pending scientific row or time.

Export the five actual material meshes at $T=0,1/4,1/2,3/4,1$ as OBJ and NPZ, with original fixed material labels/colors and two-view images. Each mesh file must actually be below 5 MB; failure is recorded without dropping vertices. Labels use the full fixed meridian and unshifted $q$, while positions use (10). The mesh is an artifact of the analytic $C^2$ map, not its definition.

Undefined quantities receive explicit failure counts, reasons and null entries, not fictional normals or accepted meshes. All complete outputs, including negative outcomes, stay in their identified raw artifact.

## 8. Acceptance and execution scope

The solver requires the declared sampled physical gates, Gram maximum at most $10^{-6}$ and strict common-grid F1--F3 decrease for a numerical candidate. The whole audit also requires defined geometry, every normal pair, sampled material/tube ratios and all five meshes. Integral-image diagnostics remain distinct from the R1251 conditional proof.

Passing is NUMERICAL_CANDIDATE_AUDITED_NOT_TOPIC_COMPLETE; otherwise the result is NUMERICAL_GATES_FAILED_AUDITED_NOT_TOPIC_COMPLETE. Continuous/all-time, machine-floor and topic-complete flags remain false, and the real global reach lower bound remains null. The unpaid requirements are actual all-angle/all-time metric/refinement control, full embeddings and a normal tube, continuous diameter and discharge of the R1251 embedding premise. Closed coefficient topology, comparison tubes and positive samples do not pay them.

Execute complete design commands for seeds 0--11, one freeze after their twelve D3 parents, full refinement and the complete audit. Public continuation records actual source/parameter/parent/artifact/PID identities. Administrative execution is separate from the immutable scientific checkout. Public records use ordinary git partial clone/pull/rebase/push under the root-owned publisher. Every actual pull checks root and topic README immediately, including non-fast-forward recovery. A deadline, transport failure, reset, storage failure or rate limit is a continuation event or explicit failed action, never completion. No source, budget, metric or time window is silently replaced.
