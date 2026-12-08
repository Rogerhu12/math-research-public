# R1331 — 四条普通 CM 分支与高斯非分裂 Rankin 格

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-four-ordinary-cm-branches-and-a-nonsplit-gaussian-rankin-lattice.md)。以下保留全部证明正文。

# Four ordinary CM branches and a twisted diagonal for two fixed Gaussian elliptic curves

Write $C_n:y^2=x^3-n^2x$ and put
$$
 E=C_{34},\qquad B=C_3,\qquad A:y^2=x^3-102x .
$$
The statements below concern all sufficiently large rational primes splitting completely in $D=\mathbf Q(i,\sqrt[4]{34/3})$. The subset of such primes has density $1/8$. All Selmer groups in characteristic zero have coefficients in a sufficiently large finite extension $L/\mathbf Q_p$. We retain the finite Selmer group as a vector space when writing $H^1_f$. This usage concerns rational cohomology and does not make any a priori finiteness assumption on the discrete Tate–Shafarevich group of $E$.

## The three curves

On $E$ take $P=(-2,48)$ and $Q=(-16,120)$. They satisfy the cubic. For its full rational two-torsion take $T_0=(0,0)$ and $T_{34}=(34,0)$. In the order $x,x-34,x+34$, the usual two-descent images in rational squareclasses are
$$
 P=(-2,-1,2),\quad Q=(-1,-2,2),\quad
 T_0=(-1,-34,34),\quad T_{34}=(34,2,17).
$$
For a relation with exponents $a,b,c,d$ in that order, the $17$-valuation in the first slot gives $d=0$, and the $17$-valuation in the second gives $c=0$. The $2$-valuations of those same two slots now give $a=b=0$. Consequently the image of $E(\mathbf Q)$ modulo $2$ has dimension at least four, so the rank is at least two.

For $B$ apply Tunnell's theorem for positive odd squarefree integers. Both counts of integral solutions of $2x^2+y^2+8z^2=3$ and $2x^2+y^2+32z^2=3$ are four: in each case $z=0$ and $x,y=\pm1$. They are not in the ratio $2$ required for central vanishing, so $L(B,1)\ne0$. The analytic rank-zero theorem gives $H^1_f(\mathbf Q,V_B)=0$ for every good $p$.

On $A$ the rational point $P_A=(-2,14)$ doubles to a point of abscissa $2809/196$, hence is nontorsion by Lutz–Nagell. The integral model has $a_1=a_2=a_3=a_6=0$, $a_4=-102$, discriminant $\Delta=64\cdot102^3$, and $b_8=-102^2$. At $2,3,17$ the discriminant valuations are respectively $9,3,3$, all less than $12$, so the model is minimal at each place. The reduced cubic has its unique singular point at $(0,0)$; no coordinate translation is needed. At each prime $\ell$ in this set the invariant $c_4$ is divisible by $\ell$, $a_6=0$ passes the type-II step, and $v_\ell(b_8)=2$ gives type III. Tate's algorithm gives $f_\ell=v_\ell(\Delta)-1$, hence $f_2=8$, $f_3=f_{17}=2$ and $N=2^8\cdot51^2=665856$. See [Cremona, *Algorithms for Modular Elliptic Curves*, Chapter III, §3.2, pp. 66–67](https://johncremona.github.io/book/fulltext/chapter3.pdf). The $e=8$ row below is the actual conductor; the lower rows record the previously checked range. The coefficients $a_n$ are calculated from the Euler recurrence with $a_\ell$ from point counting and $a_2=a_3=a_{17}=0$.

The following table records the earlier multi-conductor enclosure. Its original program, `check_gaussian_middle_curve_at_102.py`, remains in the preserved interrupted working directory. The independently reproducible actual-conductor certificate below suffices for the analytic claims used here. Put $c=2\pi/\sqrt N$. If the root number is positive, the central value equals $2\sum_{n\ge1}(a_n/n)e^{-cn}$; if it is negative the first derivative equals $2\sum_{n\ge1}(a_n/n)E_1(cn)$, where $E_1(v)=\int_v^\infty e^{-r}\,dr/r$. These follow by splitting the Mellin integral at $1/\sqrt N$, using the Fricke involution and differentiating in the odd case. The certified enclosing intervals, multiplied by $1000$ and rounded outwards, are as follows.

| $e$ | even-sign expression | odd-sign expression |
|---|---:|---:|
| 0 | 1074–1075 | 2495–2837 |
| 1 | 1110–1111 | 2848–3240 |
| 2 | 1199–1200 | 3222–3669 |
| 3 | 1329–1330 | 3632–4142 |
| 4 | 1484–1485 | 4086–4671 |
| 5 | 1643–1644 | 4590–5261 |
| 6 | 1782–1783 | 5139–5909 |
| 7 | 1881–1882 | 5721–6607 |
| 8 | 1918–1919 | 6314–7337 |

### An independent certificate at the actual conductor

The complete source [certify_a102_actual_conductor.py](../scripts/certify_a102_actual_conductor.py) uses only integer arithmetic and rational numbers. At the now established $N=665856$ it certifies
$
 1.918247046083
 <2\sum_{n\ge1}\frac{a_n}{n}e^{-\pi n/408}
 <1.918247046084,
$
and
$
 6.758175159758
 <2\sum_{n\ge1}\frac{a_n}{n}E_1(\pi n/408)
 <6.776286727766 .
$
Here is the enclosure argument, including both infinite tails. The Fourier coefficients through $6000$ are obtained by exact quadratic-residue point counts at the good primes, $a_2=a_3=a_{17}=0$, and the multiplicative Euler recurrence. Machin's formula with alternating rational bounds for $16\arctan(1/5)-4\arctan(1/239)$ encloses $\pi$; $\sqrt N=816$ is exact. Every numerical interval is represented by two integers on the common scale $10^{80}$, with lower divisions rounded down and upper divisions rounded up.

For $0\le x\le120$, the positive Taylor series for $\exp(x/1024)$ is summed through degree $80$. The remaining tail is at most twice its first omitted positive term, since $x/1024<1/8$. Taking its reciprocal and squaring ten times gives outward intervals for $\exp(-x)$. For $E_1$, use the fixed grid starting at $1/1024$ with ratio $1001/1000$ rounded upwards on this integer scale, and ending at $120$. On a cell $[a,b]$,
$
 \frac{e^{-a}-e^{-b}}{b}
 \le\int_a^b\frac{e^{-t}}{t}\,dt
 \le\frac{e^{-a}-e^{-b}}{a}.
$
The tail after $120$ is between zero and $e^{-120}/120$. Summing these inequalities backwards, with the same formula on a final partial cell, encloses every needed $E_1(\pi n/408)$. Its monotonicity handles the rational interval for the argument. The positive and negative $a_n$ are accumulated with their respective interval endpoints.

Finally $|a_n|\le d(n)\sqrt n\le2n$. With $c=\pi/408$ and $T=6000$ the absolute tails of the two displayed series are bounded respectively by
$
 \frac{4e^{-c(T+1)}}{1-e^{-c}},
 \qquad
 \frac{4e^{-c(T+1)}}{c(T+1)(1-e^{-c})}.
$
The program uses the lower bound for $c$ in these positive upper bounds and obtains values below $4.462097279802\cdot10^{-18}$ and $9.6566323668\cdot10^{-20}$. These tails are already included in the displayed enclosing intervals.

The program was actually executed successfully in [Actions run 47967929147](https://github.com/Rogerhu12/math-research-public/actions/runs/47967929147), job 147146324007, on 2026-12-08 at 02:05:28 UTC. The SHA-256 of the program bytes is 7f30297fea7bad31bd074db35c5fc97852fbb4dcfa69ba1a4591c64d11d4f1c5; the SHA-256 of the comma-separated integer sequence $a_1,\ldots,a_{6000}$ is 671f5df75387def381d21b39a55dea3d5273908cd3766fb43f8aec645a9fa5ae. The program and all parameters are retained; no numerical-data archive is needed.

For every possibility both expressions are strictly positive. The even sign would contradict the analytic rank-zero theorem since $P_A$ is nontorsion. Therefore the sign is negative and $L'(A,1)\ne0$. Gross–Zagier and Kolyvagin imply algebraic rank one and finite Tate–Shafarevich group for $A$.

[Tunnell, Inventiones 72 (1983)](https://doi.org/10.1007/BF01389327).

## Two imaginary quadratic inductions

Let $d=34/3$, let $w$ be its positive fourth root, and put $K=\mathbf Q(i)$, $F=\mathbf Q(\sqrt{102})$, $K'=\mathbf Q(\sqrt{-102})$, and $M=KF=KK'$. The polynomial $X^4-d$ is Eisenstein at $17$ over $\mathbf Q$ and over the two places of $K$ above $17$. Its splitting field is $D=K(w)$. With $r:w\mapsto iw,\ r(i)=i$ and complex conjugation $c$, its Galois group is $\langle r,c\mid r^4=c^2=1,crc=r^{-1}\rangle$. The standard Artin representation $\rho$ has basis $e_1,e_2$ with
$$
 r=\operatorname{diag}(i,-i),\qquad c(e_1)=e_2,\quad c(e_2)=e_1.
$$
It is induced over $K$ from the faithful quartic character $\eta$ of $\langle r\rangle$ (select either of the conjugate choices). The subgroup for $K'$ is $\langle r^2,rc\rangle$; its two characters $\xi_\pm$ with $\xi_\pm(r^2)=-1,\ \xi_\pm(rc)=\pm1$ occur respectively on the lines $L(i,1)$ and $L(-i,1)$. Both induce the same $\rho$. The remaining quadratic induction is from $F$ and is real multiplication. All these assertions follow from the two displayed matrices.

Successive quartic twists by $d$ take the coefficient $-9$ to $-102$ to $-1156$. The isomorphisms over $D$ multiply coordinates by $w^2,w^3$. On restriction to $K$, let $\psi_A$ be the chosen CM character of $V_A$. Orient $\eta$ so that $\psi_A\eta$ gives $B$; then $\psi_A\eta^{-1}$ gives $E$. Induction gives
$$
 V_A\otimes\rho=V_B\oplus V_E. \tag{1}
$$
The two ends are also rational quadratic twists, $V_B=V_E\otimes\chi_{102}$, where $\chi_{102}$ is the primitive real quadratic Dirichlet character of conductor $408$. Indeed the quadratic twist of $C_{34}$ by $102$ has parameter $3468=3\cdot34^2$, hence is $\mathbf Q$-isomorphic to $C_3$.

At $p$ completely split in $D$ both eigenvalues of $\rho(\mathrm{Frob}_p)$ are $1$. Both $\eta$ and $\xi_\pm$ give ordinary CM Hida branches at this point. The projective representation has Klein four image. Betina–Maksoud–Pozzi, §4.4, explicitly establish their conditions (reg) and (sl) unconditionally when both CM and RM occur. Their Theorem A, Theorem 5.6 and §8.2 therefore apply at each of these primes. The four ordinary directions are
$$
 Le_1,\quad Le_2,\quad L(ie_1+e_2),\quad L(-ie_1+e_2). \tag{2}
$$
For each CM family the local ordinary line is one of its two split inducing-character summands, according to the chosen ordinary CM type. The two choices for each imaginary field give the four lines above, which are distinct for $p>2$. The latter two branches have CM by $K'$. Along one of them, say the twist by the analytic ordinary character $\Theta'$, Mackey gives the full family representation
$$
 V_A\otimes\operatorname{Ind}_{K'}^{\mathbf Q}(\xi_\pm\Theta')
 =\operatorname{Ind}_{M}^{\mathbf Q}\bigl(\psi_A|_{G_M}\,\xi_\pm|_{G_M}\,\Theta'|_{G_M}\bigr).
 \tag{3}
$$
In particular over $M$ one can work with actual scalar families.

[Betina–Maksoud–Pozzi, Crelle 834 (2026), §§4.4, 5 and 8](https://doi.org/10.1515/crelle-2026-0023). [Accepted manuscript including §8](https://research-information.bris.ac.uk/files/485164908/exotic_v33.pdf).

## The linear relations between the four actual bottom classes

Fix the same smoothing and the same auxiliary Euler-system index on all four branches, and first retain the cyclotomic variable if desired. With the notation of BMP §8.2, the common cohomology specializes to $V_\rho\otimes_L D_0$, where $D_0$ has dimension two. This is the identification $\mathcal H_g/\mathfrak p_g\mathcal H_g\simeq\rho^{\oplus 2}$ at the start of that section, before choosing idempotents. The natural branch map to $V_i=\mathcal H_i/X\mathcal H_i$ is $G_{\mathbf Q}$-equivariant. It is a quotient: $\mathcal H_i$ is, by definition there, the image on the $i$-th component after flat base change, and the residue fields are the same. Identifying each $V_i\simeq V_\rho$ changes its map only by a scalar. Let $v$ be the image of a single generator of the abstract ordinary line after specialization in $V_\rho\otimes D_0$. It maps to a nonzero vector on every line in (2): (79) is exact with both terms free of rank one on the branch, and the map onto its first term is induced from the full ordinary line by its definition in the paper. Thus evaluation at $v$ carries $D_0^\vee$ isomorphically onto $V_\rho$. Indeed, a map of rank at most one would give at most one nonzero line, in conflict already with the two $K$-CM lines. Normalize each branch identification by requiring that the common generator map to the indicated representative of its line in (2).

The original BF class (75) specializes to one element with coefficient $V_A\otimes V_\rho\otimes D_0$. The four classes (80) are its images under the four functionals on $D_0$. Consequently their actual weight-one specializations satisfy
$$
 z_{K',+}=i z_{K,1}+z_{K,2},\qquad
 z_{K',-}=-i z_{K,1}+z_{K,2}. \tag{4}
$$
All classes use the same cohomological twists as (75); they may be projected simultaneously to (1). This equality holds before any projection. It uses the original common class rather than a scalar chosen after applying a regulator.

On the $K'$ branches the upper-right off-diagonal entry on $G_K$ has exact weight order one in a basis diagonalizing a lift of $r$. To check the order integrally, restriction to $G_M$ is scalar at weight one, and its two eigencharacters on a $K'$ branch have quotient $\Theta'/(\Theta')^r$. Pass to the fixed eigenbasis $(i,1),(-i,1)$ of $rc$. Conjugating back to the two $r$-eigenlines makes the upper-right derivative equal to a nonzero fixed multiple of $\left.(d/dX)\log(\Theta'/(\Theta')^r)\right|_{X=0}$. Changing from this fixed basis to the analytic basis diagonalizing a lift of $r$ adds the commutator with a scalar on $G_M$, which is zero. At a completely split $p$ the ordinary CM weight varies on principal units at one $K'$-place and is unramified on the other. The quotient derivative on a local principal unit is therefore $\pm\log_p(u)/\log_p(1+p)$ with the conventional Hida weight coordinate; local class-field reciprocity can reverse both signs. It is nonzero. The original off-diagonal entry vanishes at weight one, so its minimum valuation $h$ is exactly one. Stabilize the lattice with ordered basis $(X e_1,e_2)$, after diagonalizing the lift of $r$, and then tensor and induce as in (1). This gives a global nonsplit residual extension of $V_E$ by $V_B$ after orienting the two axes in that order. Its local Greenberg sequence is exact because the $A$-ordinary local summand is the full coefficient summand on the chosen split $K$-place. The difference quotient between the two lattices has length one and constituent $V_B$.

For the bottom cyclotomic specialization, the full $A$-ordinary singular projection is zero. For clarity, KLZ Proposition 8.1.7 lifts it to the abstract rank-one balanced source, whose nonzero specialized Ohta functional is given by BMP (76)–(78). KLZ Theorems 7.7.2, 8.2.8 and 10.2.2 identify its image, up to nonzero periods, with the complete central product in (1), which is zero: the known two rational points exclude analytic rank zero or one for $E$. The specialized regulator is $(1-\alpha_A^{-1})/(1-\alpha_A/p)$ times the dual exponential on the unramified weight-zero quotient. Both factors are nonzero by Weil, and the dual exponential is an isomorphism. Thus the lift is zero after specialization. Global Bloch–Kato finiteness for $B$ kills its projection. By the lattice exact sequence this gives an actual lift of the bottom family class to the modified relaxed lattice: the only possible obstruction is the localization in its length-one quotient, and that quotient has zero finite Selmer group. This last assertion refers to the specialization and Greenberg comparison with rational coefficients as in (5)–(7) of the nonsplit-lattice argument. It does not claim nonvanishing of the resulting $E$ component. In (4) all the classes can be finite at $p$.

For the original Hom character over $K$, $\eta^2$ cuts out $M/K$. The first off-diagonal class just constructed has nonzero local Tate pairing against the Kummer class of the explicit norm-one unit
$$
 \epsilon=101+10\sqrt{102},\qquad
 101^2-102\cdot10^2=1. \tag{5}
$$
In fact $\epsilon$ has character $\eta^2$ since the automorphism of $M/K$ takes it to its inverse. In a fixed place of $M$ above each split place of $K$, the explicit ordinary tangent above evaluates on $\epsilon$ to a nonzero scalar times $\log_p(\epsilon)/\log_p(1+p)$. Changing the place over the same $K$-place reverses both character factors. Local Tate duality for a character and its dual Tate twist identifies this evaluation under local Artin reciprocity with the cup-product invariant, up to the chosen sign. There is no vanishing here: $\epsilon$ is a positive real algebraic unit greater than one, and the kernel of the local logarithm on units of a $p$-adic local field is torsion. Away from $p$ the additive characteristic-zero homomorphisms in the tangent factor through valuations on units; equivalently after the finite character is killed the restriction to inertia has zero image on local units. Thus all other local invariants on (5) vanish, and the two $p$-place invariants are opposite by reciprocity.

[KLZ, Theorems 7.7.2, 8.2.8 and 10.2.2](https://arxiv.org/pdf/1503.02888).


## Which specializations are compared

The quadratically twisted diagonal of the two weight-two ends has coefficient $\chi_{102}(1)$. It has an actual nonzero Beilinson–Flach unit, as follows also from Dasgupta's archimedean intersection formula; we give that independent calculation in a separate note. In particular the local pairing (5) occurs in a determinant coefficient belonging to the very same two curves. A weight-one specialization in (4) instead has coefficient $V_E\oplus V_B$. The universal bottom class with this coefficient is finite by the preceding computation. A priori it can be zero. In the Hida weight line a freely chosen infinitesimal direction is not determined by the value of the common class at the central weight. The equalities (1)–(4) do not identify the derivative of this weight $(2,1)$ class with the unit of the weight $(2,2)$ construction. A comparison with a rank-two Euler class of $E$, or another source of nonvanishing of that class for infinitely many $p$, is not provided here.
