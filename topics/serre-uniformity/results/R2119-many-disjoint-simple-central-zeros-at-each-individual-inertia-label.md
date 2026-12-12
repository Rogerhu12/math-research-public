# Large independent matrices of CM traces at each fixed inertia label

Let $p>73$, $X_p=X_{\rm ns}^+(p)$ and $J_p=\operatorname{Jac}(X_p)$. Write $-D$ for a negative fundamental discriminant with $p$ inert, $\chi_{-D}$ for its character, $h_D$ for the class number, $w_D$ for half the number of units and $Z_D$ for the rational maximal-order CM orbit divisor with the CM normalizer marking. Write $z_D=[Z_D-h_D c]$ in the rationalized Mordell–Weil space, for any cusp $c$. These conventions are those of [the inert CM trace theorem](R2119-inert-cm-traces-force-many-simple-derivatives-at-each-inertia-order.md). We use $C_m$ for the cyclic order-$m$ correspondence, $B_t=T_t-t-1$ for prime $t$, and $\mathcal D_s$ for the orders in [the individual inertia-order theorem](R2119-multiplying-rational-rank-bounds-at-each-individual-inertia-order.md). Explicitly for $s^v\Vert p-1$ this list is
$$
\begin{array}{c|c}
 s\text{ odd}&s,s^2,\ldots,s^v\\
 s=2,\ v\ge2&2,4,\ldots,2^{v-1}\\
 s=2,\ v=1&2^{v_2(p+1)} .
\end{array}
$$
For $d\in\mathcal D_s$ a label means one fixed value $\lambda=\zeta_d+\zeta_d^{-1}$ with $\zeta_d$ primitive. Fix the tame generator used for all systems as in the individual inertia-order theorem. There are $D_d=[\mathbf Q(\zeta_d+\zeta_d^{-1}):\mathbf Q]$ labels. The conclusions apply to **each** label, counting normalized complex eigenforms, and simultaneously for all $s,d$ for which $s\nmid w_D$ for the discriminants used.

## Theorem (proved)

**One discriminant.** Fix $\delta,\epsilon>0$. For all sufficiently large $p$ and every $D\le p^{2-\delta}$ as above, each label supports at least
$$
                         \gg_{\delta,\epsilon} p^{1/2-\epsilon}D^{-1/4}           \tag{1}
$$
distinct weight-two trivial-character newforms of level $p^2$ in the spectrum of $J_p$ satisfying
$$
                          L'(f,1)L(f\otimes\chi_{-D},1)\ne0 .                     \tag{2}
$$
Thus at order $d$ the lower bound is multiplied by $D_d$. The exponent of $D$ improves the $D^{-1/2}$ dependence of the small cyclic trace argument, and the admissible discriminants can approach $p^2$ from below by a fixed power.

**A whole family.** Fix $0<\delta<1/6$ and $X=p^{2/3-\delta}$. Let $\mathcal S$ consist of all $D\in[X/2,X]$ as above, or any nonempty subfamily. At each label, simultaneously for every $D\in\mathcal S$, one can select
$$
                 \gg_{\delta,\epsilon} p^{1/3-\epsilon}X^{-1/2}                 \tag{3}
$$
forms satisfying (2), with **no form used for two different discriminants**. The whole family has $\gg X$ members, hence this forces $\gg_{\delta,\epsilon}p^{2/3-\delta/2-\epsilon}$ distinct systems with a simple central zero at each label. On the same interval (1) separately gives $\gg_{\delta,\epsilon} p^{1/3+\delta/4-\epsilon}$ for every one of the discriminants.

**Smaller subfamilies.** If $L=|\mathcal S|\le X^{1/2}p^{-\rho}$ for a fixed $\rho>0$, the disjoint selection per discriminant improves to
$$
                   \gg_{\delta,\rho,\epsilon} p^{1/2-\epsilon}X^{-1/4}L^{-1/2}. \tag{4}
$$

**Linear independence.** In all three results there is one common set $\mathcal I$ of squarefree positive integers prime to $2\cdot3\cdot5\cdot7p$, of size at least the respective bound, such that the vectors
$$
                  (C_m z_D)_\lambda,\qquad D\in\mathcal S,\quad m\in\mathcal I, \tag{5}
$$
are linearly independent over $\mathbf C$ in the complexified rational Mordell–Weil group projected to the indicated label. Take $\mathcal S=\{D\}$ for (1). Equivalently, on each occurring $f$ choose a basis for its one-dimensional complex Mordell–Weil eigenspace and let $z_D(f)$ be the coordinate of $z_D$. The matrix with rows $(D,m)$ and columns $f$ has entries
$$
                              a_m(f)z_D(f)                                     \tag{6}
$$
and full row rank. In particular every nonzero complex linear combination of the $z_D$ projects nontrivially to at least $|\mathcal I|$ distinct systems at the label. All asymptotic thresholds using the class number lower bound are ineffective.

## 1. A collision bound including common conductor primes

Use the fixed scale $Y\to\infty$ and the set $\mathcal I$ of squarefree integers in $[Y,2Y)$ prime to $210$. It has $\gg Y$ members by elementary squarefree counting. The scales below are at most $\sqrt p$, so all indices used are prime to $p$ for large $p$. Fix $q\in\{3,5\}$. For every $D$ we consider the CM classes of all orders of conductors dividing $7qm$ for some $m\in\mathcal I$. The top conductor of row $(D,m)$ is $a=7qm$. In collision counts the second conductor $b$ may be any of the indicated divisors. Count an order only once, no matter how many times it occurs. To count contacts with a supersingular elliptic invariant, also allow the second pair $(d,b)=(3,1),(4,1)$ when the corresponding field is inert. If that class is already present, it need not be inserted twice.

If classes of discriminants $-D a^2,-d b^2$ have the same special invariant, identify the special curves over $\overline{\mathbf F}_p$. Their maximal quaternion order contains the pure elements $v,w$ given by $a\sqrt{-D},b\sqrt{-d}$ in the two CM actions. They have norms $Da^2,db^2$. Write
$$
              t=-\operatorname{trd}(vw)/2,\qquad
              \Delta=Dd a^2 b^2-t^2 .
$$
Here $t$ is an integer. For odd $D$ one has $(1+v)/2$ integral since $a$ is odd, and for even $D$ one has $v/2$ integral. We have
$$
                         \Delta>0,\qquad p\mid\Delta                           \tag{7}
$$
for distinct CM classes, including distinct orders. Indeed the trace-zero elements reduce at the maximal ideal of the local division order at $p$ into the one-dimensional trace-zero space in $\mathbf F_{p^2}$, giving the divisibility. Equality in the positive definite Cauchy inequality would give the same quadratic subfield. The endomorphism $v$ acts on the deformation space of the special curve with fixed identification via quotient by its lifted prime-to-$p$ kernel and the special identification given by $v$. Its derivative is $-1$, since the two de Rham eigenvalues are nonzero and opposite. It has a unique fixed lift by Hensel. A scalar multiple of $v$ of degree prime to $p$ gives the same fixed lift. More explicitly, the lift admitting $v$ admits every prime-to-$p$ integral multiple of $v$, and one can compare the two proportional endomorphisms using a common such multiple. Hence the two lifted geometric invariants would be equal, forcing the same order and class. This is the fixed-lift argument in §5 of [the supersingular CM vector theorem](R2119-a-supersingular-symbol-annihilating-every-inert-cm-orbit.md).

For fixed $D,d,a,b,t$ obeying (7) the number of colliding ordered pairs of classes is at most
$$
                           p^{o(1)}(a,b,t),                                    \tag{8}
$$
uniformly on the polynomial ranges here. We give the local justification, since both conductors can vary and need not be coprime. The relations of $v,w$ determine their rational simultaneous conjugacy class by Skolem–Noether. Fix a representative. At $p$ there is a unique maximal order. At a split place of the quaternion algebra the possible maximal orders correspond to homothety classes of lattices stable under both elements and the embedded quadratic orders. If one of the embedded orders is maximal locally, choose it first. Its stable lattices are fractional ideals modulo rational homothety, giving one choice in the inert case and at most two in the ramified case. In the split quadratic case diagonalize its generator of trace zero. For example, when the first order is maximal locally at $r$, the product of the off-diagonal entries of $w$ is $-\Delta/(Da^2)$ with $r\nmid Da$ in this split case. The lattices $r^j\mathbf Z_r\oplus\mathbf Z_r$ stable under $w$ number at most $1+v_r(\Delta)$. This includes the prime two since the actual quadratic order acts.

At $r\mid(a,b)$ both conductors have exponent one. If $r\nmid t$, the reductions of $v,w$ in any common stable lattice are nilpotent of trace zero with nonzero product trace. They cannot have a common invariant line. Any two distinct stable lattice classes, after scaling one into the other but not into $r$ times the other, would give such a line by reduction. Thus the local order is unique in this case. If $r\mid t$, enlarge a stable lattice $L_0$ to $L_1=O_{D,r} L_0$ by the maximal order of the first quadratic algebra. Then $rL_1\subseteq L_0\subseteq L_1$ and $rw$ preserves $L_1$. Apply the preceding maximal-order bound to $v/r,rw$, with the same $\Delta$ and $t$. Each $L_1$ gives $O(r)$ possible $L_0$, by counting lines modulo $r$. These arguments give a factor at most $(a,b,t)$ times divisor functions and fixed constants to the power of the number of relevant primes, hence (8) for the order count.

A global order is determined by its localizations. For each order type at most two supersingular invariants occur by the Deuring ideal correspondence, since two-sided ideal classes modulo scalars have size at most two. The normalizer modulo scalars and units has the same upper bound by the same ideal argument. For the marked embeddings thus obtained the fixed-lift argument determines the two CM invariants uniquely. These bounded factors give (8) for the class count as well. See J. Voight, *Quaternion Algebras* (Springer, 2021), Ch. 42, for the ideal correspondence.

## 2. Private reductions for a single field

Fix $D$ and take
$$
                         Y=p^{1/2-\eta}D^{-1/4},
$$
where $0<\eta<\min(\epsilon,\delta/4)$. This tends to infinity. We first take $d=D$. The two roots in (7) modulo $p$ are $\pm Dab$. Thus
$$
             t=\pm Dab+p j,\qquad 0<|j|\le 2Dab/p .                         \tag{9}
$$
There is **no additive one** in the resulting count. Moreover $(a,b,t)=(a,b,j)$. Summing this weight over (9) costs $O(\tau((a,b))Dab/p)$ by summing over divisors of $(a,b)$ and counting their nonzero multiples. By (8), and $\sum_{b\le70Y}b\ll Y^2$, the number of top classes colliding with any other class of this field is
$$
                             \ll p^{o(1)}D a Y^2/p .                            \tag{10}
$$
For each of the two additional elliptic invariants the congruence in (7) has at most two roots modulo $p$, so their cost is $\ll p^{o(1)}(1+\sqrt D a/p)$.

By the ring class number formula and Siegel's bound,
$$
                h(-Da^2)=\frac{h_D}{w_D}a
                  \prod_{r\mid a}(1-\chi_{-D}(r)/r)
                              \ \gg\ \sqrt D\,a\,p^{-o(1)}                    \tag{11}
$$
for $a>1$, including bounded $D$. The ratio of (10) to (11) is at most $p^{-2\eta+o(1)}$. Thus each top order has a class whose reduction is nonelliptic and occurs exactly once in the whole collection. This proves the required private reduction statement for (1).

## 3. Whole families and arbitrary smaller subfamilies

For the full collection in $[X/2,X]$ take
$$
                        Y=p^{1/3-\eta}X^{-1/2}
$$
with $0<\eta<\min(\epsilon,\delta/2)$. Fix the first top pair $D,a$ and now put
$$
             z=\Delta/p,\qquad 1\le z\ll Z=X^2Y^4/p .
$$
Then $t^2\equiv-pz\bmod Da^2$ and $|t|\ll XY^2$, so the interval has boundedly many periods. For fixed $z,t$ the integer $db^2$ is determined and has a unique expression as absolute order discriminant. Thus there is no extra sum over the second field or its conductor.

Put $u=(a,t)$. Then $u^2\mid z$ since $p\nmid a$. The number of possible residues of $t$ for fixed $z,u$ is at most $p^{o(1)}u$. Indeed at every odd $r\mid a$ the local modulus has exponent two or three since $D$ is fundamental. For $r\nmid t$ there are at most two roots. For $r\mid t$ division by $r^2$ leaves at most $2r$ possibilities modulo the original modulus. At the remaining odd primes of $D$ use squarefreeness and at two the exponent is bounded. Applying (8) gives the total cost
$$
                       \ll p^{o(1)}\sum_{u\mid a}u^2\lfloor 10^9 Z/u^2\rfloor
                       \ll p^{o(1)}X^2Y^4/p .
$$
Compared with (11) this is at most a proportion $p^{o(1)}X^{3/2}Y^3/p=p^{-3\eta+o(1)}$. This proves the private reduction statement for (3). To count the fields it suffices to use squarefree $D\equiv3\bmod4$ and Möbius inversion. The unweighted count has positive density, and Pólya–Vinogradov on the progression gives character error $O(X^{1/2}p^{1/4}\sqrt{\log p})=o(X)$.

For (4) instead choose
$$
                         Y=p^{1/2-\eta}X^{-1/4}L^{-1/2}
$$
with $0<\eta<\min(\epsilon,\rho/2,1/12)$. This tends to infinity under the stated hypotheses. For each fixed $d,b$ the same two-root argument now costs $p^{o(1)}(1+Xab/p)$, apart from the common-prime weight. More precisely for each $u\mid(a,b)$ there are $O(1+Xab/(pu))$ possible $t$ with $u\mid t$, by CRT. Summing its weight $u$ and then over $b\ll Y$ costs
$$
  \ll p^{o(1)}\left(\sum_{u\mid a} u\lfloor 70Y/u\rfloor+XaY^2/p\right)
  \ll p^{o(1)}(Y+XaY^2/p)
$$
per second field. Include the elliptic cases in the same bound. Dividing the total by (11) costs at most $p^{o(1)}(L/\sqrt X+L\sqrt X\,Y^2/p)=o(1)$, proving the remaining private reduction assertion.

## 4. From the reductions to independent directions in every label

In each case the total number of classes in the collection is $o(p)$. Indeed the ring class formula bounds this by $p^{o(1)}\sqrt D\,Y^2$ in §2 and by $p^{o(1)}L\sqrt X\,Y^2$ in §3. The bounds for the three choices of $Y$ are respectively $p^{1-2\eta+o(1)}$, at most $p^{2/3-2\eta+o(1)}\sqrt X$, and $p^{1-2\eta+o(1)}$. Thus at least one nonspecial supersingular vertex does not occur anywhere in the collection.

Let $\mathscr L$ be the integral good-Hecke lattice in $J_p(\mathbf Q)/{\rm tors}$ generated by
$$
                            x_{D,m}=[B_7 C_m Z_D].
$$
These have degree zero and are rational. Their rationalizations are $B_7 C_m z_D$ since the cusp correction is torsion by Manin–Drinfeld. Fix $s^v\Vert p-1$ and choose $q\in\{3,5\}$ different from $s$. By the specialization argument of §1 of [the inert CM trace theorem](R2119-inert-cm-traces-force-many-simple-derivatives-at-each-inertia-order.md), applying $B_q$ and taking $s$-primary specialization gives a well-defined good-Hecke map $\mathscr L\to(C_p)_{(s)}$. Here $C_p$ denotes the supersingular component quotient. In particular $B_q$ kills the $s$-primary rational torsion ambiguity. The same torsion argument works at $q=5$ since $q\ne s,p$. The argument applies to the whole finite union because we start at maximal-order CM points unramified at $p$ with their CM normalizer markings and take only prime-to-$p$ targets. No class number or field degree is used as a denominator.

The top term of $B_q B_7 C_m$ is $C_{7qm}$ with coefficient one, with all other terms indexed by proper divisors of $7qm$. Indeed $m$ is prime to $7q$. On the orbit of maximal-order points the top conductor $a=7qm$ occurs on each class of that order with multiplicity $w_D$. To see this, for an invertible ideal lattice of the order of conductor $a$, extension to the maximal order gives its unique ascending over-lattice of index $a$ attaining the maximal multiplier order. The quotient is cyclic since $a$ is squarefree. Conversely, up to homothety, these are exactly the top-conductor index-$a$ sublattices of the maximal lattices. The units of the maximal lattice give $w_D$ distinct kernels for the class, since the units of the target order of conductor $a>1$ are just $\{\pm1\}$. The transported marking is unchanged under this unit action. All lower conductors divide the index since that index times the maximal order preserves the sublattice. The same assertions on the reductions follow from the prime-to-$p$ isogenies reducing with their kernels. No other row has this top order anywhere, since distinct $m,m'$ in $[Y,2Y)$ do not divide each other.

At each selected private vertex the raw coefficient in its row is therefore $w_D$, a unit at $s$, and in every other row it is zero. Subtracting the unused coordinate from each selected coordinate removes the component relation since it has equal entries at all nonspecial vertices. Consequently the images of the specific $x_{D,m}$ are independent over $\mathbf Z/s^v$ in the sense that an integral relation among their images requires all coefficients to vanish modulo $s^v$.

We detail the stronger label-by-label conclusion, since an estimate of the total Hecke rank alone need not give (5). Use the tame trace $Z$ of the individual inertia-order theorem on $\mathscr L\otimes\mathbf Z_s$ and retain the direct summand where $Z$ reduces to two in the residue fields. Denote the projection to this summand by a prime. Its complement maps to zero in the component image, since there $Z$ acts as two. As in that theorem, for $i\in\mathcal D_s$ let $P_i$ be the minimal polynomial of $\zeta_i+\zeta_i^{-1}$ and write $P_i(2)=s^{c_i}$, so $\sum c_i=v$. Put
$$
                  H_d=\prod_{i\ne d}P_i(Z),\qquad
                  W_d=H_d(\mathscr L\otimes\mathbf Z_s)' .
$$
The lattice $W_d$ is torsion-free over the discrete valuation ring
$$
                  \mathcal O_d=\mathbf Z_s[Z]/P_d(Z).
$$
Indeed the rational space has only trace values of exact order $d$, the local real cyclotomic field is totally ramified and its integer ring is the indicated one. For $d>2$ the translated polynomial $P_d(X+2)$ is Eisenstein since it reduces to $X^{D_d}$ and $c_d=1$, and for $d=2$ the ring is simply $\mathbf Z_2$.

The vectors $H_d x_{D,m}'$ are independent over the fraction field of $\mathcal O_d$. Otherwise scale a relation into this discrete valuation ring with at least one unit coefficient. Represent each coefficient by a polynomial $A_{D,m}(Z)$ over $\mathbf Z_s$. In the component image this gives the relation with coefficients
$$
                          s^{v-c_d} A_{D,m}(2).
$$
Hence $s^{c_d}\mid A_{D,m}(2)$ for every index, contradicting the unit coefficient since reduction to the residue field is evaluation at two modulo $s$. This argument includes $c_2=2$ at the quadratic dyadic label. After extension of scalars, independence holds at every embedding of the local field over $\mathbf Q_s$, hence for each individual trace label. The direct-summand projection retains all systems with that label and $H_d$ is a nonzero scalar on them. The same independence for complex coefficients follows by algebraic base change of the Hecke eigenspaces. Finally $B_7$ is invertible on the rational Hecke module by the weight-two bound $|a_7|\le2\sqrt7<8$. Removing it proves (5).

## 5. Central derivatives and disjoint selections

A system occurring in the rational Hecke span of these classes has nonzero projection of $z_D$ for some $D$. For each $D$ with nonzero projection, §2 of [the inert CM trace theorem](R2119-inert-cm-traces-force-many-simple-derivatives-at-each-inertia-order.md) gives (2) by Gross–Zagier on the nonsplit marking. All relevant forms on $J_p$ have trivial character, exact level $p^2$, and Fricke plus. Thus every such simple factor has rational rank exactly its dimension by the Kolyvagin–Logachev theorem, as in §2 of [the CM-generated quotient theorem](R2119-one-cm-generator-for-a-large-rank-one-quotient-at-every-prime.md), using N. Dogra and S. Le Fourn, *Quadratic Chabauty for modular curves and modular forms of rank one* (2021), Appendix, Proposition 8. Multiplicity one on $J_p$ now gives one complex Mordell–Weil coordinate for each normalized form. Since $m$ is squarefree, $C_m=T_m$, proving (6).

At a fixed label take an invertible maximal square minor with all the rows of (6). A nonzero term of its determinant assigns distinct forms to the rows and has $a_m(f)z_D(f)\ne0$ at every assigned row. This proves all three selections, with the stated additional coefficient condition. The linear-combination assertion follows by taking that same linear combination of rows in each of the $|\mathcal I|$ different $m$-blocks of (5). Those resulting rows remain independent and are zero in every coordinate where the original linear combination of $z_D$ vanishes. Thus at least $|\mathcal I|$ coordinates remain. We assert no simultaneous nonvanishing of every twist on one fixed form.
