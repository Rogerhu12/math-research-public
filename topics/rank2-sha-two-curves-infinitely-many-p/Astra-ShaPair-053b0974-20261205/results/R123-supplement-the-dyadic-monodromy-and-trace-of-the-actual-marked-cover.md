# The dyadic monodromy and trace of the actual marked Kummer cover

Let $E=E_{137}$, $P,T,c$ and $x=c(r-r_+)/(r-r_-)$ be as in R113, where $r$ is the slope from $P$. Thus on $E$

$$

 \operatorname{div}x=[A]+[B]-[C]-[D],\qquad
 (A,B,C,D)=(T,-P-T,-T,-P+T),\qquad x(O)=c.

$$

Here the letters $A,\ldots,D$ denote points; write $\Lambda=\mathbf Z_p[\mu_m]$ for the *regular* group ring. The original quartic of R122 is also the cyclic cover $Y_m:z^m=x$ of $E$, for $m=p^a$, $p$ odd. We work at the dyadic place of $K=\mathbf Q(i)$ and retain the full integral marked module $V_m$ of R122. Normalize $v(2)=1$. The following computation uses the tame cover of the actual marked elliptic curve. It does not apply an odd-residue-characteristic hyperelliptic cluster formula at 2.

**Distances.** Fix a finite Galois dyadic extension $L/K_2$ where $E$ has good reduction; this exists since $j=1728$. Its reduction is supersingular. Write $\tau$ for a good integral uniformizer at $O$. Put $e_0=(0,0),e_\pm=(\pm137,0)$. The nonzero $(1+i)$-torsion point is $e_0$, and both $e_\pm$ map to it under $[1+i]$. All three points specialize to $O$ since the supersingular special fibre has no geometric 2-torsion. The good integral expansion of $[1+i]$ has linear coefficient of valuation $1/2$, quadratic coefficient a unit, and integral subsequent coefficients: its special fibre is purely inseparable of degree two. Its unique nonzero kernel point therefore has $v(\tau(e_0))=1/2$; solving the equation with value $\tau(e_0)$ gives $v(\tau(e_\pm))=1/4$.

In a change $x_{\rm old}=u^2x_{\rm good}+r_0$ to a good model one has $v(u)=1/2$, by the original discriminant of valuation 6. Since $x_{\rm old}(e_0)=0$ and $v(x_{\rm good}(e_0))=-1$, $r_0$ is a unit. In particular if $v(x_{\rm old}(W))<0$, then $W$ is formal with $v(\tau(W))=(1-v(x_{\rm old}(W)))/2$. The original rational abscissae are $x_P=-3136/25,\ x_T=38025/289$. The half-period addition formula gives

$$

 v(x_{\rm old}(P+e_0))=-6,\qquad
 v(x_{\rm old}(T+e_+))=-4,

$$

using $x(P+e_0)=-137^2/x_P$ and $x(T+e_+)=137+2\cdot137^2/(x_T-137)$, with $v(x_T-137)=5$. Duplication gives $v(x_{\rm old}(2T))=-6$. Consequently

$$

 v(\tau(P))=1/2,\quad v(\tau(T))=1/4,\quad
 v(\tau(2T))=7/2,\quad v(\tau(P\pm2T))=1/2 .

$$

For formal points the valuation of the difference of their parameters equals that of the formal parameter of their difference: the ratio is a unit by the integral formal group law. Thus $\{A,C\}$ and $\{B,D\}$ are the two pairs of depth $7/2$ inside one cluster of depth $1/2$. The distance from every mark to $O$ has valuation $1/4$.

**The marked model.** On a good model blow up the common residue disc until the two distinct pairs separate, and then separate the two points of each pair. Over $L$ these are integral numbers of blow-ups when lengths are measured in units $1/e_L$, $e_L=v_L(2)$. Contract the intervening rational components with only two special points. The base has its elliptic component, a rational component $X$ at the four-point disc, and one rational component at each pair. The edge from the elliptic component to $X$ has length $1/2$; the two edges out of $X$ each have length 3. Both individual pairs and the full disc enclose divisor of degree zero. Hence $x$ has zero slope along all three edges. More explicitly, at each blow-up the change of vertical order of the principal divisor is the number of enclosed zeros minus the number of enclosed poles. The residual function on the elliptic and intermediate components is constant, and these constants agree at their common nodes. Its value is 1: the section $O$, carrying $x(O)=c\equiv1$, separates before the four-point disc, on the constant side. On each terminal component the residual function has one simple zero and one simple pole, hence has degree one. At its inward node the value is also 1.

Normalize in $z^m=x$ after adjoining $\mu_m$, an unramified extension at 2. On each constant component and on each node the cover is the disjoint union of $m$ copies: the reduced polynomial is $z^m-1$ with distinct roots, and its roots lift uniquely on the strictly henselian node chart. On each terminal component the cover is connected and rational, simply the $m$-power map in the indicated degree-one coordinate; above the inward node lie all $m$ distinct preimages of 1. The marked zero and pole are smooth totally ramified sections; a local coordinate at each is a unit times $z$ or $1/z$. These tame equations give the whole semistable model, with the labelled sections, without increasing edge lengths. The original branch points of the hyperelliptic double cover are fixed by its involution. Removing their lifts adds no odd boundary to the relative module; they need not be included in these four-point blow-ups.

The graph consequently has two terminal vertices and $m$ paths connecting them, each of length $6e_L$ in uniformizer units. An elliptic component attaches by a bridge to the midpoint of each path. Thus its first Betti number is $m-1$ and the abelian part consists of $m$ copies of the good elliptic curve. Together they give genus $2m-1$. The involution $W\mapsto-P-W$ interchanges the two terminal vertices and acts as $[-1]$ on the good elliptic reduction. Deck translation permutes the sheets simply transitively; their actual labels on the constant components are the residues of $z$ in $\mu_m$. All Galois elements over $K_2(\mu_m)$ fix the two pairs and all sheet labels. Consequently the graph action of the full decomposition group is trivial and the projection to $E$ identifies the abelian component action on each sheet with the actual potentially good action on $T_pE$, including its finite old inertia.

**Integral monodromy.** Fix a tame $p$-inertia generator over $L(\mu_m)$ and a generator of $\mathbf Z_p(1)$; the resulting monodromy maps have the usual common unit ambiguity in these choices. Put $J=\ker(\Lambda\to\mathbf Z_p)$, $\mathcal N=\sum_{\delta\in\mu_m}[\delta]$. The compact graph cycle lattice is

$$

 J=\{(u_\delta):\sum u_\delta=0\},
 \quad J^\vee=\Lambda/\mathbf Z_p\mathcal N,\quad
 \langle u,v\rangle=6 e_L\sum_\delta u_\delta v_\delta.

$$

Indeed a cycle has constant flow along each complete path and zero flow on bridges, and the node pairing is the length pairing. The ordinary semistable Jacobian monodromy from the graph lattice to the toric lattice is therefore $u\mapsto6e_L[u]$. This is the integral monodromy pairing for the Jacobian; the cokernel is the $p$-primary component group. In particular, if $p\nmid6e_L$, this cokernel is $\mathbf Z/m$. The toric lattice embeds primitively in $T_p\operatorname{Jac}(Y_m)$ by Raynaud uniformization (both the abelian Tate module and the graph lattice quotients are free), hence also in $V_m$; the odd endpoint quotient is free. All the compact homology here is odd.

The relative monodromy fills this toric lattice when $p\nmid6e_L$. To see its missing integral coset, take the actual endpoint difference $[A']-[B']$, where $A',B'$ are the unique points above $A,B$. It is odd and its components are the two terminal vertices. Its class in the graph component group has order $m$. A potential with net flux $d$ between the terminal vertices has slope $d/m$ on every one of the $m$ equal paths and slope zero on the bridges. Integral slopes are possible precisely for $m\mid d$; at $d=m$ an integral potential on the regular subdivision is obtained with slope one. The specialization of a divisor to the component group is exactly its multidegree class in this graph.

Here is the Kummer comparison for this use of the component group. Over the strict unramified base the connected Néron points are $p$-divisible, by smoothness and the divisibility of their connected special fibre. The Kummer class of a divisor point of component order $m$ thus has exact order $m$ in $H^1(I_L,T_p\operatorname{Jac}(Y_m))$: the injection of the $p$-adic completion of the points follows from the ordinary Kummer sequences, and their completion is the $p$-primary component group. As the semistable action is unipotent and factors through tame $p$-inertia, the Kummer cocycle of any lift of this marked boundary is measured by its value at our generator modulo the compact monodromy image. Its torsion class belongs to the saturation of that image, which is the toric lattice, and generates the indicated cyclic cokernel. Other relative boundaries likewise give torsion classes, since the component group is finite. This proves the assertion for the full relative monodromy without choosing a path between the sections.

For a primitive deck generator $\sigma$, set $X=[\sigma]-1$. The toric lattice embedded in the free $\Lambda^4$ is $Jw=X\Lambda w$ with $w$ a primitive column over the local ring $\Lambda$. In fact the image of $1\bmod\mathcal N$ is a vector $v$ annihilated by $\mathcal N$, so its entries have zero augmentation and $v=Xw$. Its span injects modulo $p$ by $\mathbf Z_p$-primitivity and has dimension $m-1$. In $\mathbf F_p[X]/X^m$ a vector all of whose entries are in $X^2$ spans dimension at most $m-2$. Therefore at least one entry of $w$ is a unit. For $p\nmid6e_L$ the inertia operator minus the identity genuinely survives in $J/J^2$. On every nontrivial characteristic-zero deck character, compact monodromy has rank one and the same holds for the relative module. In particular its characteristic-zero Weil–Deligne representation cannot be the sum of two potentially good CM representations with zero monodromy.

**The integral trace.** For $g\in G_{K_2(\mu_m)}$ let $b_g$ be the $p$-adic cyclotomic character, so $b_g\equiv1\bmod m$. The trace of the R122 marked module, with the arithmetic convention there, is exactly

$$

 \boxed{\quad
 \operatorname{Tr}_\Lambda(g\mid V_m)
 =\operatorname{Tr}(g\mid T_pE)+1+b_g
   -\frac{b_g-1}{m}\mathcal N .
 \quad}

$$

Indeed, on every nontrivial deck character the graph homology and the toric lattice each contribute one dimension, with characters 1 and $b_g$. The abelian part contributes the two-dimensional $T_pE$ and the two fixed boundary pairs have no nontrivial character contribution. At augmentation the two graph pieces are absent: the endpoint quotient contributes 2 and the abelian trace is unchanged. Evaluations at all characters separate the rational group algebra, and the displayed expression belongs to $\Lambda$. This proves the integral formula with its precise norm term. In particular the local trace difference from the augmentation is zero modulo $J^2$: the coefficient of $X$ in $\mathcal N$ is $m(m-1)/2$. Modulo $p$, its only possible nonconstant contribution is in degree $m-1$, since $\mathcal N=X^{m-1}$ there. The fixed $C$ of R113 is a dyadic unit (conjugation interchanges $d_+,d_-$, and $c$ is a unit). At odd $p$, its Kummer character on the full decomposition group vanishes for all sufficiently large $p$: its residue is in the fixed finite field and its principal unit part is $m$-divisible. Thus this local first-order trace gives no auxiliary-prime comparison for the Hamilton period.

More precisely the original one-motive of R116 has good reduction over the fixed $L$. The rigidified line bundle $\mathcal O([T]-[-T])$ extends on the good elliptic scheme and gives the extension by $\mathbf G_m$. The valuation of its marked fibre coordinate at $[P]-[O]$, up to the common orientation, is the intersection combination

$$

  i(P,T)-i(P,-T)-i(O,T)+i(O,-T)=0 .

$$

All four intersection depths, divided by $e_L$, are $1/4$ by the distance estimates; the fixed multiplier $c$ is a unit. Hence the marked section extends in the semiabelian scheme. Its prime-to-2 $m$-division is unramified over $L$. The R122 trace difference at $g\tau$ therefore agrees with that at $g$ modulo $J^2$ for arbitrary global $g\in G_{K(\mu_m)}$ and inertia $\tau$ of that fixed good field: both the cofactor and the fixed Kummer character are unchanged. The nonzero degree-one **matrix** of dyadic monodromy above supplies no such central trace variation.

For tame covers and annuli see [Amini–Baker–Brugallé–Rabinoff](https://arxiv.org/abs/1303.4812). For the length pairing and its relation to the component group see [Baker–Rabinoff](https://arxiv.org/abs/1308.3864) and the references there to Raynaud.