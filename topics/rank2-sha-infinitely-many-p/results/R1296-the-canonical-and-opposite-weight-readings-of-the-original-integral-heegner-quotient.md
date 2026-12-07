# R1296. The integral relative Heegner coordinate on the whole marked deformation disk

**Proved.** The original odd-layer Heegner relation extends to the integral marked deformation disk. Its positive-weight ratios can be computed from two fixed sequences of algebraic numbers. Each required congruence class contains infinitely many nonzero reference coefficients. Their local limits recover the original derivative and order, with no cross-prime nonvanishing assertion.

Use the two actual projected point systems on $A=E_{-72}$ and the original integral $F(t)\in\mathcal O_\Phi[[t]]$ of R1290, so that $F(0)=0$ and
$$
 y_{B,n}=F(\gamma-1)y_{E,n}
 \quad(n\ge1\ \text{odd}).
 \tag{1}
$$
All group-ring substitutions at finite level in this note use this convention for $t$. The original quadratic coefficient is a fixed nonzero scalar times $N_{\Phi/\mathbf Q_p}(F'(0))$. Keep the actual old projectors, their maps from the same system of marked CM modular-curve disks to $A$, and the strict tame-equivariant source chart of the second-shell calculation. We explain why (1) at all odd conductors yields an equality of integral formal germs for the same two sources. In particular one obtains characteristic-zero comparisons at every positive arithmetic weight divisible by $p+1$; no valuation of the reference point is divided out in the germ argument.

## One infinite sequence with the same central markings

Write $d=p+1$. At conductor $p^s$, $s=n+1$ even, the canonical source is quotiented by a primitive cyclic subgroup of order $p^s$. In the source's inert CM Tate lattice its target lattice is homothetic to $\mathbf Z_p p^{-s}+\mathcal O_\Phi$. The new special target is identified using relative Frobenius to power $s$. Its residue CM embedding has the original orientation at all these even levels. The orbit over a chosen wild label has the same $d$ tame units at each level. The integral source chart $u$ centered at the canonical lift admits this action exactly as $u\mapsto\zeta u$ for $\zeta\in\mu_d$. In this chart a level-$s$ target has valuation $1/(d p^{s-1})$ (Wewers, Proposition 4.6 and Corollary 4.7). The corresponding invariant argument $X_n=u_n^d$ has valuation $1/p^n$.

Here is the choice of fixed disk in using different $s$. There are only finitely many central elliptic curves, fixed old markings, old coefficients and prime-to-$p$ isogenies used for the B and E projectors. Enlarge the common unramified coefficient field so all their reductions are defined over its residue field. Relative Frobenius iterates of the entire special marked data are periodic over this field. After a power of Frobenius which is scalar on the supersingular CM elliptic curves, enlarge the exponent further to have the scalar act as the identity on the finite old marking. Such a power exists: a supersingular elliptic curve defined over a finite field has both Frobenius eigenvalues equal to roots of unity times the square root of the field cardinality, and a scalar power acts invertibly on the prime-to-$p$ marking. Alternatively transport from the central $j=0$ curve by the finitely many old prime-to-$p$ isogenies after defining these over the same field. Restrict to $s=2$ modulo such an even period. Then all special marked target curves are identified with their level-$2$ versions. The embeddings on the special formal groups are the same, since the extra scalar commutes with $\mathcal O_\Phi$. Any prime-to-$p$ central diamond induced by replacing one adelic representative by its homothetic lattice is likewise periodic on the fixed old level. The canonical lift of each framed CM disk, and the lift of every old marking, are unique in that disk. Thus the same two algebraic map germs evaluate the true old arrays along this infinite progression; their centers are the same, rather than a sequence of base points chosen separately. The arguments $X_n$ have distinct valuations. The class-number, test-vector and old-character normalizations are the common ones in (1), and the tame trace has the same $d$ terms, independent of $n$.

Let $w_i(u)$ be the original projected modular map minus its canonical-center value in the formal group of $A$, as in the second-shell calculation. The whole tame trace is the bounded formal map $W_i(X)=\sum_{\zeta}^{\widehat A}w_i(\zeta u)$ with $X=u^d$. Let $C_i$ be the formal part of the constant sum of the $d$ center values: subtract from it the unique tame torsion lift of its reduction in the supersingular target. It is in $\widehat A(p\mathcal O)$ over the fixed unramified field. Then the actual formal component of $y_{i,n}$ is $C_i\oplus W_i(X_n)$, where $\oplus$ is the actual formal group law. This subtraction is a group homomorphism on good points over the given local fields, because the prime-to-$p$ torsion lifts of a fixed residue sum add uniquely. It commutes with the local Galois action, the fixed twist and scalar extension on the physical component.

## An integral power-series action

Choose the same generator of the wild anticyclotomic quotient as in (1). By local reciprocity it is represented by an element $t_0\in 1+p\mathcal O_\Phi$ up to rational local scalars. Use the inverse representative if required by the convention for the class action. The corresponding action on every framed source disk is a formal automorphism, denoted $S$ on the tame quotient. To check equivariance at each $X_n$, multiplication by $t_0$ sends the chosen cyclic subgroup $C$ to $t_0 C$. On $p$-divisible quotients it gives the change of framing conjugated by relative Frobenius to power $s$; at the chosen even levels this has the same orientation. It commutes with the tame torus and fixes the residue labels. Approximating $t_0$ by CM elements congruent to one modulo the full old level gives the identical action on each chosen finite $p^s$ subgroup without moving any old labels. Prime-to-$p$ level lifts uniquely in the fine deformation disk. These facts identify evaluation of a source germ after $S$ at $X_n$ with $\gamma$ acting on its value; unramified coefficients are kept fixed. $S$ fixes zero and has derivative $1\bmod p$ there, by the ratio of the two embeddings of the CM action on the Hodge tangent. In particular $S(X)-X\in(p,X)^2$.

The formal maps $\widehat A((p,X)\mathcal O[[X]])$ admit the bounded operator
$$
 F(S-1)W=\bigoplus_{j\ge0} [f_j]_A (S-1)^j W,\qquad
 (S-1)W=W(SX)\ominus W(X),\qquad F(t)=\sum_{j\ge0} f_jt^j.
 \tag{2}
$$
The brackets use the continuous CM endomorphism of the height-two formal group in the given physical coefficient embedding. For a point germ in $(p,X)^a$, ordinary substitution by $S$ changes its parameter by $(p,X)^{a+1}$, since $S$ induces the identity on each graded quotient. The formal subtraction has exactly the same lower bound, by divisibility of $F_{\widehat A}(z,\ominus w)$ by $z-w$ with integral unit factor at the origin. Hence the $j$th term in (2) has order at least $j+1$. The formal sum converges, is integral, and specializes at every $X_n$ to the ordinary completed group-ring action. Indeed evaluation takes $(p,X)^j$ to elements of valuation at least $j/p^n$ and it intertwines $S$ with $\gamma$. Constants are killed because $F(0)=0$.

By (1), at every point of the chosen infinite progression the fixed bounded formal germ
$$
  (C_B\oplus W_B(X))\ominus F(S-1)W_E(X)
$$
is zero. A nonzero integral one-variable power series over the fixed complete unramified discrete valuation ring has only finitely many zeros of positive valuation, by Weierstrass preparation after removal of the common uniformizer power. Therefore the germ is identically zero. Setting $X=0$ gives $C_B=0$. In particular one has on this marked disk
$$
 W_B(X)=F(S-1)W_E(X).
 \tag{3}
$$
This step required the integral formal group and the global compatible $F$ across odd layers. Taking a characteristic-zero logarithm of the individual moving points before the bounded-function argument would not justify it.

## Arithmetic weight evaluations

At the canonical center choose the horizontal period ratio $\tau$ with $\tau(0)=0$ and nonzero derivative. The source CM de Rham module has its two horizontal eigenlines. Under $t_0$ the ratio of their scalar actions gives
$$ S^*\tau=b\tau,\qquad b=t_0/\bar t_0
$$
up to simultaneous inversion. This is the equivariance of the Gross–Hopkins period map, or the action on the two CM eigenlines in the horizontal de Rham trivialization. Here and only here $S$ also denotes the lift from the tame quotient back to the original disk. The same identification gives $\tau\mapsto\zeta\tau$ for the tame action, up to relabeling $\mu_d$. All these assertions are about the characteristic-zero formal germ at the center. Write
$$
 H_{i,m}=[\tau^m]\log_A w_i\bigl(u(\tau)\bigr),\qquad i=B,E .
$$
Taking the elliptic logarithm in (3) coefficient by coefficient at the center gives for every $k\ge1$
$$
 H_{B,kd}=F(b^{kd}-1)H_{E,kd}. \tag{4}
$$
Indeed the tame trace contributes $d$ to the retained coefficient on both sides. The $j$th difference multiplies a coefficient of weight $m$ by $(b^m-1)^j$. The coefficients $f_j$ are bounded and $b\in1+p\mathcal O_\Phi$, so these scalar sums converge. The interchange with the local formal logarithm is justified by first working at a sufficiently small subdisk where it converges, or by its finite Taylor polynomial at any fixed order and the coefficientwise $p$-adic convergence afforded by (2). Rescaling the common horizontal coordinate multiplies both $H_{i,m}$ by the same scalar. These are the two genuine projected modular-curve maps, with common transport by the old tame isogenies and their full fixed map normalizations.

A generator of $(1+p\mathcal O_\Phi)/(1+p\mathbf Z_p)$ has $v_p(b-1)=1$. For $m=kd$, $v_p(b^{kd}-1)=1+v_p(k)$. Under an infinite usual primary group for the original rank-two curve, (1) and the exact second-coefficient comparison impose $F(0)=F'(0)=0$. Integrality gives the necessary conditions
$$
 v_p(H_{B,kd})\ \ge\ v_p(H_{E,kd})+2(1+v_p(k))
 \quad(k\ge1,\ H_{E,kd}\ne0).
 \tag{5}
$$
If $H_{E,kd}=0$, (4) forces $H_{B,kd}=0$. One strict violation of (5), at any weight permitted to depend on $p$, suffices to prove usual primary finiteness at that prime. Neither the joint nonzero values in characteristic zero nor the finite degree of a local residue on its own verifies such a violation on infinitely many primes.

## The opposite arithmetic weights at the first quasi-canonical shell

The tame invariant disk also contains its first-shell point $X=\alpha=u_C^d$ (now $C$ is a subgroup of order $p$). The wild generator fixes each first-shell argument $u_C$, as its action on the cyclic lines factors through the tame quotient. The unramified quadratic height-two Gross–Hopkins period formula says that the Hodge denominator of $\tau$ has a simple zero at each $u_C$ and its numerator is nonzero there. One can use, for example, the explicit tiling formula and the first-shell calculation in R1273: these are statements about the height-two unramified formal deformation, applicable to the present framed source. They are unchanged by switching the initial CM model by an isomorphism of these framed formal deformations, with the uniformizer and CM orientation held fixed. After choosing one root $u_C$, the map $u\mapsto X=u^d$ has nonzero derivative at the root in characteristic zero. Thus $w=1/\tau$ on this branch is a local parameter at $X=\alpha$, and exactly $S^*w=b^{-1}w$. The choice of a different tame root only rescales this parameter by a common root of unity.

Define
$$
 H^\infty_{i,k}=[w^k]\log_A\!\bigl(W_i(X(w))\ominus W_i(\alpha)\bigr),\quad k\ge1 .
$$
Then the exact values are
$$
 H^\infty_{B,k}=F(b^{-k}-1)\,H^\infty_{E,k}\qquad(k\ge1). \tag{6}
$$
For the proof restrict (3) to a sufficiently small disk about the first-shell point. Subtracting the values at that point commutes with pulling back by $S$ because it is fixed. For passage to the infinite sum (2) on this smaller disk choose it inside a closed affinoid $|X|\le r<1$ with $r>|\alpha|$. The $(p,X)$-order bound in (2) gives uniform convergence there. Hence translated functions converge on a fixed disk, as do all their fixed Taylor coefficients by the analytic coefficient bound. On a smaller disk the ordinary formal elliptic logarithm applies to the centered differences. Equivalently apply it modulo successive fixed powers of $w$ and pass to the $p$-adic limit of coefficients. Since $S^*w=b^{-1}w$, the $j$th difference on degree $k$ is exactly $(b^{-k}-1)^j$. The $j=0$ constants are handled by the centering. This proves (6).

Already $k=1$ is a weight independent of $p$ on this branch. The value $H^\infty_{i,1}$ is the derivative of the *entire* marked tame group sum. In the original coordinate at the chosen $u_C$, put $g_i(u)=d\log_A w_i(u)/du$. The formula retaining all old branches is
$$
 H^\infty_{i,1}
   =\left(\frac{du}{dw}\right)_{u_C}
       \sum_{\zeta\in\mu_d}\zeta\, g_i(\zeta u_C).
 \tag{7}
$$
Thus its ratio, when defined, cancels the common period derivative. In particular an infinite usual primary group forces
$$
 v_p\left(\sum_\zeta\zeta\,g_B(\zeta u_C)\right)
 \ \ge\ 2+v_p\left(\sum_\zeta\zeta\,g_E(\zeta u_C)\right)
$$
when the reference sum is nonzero. This expression retains the nontrivial tame angle. The unweighted spherical relation $a_p=0$ on either modular form does not compute this sum. The derivative order is fixed, while the actual $p+1$ marked quasicanonical points and the finite character vary.

## Algebraic neighbor differential and the vanishing of the spherical opposite weights

There is an algebraic interpretation of (7). Choose the canonical CM predecessor of the target center, with all old markings transported backward by relative Frobenius; its prime-to-$p$ level lifts uniquely. On a sufficiently small characteristic-zero disk at the predecessor CM point the two projections from $X_0(p)$ are étale. Thus for each of the $d$ cyclic subgroups $C$ of order $p$ one has a local branch $l_C$ from the predecessor to its actual quotient, with the transported old level. Choose a common nonzero algebraic tangent vector $v$ at the predecessor (transported by the fixed old isogenies for old projected terms). Write $D_i(C)$ for evaluation of the algebraic differential $l_C^*\mathcal P_i^*\omega_A$ on $v$. This uses derivatives of algebraic morphisms with étale source projection at a characteristic-zero point, and makes each $D_i(C)$ algebraic.

Here the relative Frobenius of odd degree interchanges the CM tangent orientations. Relabel tame units so the target action on $u$ is $\zeta$, whereas on the predecessor's CM horizontal period coordinate $\tau_s$ it is $\zeta^{-1}$. The wild action on $\tau_s$ is correspondingly $b^{-1}$. The branches transform by $l_{tC}=t_{\rm target}\circ l_C\circ t_{\rm source}^{-1}$. This is the functoriality of deforming the cyclic isogeny with its two frames: on its special fiber relative Frobenius intertwines the two torus embeddings by conjugation, and at the canonical source multiplication by $t$ carries its chosen subgroup to $tC$. The old level stays fixed in the framed calculation by the same prime-to-$p$ lifting as above. In particular every branch intertwines the infinite wild subgroup, which fixes each order-$p$ line at that source. It follows that $w(l_C(\tau_s))=c_C\tau_s$ exactly. The value at zero is zero, both coordinates have the same wild scalar $b^{-1}$, and comparing formal coefficients leaves only the linear term since $b$ is not a root of unity. The coefficient $c_C$ is nonzero by étaleness and simple period coordinates. Tame equivariance then makes it the *same* $c$ at the $d$ subgroups.

Let $u_1(w)$ denote the inverse around the chosen first-shell root. Around $\zeta u_C$ the inverse for the target period $w$ is $\zeta u_1(\zeta w)$. Thus with the appropriate common indexing
$$
 H^\infty_{i,1}=\frac{1}{c\,d\tau_s(v)}
        \sum_{\zeta\in\mu_d}\zeta^{-1}D_i(\zeta C).
 \tag{8}
$$
In particular the ratio in (6) for $k=1$, when defined, is a ratio of two explicit algebraic weighted sums at the actual order-$p$ neighbors. The common period/tangent factor cancels. The relative phase in (8) is inverse to the one in (7) because differentiating the target argument on the true branch gives the additional factor $\zeta^2$.

For all orders, put $g_{i,\zeta}(w)=\log_A(\mathcal P_i(\zeta u_1(w))\ominus\mathcal P_i(\zeta u_1(0)))$ in the indicated local disk. In the original fixed old components this uses the same finite sums of point-map germs as above. Then $H^\infty_{i,k}=\sum_\zeta[w^k]g_{i,\zeta}$. On the other hand the order-$k$ predecessor period coefficient of the entire spherical Hecke trace is $c^k\sum_\zeta \zeta^k[w^k]g_{i,\zeta}$ because the true branch evaluates at $\zeta u_1(\zeta c\tau_s)$. The trace map has zero differential and zero positive Taylor coefficients: $T_p$ acts on each of the two eigen-isotypic source parametrizations with $a_p(B)=a_p(E)=0$, and finite old test projections commute with this good-prime correspondence. A constant point independent of the variable has no positive coefficient. Consequently $H^\infty_{i,k}=0$ for each $k\ge1$ divisible by $p+1$. This spherical vanishing by itself does not control (8), whose character is nontrivial.


## A fixed arithmetic sequence and nonzero reference terms in every required congruence class

For the canonical-center calculations choose even conductors $s$ in the progression for which relative Frobenius transport of the fixed central curve, its tame markings and all the old correspondences returns to their original marked special fiber. In the argument preceding (2) one may use the class $s=0$ modulo a sufficiently divisible even integer, instead of the class containing $2$. This returns the original fixed complex multiplication point in characteristic zero: it is a lift with the original quadratic maximal order at $p$, and uniqueness of its canonical lift identifies it with the canonical center. Fixed prime-to-$p$ markings lift uniquely. Fix a number field $L$ containing that marked point, the fixed old correspondences, their coefficients and the CM endomorphisms of $A$. After clearing the fixed test-vector denominators, the old projected sum defining each centered map is a morphism to $A$ on one common finite congruence cover. Indeed translations at fixed old places are finite-level algebraic degeneracy maps, old CM ideal isogenies give further such maps on a common refinement, and addition, subtraction and the coefficients in the CM order are algebraic operations on $A$. Finite coefficients in the two physical cubic-character projectors belong to that same CM field. Rational denominators multiply the resulting map into an algebraic morphism and do not affect any argument about zero. A further common isogeny on the target changes the two logarithmic coefficients by the same nonzero scalar.

Choose two eigenvectors in the de Rham cohomology of the fixed central elliptic curve over $L$, with one in its Hodge line. Parallel transport them *formally* in characteristic zero by the algebraic Gauss--Manin connection on the fine modular curve. In an algebraic local parameter the formal horizontal solutions have coefficients in $L$, recursively by the connection equation, including its integer divisions. The projective ratio of the varying Hodge line in this basis, vanishing at the center, is an $L$-defined formal coordinate $\tau_{\rm alg}$ by Kodaira--Spencer. The horizontal period coordinate in (4) with the same ordering differs from this one by multiplication by a nonzero local scalar: the two horizontal eigenlines and the two chosen initial lines agree. The scalars on the individual eigenvectors account for the whole projective change. Use an algebraic parameter and differential on the fixed CM target $A$. The coefficients
$$
 h_{i,m}=[\tau_{\rm alg}^m]\log_A(\mathcal P_i-\mathcal P_i(0))
 \in L \quad(i=B,E)
$$
are then one sequence independent of the sufficiently large inert study prime. In (4) the ratios $h_{B,m}/h_{E,m}$ are the ratios already present there. No claim about the integrality of the individual horizontal Taylor series is used.

For each inert $p$, each $h\ge0$ and any integer $a$, there is an $m>0$ satisfying
$$ m\equiv da\pmod{d p^h},\qquad h_{E,m}\ne0,\qquad d=p+1. \tag{9}$$
In fact there are infinitely many such $m$. Here is a complex proof for the actual reference map. Fix an embedding of $L$ into $\mathbf C$. At the old CM center $z_0\in\mathbf H\cap K$ the period ratio $\tau_{\rm alg}$ is a nonzero multiple of $(z-z_0)/(z-\bar z_0)$. This follows by writing the Hodge line in the flat Betti basis: its projective coordinate is $z$, and the two complex eigenlines at the CM center correspond to $z_0,\bar z_0$. Let $g_\zeta$ be multiplication by $\zeta$ in this disk coordinate, viewed as a real Möbius transformation of $\mathbf H$. Those $g_\zeta$ in $\operatorname{PGL}_2^+(\mathbf Q)$, for a root of unity $\zeta$, are precisely the ones with $\zeta\in\mu_6$. In fact the rational projective stabilizer of $z_0$ is $K^\times/\mathbf Q^\times$, with eigenvalue ratio $\alpha/\bar\alpha$ or its inverse; its torsion ratios are exactly $\mu(K)=\mu_6$, by Hilbert 90.

Write $N=dp^h$, $r=da$. The six rational rotations combine into one algebraic map $M$ on a common modular curve of finite level. Concretely sum the six translates of the old projected reference map as maps into $A$, after clearing denominators, and subtract their values at $z_0$. The necessary further level is fixed, because all six transformations are rational, and each has a usual finite-level correspondence. The sum is nonconstant. If it were constant, its logarithmic germ would vanish, thereby annihilating every positive canonical-center coefficient with index a multiple of $6$, hence of $d$. It would force the full reference tame group germ $W_E$ to vanish by the characteristic-zero logarithm. In (1) this would make the formal components of the reference points constant across wild conjugates in our progression, contradicting the nonzero global wild reference component. More explicitly its nonzero group-ring wild projection stays nonzero after tensoring global points with the local coefficient field and taking the elliptic logarithm on the original physical component, by the elliptic analytic subgroup theorem for algebraically independent Mordell--Weil generators over the endomorphism order. Alternatively the fixed tame-averaged reference has nonzero canonical-center coefficient by the same genuine nonconstant wild component at any one such layer.

Choose representatives $\zeta_j$ of $\mu_N/\mu_6$. Distinct $g_{\zeta_j}$ are pairwise unrelated by any left rational Möbius transformation. Pila--Tsimerman, *Ax-Schanuel for the $j$-function*, Duke Math. J. 165 (2016), Theorem 1.3, applies to the germs $z_j=g_{\zeta_j}z$ and their modular $j$-functions. A modular-polynomial relation between $j(z_j)$ and $j(z_l)$ would yield a rational Möbius relation between $z_j,z_l$ (use the finite Hecke branches at a generic argument), which was just excluded. The arguments $z_j$ generate $\mathbf C(z)$, so the theorem gives algebraic independence of all $j(z_j),j'(z_j),j''(z_j)$ over $\mathbf C(z)$. In particular the first derivatives are linearly independent over the algebraic closure of $\mathbf C(z,j(z_1),\ldots,j(z_t))$ inside a field of meromorphic germs. [Primary paper, Theorem 1.3](https://arxiv.org/pdf/1412.8255).

The pulled-back nonzero invariant differential of $M$ on its fine modular curve is locally $A_j\,d j(z_j)$ after each substitution, where $A_j\ne0$ is algebraic over $\mathbf C(j(z_j))$ since the fine level covers the $j$-line finitely. Thus the derivative of the filtered logarithm
$$
 N^{-1}\sum_{\zeta\in\mu_N}\zeta^{-r}
     \log_A(\mathcal P_E(g_\zeta z)-\mathcal P_E(z_0))
$$
is, up to a common nonzero factor, $\sum_j\zeta_j^{-r}A_j j'(z_j)\,(d z_j/dz)$. The grouping is valid because $6\mid r$. The last linear form is nonzero by the indicated independence; indeed it cannot even be algebraic over $\mathbf C(z)$. A finite polynomial in $\tau_{\rm alg}$ has derivative rational in $z$. This proves infinitely many nonzero coefficients in (9), with no assumption that every individual coefficient is nonzero. In the case $N=6$ the same independence for a single argument proves the identical assertion.

For any sequence furnished by (9) with $m$ divisible by $dp^h$ and $h\to\infty$ one has
$$
 F'(0)=\lim_{h\to\infty}
 \frac{h_{B,m}/h_{E,m}}{b^m-1}. \tag{10}
$$
If $F$ is nonzero write $F(t)=c t^e+\cdots$, $c\ne0$. The nonzero denominator sequence then has nonzero numerators eventually and
$$
 \lim_{h\to\infty}
 \frac{v_p(h_{B,m}/h_{E,m})}{1+v_p(m)}=e. \tag{11}
$$
For a prescribed $z\in\mathbf Z_p$ one may instead choose $m>0$, $d\mid m$ tending to $z$ by (9), and recover $F(b^z-1)$ as a limit of the fixed algebraic ratios. This includes every first-shell opposite integer weight, including ones where its separate first-shell denominator is zero. The constants $b$, the embedding of $L$ and the interpolation vary with $p$, while the characteristic-zero sequences $h_{i,m}$ are fixed. The original conjugation symmetry $\sigma_{\rm coeff}\iota F=F$, $\iota(1+t)=(1+t)^{-1}$, and $\sigma b=b^{-1}$ imply that all values $F(b^z-1)$ for $z\in\mathbf Z_p$ belong to $\mathbf Q_p$. Equations (9)--(11) control existence of nonzero reference terms and recover the exact local order; they do not give the value one for that order for infinitely many study primes.
