# R2119. A higher-order determinant and the radical at every actual nonsplit Cartan depth

Let $E/\mathbf Q$ be non-CM, $j=A/B$ in lowest terms with $B>0$, $T=A-1728B$, $h=\log\max(|A|,B)$, and $\mathcal R=\operatorname{rad}(1728ABT)$. The integers $A,T$ are nonzero. Write $N=p^a$, $p>37$, for an **actual** level at which $E[N]$ takes values in the normalizer of an unramified nonsplit Cartan. No assertion about a higher lift follows from the residual image alone. Such an $N$ includes the original nonsurjective $p$ at $a=1$.

We obtain, with effective uniform errors tending to zero as $N\to\infty$,
$$
 {\log\mathcal R\over h}\ \le\
 {5\over6}+{\sqrt2\over9}(1+1/p)+o(1).
 \tag{1}
$$
In particular $5/6+42\sqrt2/369<1$ works in the limit over **all** actual levels with $p>37$. When $p$ tends to infinity the coefficient is $5/6+\sqrt2/9$. A family on which the radical exceeds the right side by a fixed positive multiple of $h$ has bounded actual levels. An upper bound for each actual prime power bounds their product, with every rational prime used just once. Equivalently, for any $\eta>0$ and a product tending to infinity, (1) holds with the prime $p$ of its largest constituent and $o(1)$ replaced by $\eta$ above an effective threshold. No divisibility of a rational Mordell point and no bounded contact support are assumed.

Lucas Hamada, [*ABC implies Serre's uniformity conjecture*, hexagon:2612.00794v1](https://hexagonmath.org/pdf/2612.00794v1), §§2–7 (December 2026), gave the graph, multiplicity and determinant strategy and the prime-level limiting coefficient. We give the argument needed here. The source lattice and all jets below are constructed on a single marked Moret–Bailly model. A global filtration determines its selected exterior coefficient. We also use all actual prime powers and sum over the full *set* of candidate antilinear maps without requiring surjectivity onto a normalizer at any depth. Section 7 explains the distinction between the unconditional inequality and its conditional consequence. The scalar-level counts in the earlier order-zero contact note are used for comparison only.

## 1. Absolute height and the contact sets

Put $U=\{q\nmid6p:v_q(j)>0,\ 3\nmid v_q(j)\}$ and let $V=\{q\nmid6p:v_q(j-1728)>0,\ v_q(j-1728)\text{ odd}\}$. A prime in $V$ is called linear if its inertia image is contained in the Cartan and antilinear otherwise. Put
$$
 W=\sum_{q\in V_{\rm anti}}v_q(T)\log q.
$$
For $q\in V$ one has $v_q(T)=v_q(j-1728)$, and likewise $v_q(j)=v_q(A)$ on $U$. If $q\nmid6p$ is a pole then $N\mid v_q(B)$. Indeed the Tate parameter's tame unipotent subgroup at level $p^a$ is trivial: after removing the quadratic sign by squaring and taking the pro-$p$ part, a nontrivial last unipotent layer is a nonzero nilpotent in the unramified Cartan algebra modulo $p$, a field. On the outer coset reduction modulo $p$ is never scalar. In the special case $a=1$ this is the usual prime-to-$p$ normalizer argument. It follows prime by prime that
$$
 \log\mathcal R\le (5/6+1/N)h+\tfrac23\sum_{U}\log q+
 \tfrac12\sum_{V_{\rm lin}}\log q+\tfrac12 W+O(\log(2p)).
 \tag{2}
$$
At $q\mid A$, the default charge is $v_q(A)/3$ and the correction at a bad exponent is at most $2/3$. At $q\mid T$, it is $v_q(T)/2$ with correction at most $1/2$. Now $|T|\le1729\exp h$ and the poles contribute at most $(\log B)/N$. Counting $p$ once costs at most $\log p$, irrespective of its valuation.

We use three established estimates, with effective absolute constants, uniformly in this $E$,
$$
 h_F(E)\le h/12+C,\qquad
 y=\operatorname{Im}\tau\le C(1+h),\qquad N\le C(1+h).
 \tag{3}
$$
Here $\tau$ is the complex fundamental-domain parameter, with $y\ge\sqrt3/2$. The first bound is the stable-height inequality of Bilu–Parent–Rebolledo, Prop. 4.4(ii), up to the fixed additive normalization of the Faltings metric. The second follows from $e^{2\pi y}\le |j|+2079$, e.g. Bilu–Luca–Pizarro, Prop. 2.1. For the last bound apply the period inequality in R1838, *Original period lattice and integral Cartan depth bounds*, at this single original level: the multiquadratic degree is at most two, irrespective of $a$. These bounds allow errors $O_k(\log(2N)+\log(2+h))=o_k(h)$ as $N\to\infty$, with an effective uniform threshold for each fixed $k$.

## 2. The graph at characteristic zero

Write $X=E^2$, $L_0=\mathcal O(D_1+D_2)$ with $D_i=\operatorname{pr}_i^{-1}(0)$. Take a determinant-one $\gamma$ on $E[N]$, nonscalar modulo $p$, of trace $s=0$ or $-1$ modulo $N$. Let $\Gamma$ be its graph, of order $N^2$. For integers $k\ge1$ and even $d$ we evaluate all Taylor coefficients of total order $<k$ of sections of $L_0^d$ at the points of $\Gamma$. Twisting the generic line by a constant line leaves its zero divisor unchanged. This evaluation is injective when
$$
             d< k(N/\sqrt2-3/2).
 \tag{4}
$$
To see this, work geometrically and form $\pi:X\to Y=X/\Gamma$, $\psi:Y\to X$ such that $\psi\pi=[N]$, and $D_Y=\psi^*L_0$. The Néron–Severi group of $X$ is the symmetric integral matrices: the map $L\mapsto\phi_L$ modulo $\operatorname{Pic}^0$ is injective, Rosati acts by transpose since $\operatorname{End}(E)=\mathbf Z$, and $D_1,D_2,\operatorname{add}^*[0]$ generate all symmetric matrices. Pairwise intersections of these three divisors give self-intersection $2\det$ of the matrix. For an integral effective curve $C\subset Y$, every translation by $\Gamma$ fixes $\pi^*C$, so the matrix of $\pi^*C$ is $N\left(\begin{smallmatrix}u&v\\v&w\end{smallmatrix}\right)$. Indeed $a+b\gamma=b+c\gamma=0$ and $1,\gamma$ are independent over $\mathbf Z/N$ by reducing successively modulo $p$. Intersecting with translates of all elliptic curves of rational slope makes the matrix positive semidefinite, and $\nu=u+w>0$.

The canonical translations on $\pi^*\mathcal O(C)$ over $\Gamma$ commute. For the line $\mathcal O_E(N[0])$ the theta commutator on $E[N]$ is the Weil pairing or its inverse, with the same convention on the three factors. This also follows in the lattice $\mathbf Z+\tau\mathbf Z$: lifts of translation by $(i+j\tau)/N$ in the multiplicative coordinate have multiplier $x^{-j}$, and the commutator with $(i'+j'\tau)/N$ is $\zeta_N^{i'j-ij'}$. Lines in $\operatorname{Pic}^0$ contribute a trivial commutator on $X[N]$, since they are $N$th powers of algebraically trivial lines and their commutator is $N$-torsion by bimultiplicativity. Using multiplicities $u-v,w-v,v$ on the pullbacks by $1,\gamma,1+\gamma$ gives exponent $\nu+s v$, hence $N\mid \nu+s v$. Since $|v|\le\nu/2$, we have $\nu\ge2N/3$.

The projection formula gives $D_Y\cdot C=N\nu$ and $C^2=2(uw-v^2)\le\nu^2/2$. If $\mu=\operatorname{mult}_0 C\ge1$, blowing up at zero gives $C^2\ge\mu(\mu-1)$ by adjunction and the absence of rational curves in $Y$. Thus $D_Y\cdot C\ge\sqrt2 N(\mu-1)$, and also $D_Y\cdot C\ge2N^2/3$. For $\mu\ge\sqrt2N/3$ use the first bound and otherwise the second to get $D_Y\cdot C\ge(\sqrt2 N-3)\mu$. The inequality extends by additivity to any effective divisor. A nonzero section in the asserted kernel has divisor $Z\equiv dL_0$. Its pushforward has multiplicity at least $kN^2$ at zero by étaleness and has intersection $2dN^2$ with $D_Y$, contrary to (4).

## 3. The marked group model and its complete flags

Fix $k,d,N,\gamma$. By Pazuki, *Theta height and Faltings height*, Bull. Soc. Math. France 140 (2012), Def. 3.1 and Th. 3.4(i)–(v), take a marked Moret–Bailly model $\mathcal E$ for $(E,\mathcal O_E(d[0]), E[N])$. Enlarge its number field to a finite Galois $K/\mathbf Q$ which defines the chosen splitting data. Theorem 3.4(iv) gives the base-changed model and the same direct-image lattice after scalar extension. The product $\mathcal X=\mathcal E^2$, with the external product $\mathcal L$ of the two cubist lines, is a marked model for $(X,L_0^d,\Gamma)$: the component sections and cubical structure are products, and the finite flat extensions of the two polarization kernels for the squared lines have finite flat product. Write $V=\pi_*\mathcal L$ for the locally free sheaf of sections (here $\pi$ denotes the structure map only in this paragraph). Its rank is $n=d^2$. Its Hermitian metric is the $L^2$ metric with Haar probability. The normalized Arakelov slope and the degrees of the fibers are
$$
 {\widehat{\deg}(\det V)\over [K:\mathbf Q]n}
 =-h_F(E)+\tfrac12\log(d/(2\pi)),\qquad
 {\widehat{\deg}(x^*\mathcal L)\over[K:\mathbf Q]}=0
 \quad(x\in\Gamma).
 \tag{5}
$$
These are Theorem 3.4(v),(ii), using additivity $h_F(E^2)=2h_F(E)$ with the exterior-product Hodge metric. Any convention changing stable heights by an absolute constant has only an $O_k(1)$ effect below. The chosen generic isomorphisms and markings can all be defined over $K$, since there are only finitely many. An extension including the finitely many chosen local good-reduction data is harmless; one can equivalently work locally over their composita.

The cotangent lattice $\omega=0^*\Omega^1_{\mathcal E/\mathcal O_K}$ is the semistable Hodge lattice. In fact Bosch–Lütkebohmert–Raynaud, *Néron Models*, §7.4, Prop. 3, proves that the canonical morphism of each smooth separated semistable model into the Néron model is an open immersion inducing an isomorphism on identity components. Cor. 4 gives base-change compatibility there. At a good place the Néron special fiber is connected; thus the open model containing the identity component is the full good abelian scheme. At another place every marked point still lies in the chosen smooth model by Def. 3.1, and translation by its section identifies its conormal with $\omega\oplus\omega$. In particular $\widehat{\deg}(\bar\omega)/[K:\mathbf Q]=h_F(E)$ with the Faltings metric. This argument does not require extending a section through a component omitted by the model.

For $x\in\Gamma$ take the direct image $J_x$ of $\mathcal L$ on the closed thickening defined by $\mathcal I_x^k$ of its section. The filtration by powers of $\mathcal I_x$ has quotients
$$
 x^*\mathcal L\otimes \operatorname{Sym}^i(\omega\oplus\omega)
 \simeq \bigoplus_{a+b=i} x^*\mathcal L\otimes\omega^{\otimes i},\qquad 0\le i<k .
 \tag{6}
$$
Indeed smoothness makes the section a regular immersion; its associated graded algebra is the symmetric algebra of its conormal. The thickening is finite locally free over the base (locally this is a truncated polynomial ring as module); the assertions also follow by the finite filtration with locally free factors. Different points are treated in their **external direct sum** $J=\bigoplus_x J_x$ even when they meet above $p$. Order the points and the two fixed elliptic factors once and for all, then give (6) a total ordering refining increasing total order within each point's jets. For instance order first by total order, then by point, then by the first monomial exponent. The kernels of successive projections to these lines give a complete decreasing flag with saturated steps. Each line $G_i$ in this flag carries the torsion-fiber metric times the power of the Hodge metric, so its normalized degree is $o_i h_F(E)$, where $o_i$ is its order. Evaluation is an **integral** map $V\to J$ at every finite place, by restriction of sections to the specified thickenings. No basis of global sections, choice of a differential unit at every place, or basis of higher derivatives on a torus is needed. In particular (6) uses coefficients of powers, with no factorial denominators at primes dividing $k!$.

## 4. One exterior coefficient over $K$ and its norms

Write the resulting $K$-flag as $J=F_1\supset F_2\supset\cdots\supset F_{b+1}=0$, with $G_i=F_i/F_{i+1}$. The map $f:V\to J$ has generic rank $n$ by (4). For increasing $n$-tuples $I=(i_1,\ldots,i_n)$ order them lexicographically. In the $n$th exterior power let $W_I$ be spanned by exterior basis vectors with index at least $I$ in an adapted basis. Replacing an adapted basis changes its $i$th vector by a nonzero multiple plus vectors with strictly larger indices. On wedges any nonzero term obtained by replacing indices has componentwise greater or equal sorted indices. This proves basis independence of $W_I$ and gives the canonical quotient
$$
 W_I/W_{>I}\simeq G_{i_1}\otimes\cdots\otimes G_{i_n}.
$$
There is also such a flag over $\mathcal O_K$: at each local ring choose generators of the graded lines and successively lift them. The same triangular calculation on overlaps, now with unit diagonal, identifies the integral quotients and makes every step a direct summand locally. Choose the *first nonzero* generic exterior coefficient: equivalently take $I$ such that $\wedge^n f(\det V_K)$ lies in $W_I$ but not in $W_{>I}$. Its projection is a **single** nonzero $K$-map
$$
 s:\det V_K\ \longrightarrow\ G_{i_1,K}\otimes\cdots\otimes G_{i_n,K}.
 \tag{7}
$$
This one index set is used at every finite and infinite place.

For a finite place $v$ let $s_v$ be the sum of the Smith exponents of $f$ between the indicated lattices, measured using a uniformizer. Taking the exterior power of a Smith decomposition puts $\wedge^n f(\det V)$ in $\varpi_v^{s_v}\wedge^n J$. Intersecting with $W_{I,K_v}$ gives $\varpi_v^{s_v}W_{I,\mathcal O_v}$ by saturation. The projection to the integral quotient shows $\operatorname{ord}_v(s)\ge s_v$. This proof only uses Smith bases to bound the *whole exterior vector*. The quotient in (7) was fixed before choosing such bases.

At a complex embedding translate the analytic coordinates $w_1,w_2$ on the two copies of $\mathbf C/(\mathbf Z+\tau\mathbf Z)$ to the chosen point. The cubist metric has invariant curvature. A holomorphic frame of $\mathcal L$ of norm one at the point can be chosen on a small polydisc with squared norm
$$
 \exp\bigl(-\pi d(|w_1|^2+|w_2|^2)/y\bigr).
$$
Indeed the log ratio of this model metric to a local metric of the bundle is pluriharmonic, hence the real part of a holomorphic function on the polydisc; rescaling the frame gives the formula. The $w^\beta$ times this frame, truncated at total degree $k$, split the analytic jet space. Declare these basis lines and the summands for distinct torsion points orthogonal. Give each its product norm from the value of the frame and the cotangent factors, so the squared norm of the basis vector of order $i$ is $(c_F y)^i$; $c_F$ is the universal normalization constant in $\|dw\|_F^2=c_F y$. The induced norm on every canonical graded line in (6) is the specified one. Changing a frame alters higher-order coefficients triangularly, and the two ordered linear coordinates span the two prescribed factor cotangents. Hence the splitting is adapted to the **original** $K$-flag, even though no global Taylor coordinates or Gaussian frame were chosen. The orthogonal exterior quotient for $I$ has exactly the tensor norm in (7); this proves $\|s\|_\sigma\le\|f\|_\sigma^n$.

Put $r=\frac14\min(1,\sqrt{y/d})$. This polydisc embeds in the product and the Gaussian squared norm on it is at least $e^{-\pi/8}$. Integrating the squared holomorphic expansion in the two disks with probability Haar density $1/y^2$ shows, by orthogonality, that for its coefficient $A_\beta$,
$$
 |A_\beta|^2\le {\rm e}^{\pi/8}\pi^{-2}
 (\beta_1+1)(\beta_2+1)y^2r^{-2|\beta|-4}\|\phi\|_2^2.
$$
Multiplication by $(c_F y)^{|\beta|}$ and $y/r^2\le16\max(d,y)$ give, on summing over all $N^2$ points and all $|\beta|<k$,
$$
 \log\|f\|_\sigma\le \log(2N)+C_k+
                \tfrac{k+1}{2}\log(2+d+y).
 \tag{8}
$$
The bound uses the global norm separately for each disk, so overlapping disks cause no change. All constants are effective; e.g. the sum of $(\beta_1+1)(\beta_2+1)\max(1,c_F)^{|\beta|}$ over this finite set is allowed. The argument uses ordinary coefficients, not differentiated coefficients.

For $v\mid q$ use $n_v=[K_v:\mathbf Q_q]/[K:\mathbf Q]$ and $e_v=e(K_v/\mathbf Q_q)$. The Arakelov degree of the line of (7), evaluated on its nonzero section, or equivalently the product formula, gives
$$
 {1\over n}\sum_{v\text{ finite}} n_v\,{s_v\over e_v}\log q
 \le \left(1+{N^2\Sigma_k\over d^2}\right)h_F^+(E)
       +O_k\bigl(\log(2N)+\log(2+h)\bigr),\qquad
 \Sigma_k={k(k^2-1)\over3}.
 \tag{9}
$$
Here $h_F^+=\max(0,h_F)$. Indeed the normalized degree of the target in (7) is $h_F(E)\sum_{i\in I}o_i$. At order $j$ there are only $N^2(j+1)$ available lines. Thus $\sum_{i\in I}o_i\le N^2\sum_{j<k}j(j+1)=N^2\Sigma_k$. Subtract the normalized degree of $\det V$ in (5), add the archimedean upper bound in (8), and divide by $n=d^2$. We always take $d\le kN$. This proves (9) without assuming compatibility of the Smith bases and without estimating a sum of archimedean norms of unrelated minors.

## 5. Thickness and the Smith lower bound at a genuine contact

At $q\in U\cup V$ we work over a finite unramified extension of $\mathbf Q_q$ and then the tame extension $t^e=q$. To see the exact parameters take a local minimal short model $y^2=x^3+a_4x+a_6$ ($q\ge5$), $\delta=v_q(\Delta)$, $e=12/(12,\delta)$ and $u=e\delta/12$. Integrality of $j$ gives $\delta=\min(3v_q(a_4),2v_q(a_6))$: a strict cancellation when the two terms have equal valuation would give a pole. At a contact precisely one of the two invariants has positive normalized valuation. Minimality and $3\nmid v_q(j)$, respectively odd $v_q(j-1728)$, give $e\in\{3,6\}$, respectively $e=4$. In detail $\delta$ belongs to $\{0,2,3,4,6,8,9,10\}$; at $U$ it equals $2v_q(a_6)$ and lies in $\{2,4,8,10\}$, at $V$ it equals $3v_q(a_4)$ and lies in $\{3,9\}$. In the coordinates $x=t^{2u}X,\ y=t^{3u}Y$ the model has unit discriminant. At $U$ the coefficient of $X$ vanishes modulo $t^m$, with $m/e=v_q(j)/3$, and the constant coefficient $q^{-\delta/2}a_6$ lies in the unramified base. At $V$ the constant coefficient vanishes modulo $t^m$, with $m/e=v_q(j-1728)/2$, and the coefficient of $X$ likewise belongs to the unramified base. Reducing modulo $t^m$ identifies our curve with the corresponding good $j=0$ or $1728$ model. Inertia $t\mapsto\zeta_e t$ descends via $(X,Y)\mapsto(\zeta_e^{2u}X,\zeta_e^{3u}Y)$ on the conjugate model. Its torsion action on the thickening is exactly the indicated scaling on the fixed reference curve: $N$ is invertible and all sections of the finite étale $N$-torsion of the reference are unramified. The inertia image has the asserted exact order since a nonidentity reference automorphism has at most four geometric fixed points. Its determinant is one. Thus for each power $\gamma$ of this inertia and each place with this marking, our $N^2$ points of $\Gamma_\gamma$ lie modulo $t^m$ on the graph of an automorphism over the thickening. Finite base change scales the thickness and ramification index by the same factor. All field choices can be put inside one further finite Galois extension, as in §3.

Here is the integral estimate for any such good place, writing $t$ for the working uniformizer and $m$ for the scaled thickness. The ideal $I$ in the good product is locally $(t^m,g)$ along the graph's special divisor $Z$, and the unit ideal away from $Z$. Indeed over the thickening the graph is the inverse image of the zero section under the smooth difference map $(P,Q)\mapsto Q-\alpha(P)$. The reduction of $g$ is a local equation of the Cartier divisor $Z$. For $0\le b<d/2$ the line $\mathcal L_s(-bZ)$ on the special product is ample with $d^2-2bd$ sections and zero higher cohomology. Conjugating the second factor by $\alpha^{-1}$ on the special fiber sends $Z$ to the diagonal and preserves $L_0$. The class is $(d-2b)(D_1+D_2)+b\,\operatorname{add}^*[0]$. Its self-intersection is $2(d^2-2db)$. Vanishing holds in all characteristics by prime-to-characteristic multiplication and trace, the theorem of the cube for symmetric bundles, and Serre vanishing, followed by Riemann–Roch. Here cubist extension agrees on a good DVR with $\mathcal O(dD_1+dD_2)$ up to a line from the base: the good fiber is irreducible and any difference of extensions with identified generic bundles is a vertical divisor. Its local common rescaling affects both source and targets compatibly.

Sections of $I^b\mathcal L$ map **onto** $H^0(\mathcal L_s(-bZ))$. For clarity set $F_a=(I^b:t^a)\mathcal L$ for $0\le a\le mb$. Its image on the special fiber is $\mathcal L_s(-(b-\lfloor a/m\rfloor)Z)$. Locally the colon generators are $t^{\max(m(b-j)-a,0)}g^j$, $0\le j\le b$. To increment $a$, group the generators with zero $t$-exponent in the smallest such power of $g$; reduction modulo $t$ shows the remaining multiplier is a multiple of $t$ since $\bar g$ is a nonzerodivisor. This proves the formula by induction, and gives the exact sequence with kernel $tF_{a+1}$ and the displayed image for each $a<mb$. Since $F_{mb}=\mathcal L$, properness and Nakayama give $H^1(\mathcal L)=0$ by reduction. Descending induction in the sequences, using the vanishing just established on the special fiber at each $j\le b$, proves the claimed surjection when $a=0$. Thus these sections reduce in the **source lattice** to a subspace of dimension $d^2-2bd$.

For the ideal $J_x$ of each marked section, $I\subset (t^m)+J_x$; modulo $J_x^k$, its $b$th power for $b\ge k$ has image divisible by $t^{m(b-k+1)}$. In Smith coordinates, reductions of source vectors having evaluations divisible by $t^l$ lie in the span of the indices with exponent at least $l$. Accordingly for $m(b-k)<l\le m(b-k+1)$ at least $d^2-2bd$ Smith exponents are $\ge l$. Sum these disjoint blocks for $k\le b<d/2$. With the $K_v$ normalization restored this gives
$$
 {s_v\over e_v}\ \ge\ {m\over e}\,H_k(d),\qquad
 H_k(d)=\sum_{k\le b< d/2}(d^2-2bd)
       =d(d/2-k)(d/2-k+1).
 \tag{10}
$$
On the right $m/e$ is the original normalized valuation $v_q(j)/3$ or $v_q(j-1728)/2$. In particular $H_k(d)/d^2\ge d/4-k$. The product may have different marked sections even above a single geometric point in residue characteristic $p$; such places require only the integral assertion of §3, and are excluded from (10).

## 6. Summing actual graphs and taking the limit

At an active cubic prime the cyclic inertia contains both norm-one elements of order three in the Cartan, regardless of which generator the marking chooses. If there is no such element, $U$ is empty. The pair of elements has reductions of order three and consists of the Teichmüller lifts, with trace $-1$. At a linear quartic prime there are in the Cartan the same two elements of order four and determinant one at every such place, of trace zero. Their reduction cannot be scalar: a scalar of determinant one has order at most two modulo $p$, and reduction has $p$-primary kernel. Each available pair therefore gives (4), and (10) applies at every associated place for either chosen member. The sum of the $n_v$ above a fixed rational prime is one.

For the antilinear primes use the whole list $\gamma(z)=t\bar z$, $\operatorname{Norm}(t)=-1$, in the unramified quadratic ring modulo $N$. Each satisfies $\gamma^2=-1$, has determinant one and trace zero and is nonscalar modulo $p$. The norm onto $(\mathbf Z/N)^\times$ is surjective: first use the finite-field norm, then lift by the surjective trace on consecutive principal-unit quotients. The list length is $N(1+1/p)$, including a map and its negative as separate elements. For each individual place $v$ above an antilinear quartic contact, exactly two list members belong to inertia, the two primitive elements of its order-four group. Consequently summing the separate inequalities (9) over the finite list, and retaining only these positive contributions in (10), gives
$$
 {H_k(d)\over d^2}W
 \le N(1+1/p)\left[
 \left(1+{N^2\Sigma_k\over d^2}\right)h_F^+
 +O_k(\log(2N)+\log(2+h))\right].
 \tag{11}
$$
The factor two from the two members cancels the denominator two in the local quartic thickness. A different nonzero $K$-determinant for each different $\gamma$ in this finite sum is legitimate. Within each inequality it is exactly the same determinant at all places. Counting the full list avoids any need for a transitive Galois action on it. At the linear quartic and cubic primes the analogous estimates, with one chosen map per type, have no list-length cost and left sides $H_k(d)/d^2$ times, respectively, $\frac12\sum_{V_{\rm lin}}v_q(T)\log q$ and $\frac13\sum_U v_q(A)\log q$.

Fix $k$ and a positive rational $\lambda<1/\sqrt2$. Take $d=2\lfloor\lambda kN/2\rfloor$. For all sufficiently large $N$ it satisfies $2k\le d<k(N/\sqrt2-3/2)$. We have
$$
 H_k(d)/d^2=\lambda kN/4+O_k(1),\qquad
 {N^2\Sigma_k\over d^2}={k^2-1\over3\lambda^2 k}+O_{k,\lambda}(1/N).
$$
Combining (3), (9)–(11) gives both weighted linear sums $O_{k,\lambda}(h/N)$ and
$$
 {1\over h}\sum_{q\in V}v_q(T)\log q
 \le (1+1/p)\left({1\over3\lambda k}
            +{1-1/k^2\over9\lambda^3}\right)+o_{k,\lambda}(1).
 \tag{12}
$$
All errors are effective and uniform above a threshold in $N$, independently of $E,p,a$. For example (3) and the monotonic decrease of $\log(2+x)/x$ imply an $O_{k,\lambda}(\log(2N)/N)$ error after enlarging a fixed lower threshold. Given any desired error first choose $\lambda$ sufficiently close below $1/\sqrt2$, then $k$ sufficiently large, then $N$ sufficiently large. Thus the bracket in (12) approaches $2\sqrt2/9$. Formula (2) now proves (1). The input concerns every actual $p^a$, in particular towers with $p$ fixed. Having all prime powers at most $M$ bounds the original product by $\operatorname{lcm}(1,\ldots,\lfloor M\rfloor)$.

## 7. A simple prime at 1728 and denominators and conductors of unrestricted support

For every real $C\ge1$ there is an effective $M(C)$ with the following property. Suppose some prime $q\ge5$ satisfies
$$
 v_q(j-1728)=1,\qquad \max(|A|,B)\le Cq^3.
 \tag{13}
$$
Then **every** actual $p^a$ under consideration is at most $M(C)$. Their product has the lcm bound above. There is no hypothesis on the actual quadratic field, the Mordell mark, the number or depth of poles, or any other contact. If $q\ne p$, the single summand in (12) is $\log q\ge(h-\log C)/3$. For example, $k=128$, $\lambda=12/17$ give the rational upper limiting coefficient
$$
 {42\over41}\left({1\over3(12/17)128}
       +{1-1/128^2\over9(12/17)^3}\right)<{328\over1000}<{1\over3}.
$$
The strict gap and (3) bound $N$ effectively under (13). If $q=p$ it was excluded from (12); instead use $p\le N\le C_0(1+\log C+3\log p)$ from (3), bound $p$ effectively and then apply the same inequality to $N$. This separate case is important for the stated unrestricted prime. More generally (12) bounds levels whenever the weighted positive odd $1728$ contacts *away from* $6p$ exceed $(42/41)(2\sqrt2/9)h$ by a fixed fraction of $h$. Replacing the bound on that sum by the full logarithm of the numerator of $j-1728$ would incorrectly include primes of even valuation.

One example is $j=(12\pm q)^3$ for prime $q>3$: the difference of cubes has $q$-adic valuation one since the linear coefficient in $q$ is $\pm432$, and (13) holds with an absolute $C$. The same conclusion for a previously constructed family of cubes $j=s^3$ requires the stated prime condition on $s-12$, or another independent instance of (13).

The other two genuine contact supports can grow at will. Fix any $B\ge1$ and any finite disjoint sets $U_0,V_0$ of primes $\ge5$ outside $B$. Take $q\equiv1$ modulo $\operatorname{rad}(B)\prod_{\ell\in U_0\cup V_0}\ell^2$ and put
$$
 A=1728B+q(q^2+c).
$$
Choose a nonzero fixed integer $c$ by the Chinese remainder theorem with $c\equiv0$ modulo $\operatorname{rad}(B)$, with $A\equiv\ell$ modulo $\ell^2$ for every $\ell\in U_0$, and $A-1728B\equiv\ell$ modulo $\ell^2$ for every $\ell\in V_0$ (use $q=1$ in these congruences). There are infinitely many prime $q$ in this progression. Restrict to $q>|c|$ and $q>\max(6,1728B)$. Then $(A,B)=1$, $v_q(j-1728)=1$, and $\max(|A|,B)\le3q^3$; the true supports include $U_0,V_0$ and the denominator is exactly the prescribed $B$. Thus one constant $M(3)$ works simultaneously, including arbitrary preassigned pole orders. The finitely many rational CM invariants can be omitted; the $j$ here tend to infinity. These constructions assert uniformity on (13), not a bound on all rational invariants.

There is also an effectively constructible **single auxiliary residue condition**, independent of $B,U_0,V_0$, making every mod-$p$ image for $p>37$ surjective on a subfamily of (13) for a fixed $C$. Let $D$ be the product of all primes in $(37,M(C)]$ (if the interval is empty there is nothing more to impose). Choose a nonzero integer $t$ with $2t\equiv5\bmod D$, then a prime $r>\max(M(C),t^2,3)$ with $r\equiv1\bmod D$, $r\equiv11\bmod12$. Existence follows by Dirichlet, and exhaustive search terminates. By Waterhouse, *Abelian varieties over finite fields*, Ann. Sci. ENS (4) 2 (1969), Th. 4.1(1), pp. 536–537, there is an elliptic curve over $\mathbf F_r$ of trace $t$, since $(t,r)=1$ and $|t|\le2\sqrt r$. It is ordinary. Its invariant $j_r$ is neither $0$ nor $1728$: in this characteristic cubing is bijective, giving trace zero for $y^2=x^3+b$, and the involution $x\mapsto-x$ with $-1$ nonsquare gives trace zero for $y^2=x^3+bx$. A finite search over short Weierstrass models determines such $j_r$.

Impose $r\nmid B$ and $j\equiv j_r\bmod r$. A good model with this $j$ over $\mathbf Q_r$ exists by the usual rational formula for $j$ with $j,j-1728,6$ units (for instance $y^2=x^3-3k x-2k$, $k=j/(j-1728)$). Its reduction differs from the chosen curve by at most a quadratic twist. Every other local form with the same $j$ is another quadratic twist, because the automorphisms are $\{\pm1\}$. Thus at every $p\mid D$ the image of a Frobenius lift has eigenvalues $2,1/2$ up to a simultaneous sign: the determinant is $r\equiv1$ and the trace is $\pm5/2$. These are distinct and their sum is nonzero for $p>37$. In a nonsplit Cartan all split semisimple elements are scalar, and in its outer coset all traces vanish. Scalar twisting preserves these exclusions, including a ramified quadratic twist. This rules out every remaining nonsplit case. The established classification over $\mathbf Q$ for non-CM curves and $p>37$ rules out any other proper image (equivalently use Furiò–Lombardo, *Serre's uniformity question and proper subgroups of $C_{ns}^+(p)$*, Th. 1.5, and its cited Borel, split and exceptional exclusions). In the preceding CRT construction take $r$ disjoint from $B,U_0,V_0$, require $q\equiv1\bmod r$ and $c\equiv B j_r-1728B-1\bmod r$. If some of the prescribed supports use this fixed $r$, choose another qualifying auxiliary prime outside them; $M(C)$ itself is unchanged. For the cube family apply the construction with its absolute $C$. Cubing is bijective modulo $r$, so if $x_r^3=j_r$, the progression $q\equiv \pm(x_r-12)\bmod r$ gives the corresponding $(12\pm q)^3\equiv j_r$. Its residue is nonzero because $j_r\ne1728$, hence it contains infinitely many primes. This proves simultaneous full mod-$p$ images for all $p>37$ on these infinite families, without making any claim that every original $E$ satisfies (13) or the auxiliary congruence.

For comparison, with $\eta$ chosen so $c_\eta=5/6+(42/41)\sqrt2/9+\eta<1$, (1) gives $\log\mathcal R\le c_\eta h$ above an effective level. An abc bound of exponent $1+\epsilon<1/c_\eta$ bounds every such $h$, then every level by (3): remove the gcd of $A,T,1728B$, which divides $1728$, before applying abc to $T+1728B=A$. This last implication assumes abc. The mass bound (12), criterion (13), and the auxiliary-residue constructions have no abc hypothesis. The general primitive marked case with no such contact or bound on the radical remains open here.

## 8. Quantitative dependence and two unrestricted-denominator consumers

All assertions in this section use the unconditional contact inequality, not abc. Write
$$
 c_*={42\over41}{2\sqrt2\over9}<\frac13.
$$

First, the bound in (13) may be chosen with
$$
                     M(C)\ll 1+\log C\qquad(C\ge1),                    \tag{14}
$$
with an effective absolute implied constant. Fix $k=128,\lambda=12/17$ once. The coefficient displayed in §7 is the exact rational number
$$
 {15759580548096\over48139604066304}<\frac{328}{1000}.
$$
Choose a fixed real $c'$ strictly between this number and $1/3$. By the uniform error estimates and (3), above one absolute level threshold the total odd-contact mass away from $6p$ is at most $c'h$. If $q\ne p$ in (13), then
$(h-\log C)/3\le\log q\le c'h$, whence
$h\le\log C/(1-3c')$. Equation (3), or the absolute threshold if it was not exceeded, proves (14). If $q=p$, (3) gives
$p\le C_0(1+\log C+3\log p)$. Above an absolute threshold one has $3C_0\log p\le p/2$, so $p\ll1+\log C$; substituting into the same inequality for $N$ proves (14) again. In particular the lcm bound and the elementary Chebyshev bound show that the entire product of attained prime powers is at most $\exp(C_1(1+\log C))$ for an absolute effective $C_1$.

For a nonzero integer $n$, put
$$
       c_2(n)=\prod_{\ell\ {\rm prime}}\ell^{v_\ell(|n|)\bmod 2}.
$$
Consider a rational cube
$$
       j=(a/b)^3,\qquad (a,b)=1,\quad b>0,\qquad
       V=a^2+12ab+144b^2.
$$
For every fixed $\delta>0$, the condition
$$
 \log c_2(V)\ \ge\
 \left({42\sqrt2\over123}+\delta\right)\log V                         \tag{15}
$$
bounds every actual $p^h$ effectively in terms of $\delta$ alone, and hence bounds their full product. In particular the conclusion holds with an absolute constant whenever $V$ is squarefree. The denominator $b$, the linear factor $a-12b$, and their prime supports are unrestricted.

Here is the verification of (15). Set $L=\max(|a|,b)$, so the height in this note is $h=3\log L$. The positive definite form
$V=(a+6b)^2+108b^2$ satisfies $V\asymp L^2$ with absolute constants, hence $\log V=2h/3+O(1)$. For example, if $|a|\ge24b$, its first square is at least $9a^2/16$; in the complementary range its second term is at least $3L^2/16$, and $V\le157L^2$. The identity
$$
          a^3-1728b^3=(a-12b)V
$$
and the congruence $V\equiv432b^2\pmod{a-12b}$ show that
$\gcd(V,a-12b)\mid432$, since $\gcd(V,b)=1$. Thus at every prime other than $2,3$, the parity of a valuation coming from $V$ is unchanged in the numerator $T$. The total odd-contact mass away from $6p$ is therefore at least
$\log c_2(V)-\log6-\log p$. Under (15) it is at least
$$
                 c_*h+\frac{2\delta}{3}h-O_\delta(1)-\log p.
$$
This contradicts (12) for unbounded actual $N=p^a$: its upper limiting coefficient is at most $c_*$, and $\log p/h=o(1)$ uniformly by (3). The uniform effective threshold in (12) and (3) gives the claimed effective bound. Since $42\sqrt2/123<1$, a fixed positive $\delta$ with this coefficient plus $\delta<1$ covers the squarefree case. Non-CM excludes $a-12b=0$.

There is a second simple consumer: if $3j$ is a nonzero rational square and $T=A-1728B$ is squarefree up to sign, then all actual prime powers and their entire product have an absolute effective bound. Indeed $A>0$ and $A/(1728B)=j/1728$ is a rational square. Thus there are positive integers $c,u,v$ such that $A=cu^2$, $1728B=cv^2$. Since $E$ is non-CM, $u\ne v$, and
$$
 |T|=c|u-v|(u+v)\ge\sqrt{\max(A,1728B)}\ge e^{h/2}.
$$
Squarefreeness makes the odd-contact mass away from $6p$ at least $h/2-\log6-\log p$. This exceeds the upper limiting coefficient $c_*h$ in (12), again with an effective uniform margin. This argument includes arbitrary denominators. Neither this condition nor (15) is asserted for every original curve.

## Sources and verification of the integral-model inputs

The graph strategy is attributed above to Hamada's explicitly identified Hexagon preprint, rather than to the unrelated use of the same numeric identifier on another archive. The full argument needed at attained prime powers, including the single globally chosen exterior coefficient, is supplied in §§2–6.

For the marked integral model, the inputs are Fabien Pazuki, [*Theta height and Faltings height*](https://pazuki.perso.math.cnrs.fr/index_fichiers/Theta%20Height%20and%20Faltings%20Height%20BSMF2012.pdf), Bull. Soc. Math. France 140 (2012), Definition 3.1 and Theorem 3.4(i)–(v), and Bosch–Lütkebohmert–Raynaud, [*Néron Models*](https://www.math.stonybrook.edu/~kamenova/homepage_files/Bosch_Raynaud_Neron_Model_tc.pdf), §7.4, Proposition 3 and Corollary 4, printed pp. 182–183. The latter proposition identifies the identity component of the smooth separated semi-abelian model with that of the Néron model, and its corollary supplies the asserted base-change compatibility. For the auxiliary ordinary curve in §7, the exact existence statement is William C. Waterhouse, [*Abelian varieties over finite fields*](https://www.numdam.org/article/ASENS_1969_4_2_4_521_0.pdf), Ann. Sci. ENS (4) 2 (1969), Theorem 4.1(1), printed pp. 536–537.

The root and an independent reader checked all 31,464 characters of the source proof; a further reader checked the zero estimate, the local Smith calculation, the graph counts and the family constructions. The root separately read the cited integral-model and ordinary-existence statements and verified the displayed rational constant by integer arithmetic. Section 8 gives the additional root derivations in full. These checks do not turn the final abc implication into an unconditional assertion.
