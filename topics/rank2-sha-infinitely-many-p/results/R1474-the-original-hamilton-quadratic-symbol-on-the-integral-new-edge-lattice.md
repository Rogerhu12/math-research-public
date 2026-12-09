# R1474 — 原Hamilton二阶符号在整新边格上的完整比较行

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-full-hamilton-comparison-row-on-the-new-edge-lattice-at-a-split-auxiliary-prime.md)。以下保留全部证明正文。

# The full ordinary comparison row on the new edge lattice at a split auxiliary prime

Use the Hamilton toric vector $f$ of $\pi_{300}$ for $E=E_{225}$ and $R=E_{400}$, where $E_d$ is $y^2=x^3+d$. Its right old character is $\Omega^{-1}$ with $\phi_{300}\Omega=\phi_E$ and $\phi_{300}/\Omega=\phi_R$. Normalize $R(b^{\rm old})f=\bar f$, with $b^2=-2$, $b a=\bar a b$ for $a\in K=\mathbf Q(\sqrt{-3})$, and $f=a+\delta w$ integral after one fixed scaling. The evaluation at the global root is zero. See [the two Hamilton markings](../notes/2026-12-09-the-ordinary-hamilton-logarithm-and-the-usual-primary-group-of-the-curve-with-coefficient-225.md). Throughout this note the study prime $p$ is sufficiently large and *inert* in $K$. The varying auxiliary prime $\ell\ne p$ is good and split in $K$. It represents a single depth-one Iwahori level change. We keep the degree-one norm characters separate from the fixed cuspidal Hecke system.

## The two Frobenius roots and the integral defect

Fix $\lambda\mid\ell$ and put $u=\phi_E(\lambda)$, $\varepsilon=\Omega(\lambda)$. Suppose $p\mid\# E(\mathbf F_\ell)$. Then $u\bar u=\ell$, $h=v_p(1-u)=v_p(1-\bar u)>0$, $k=v_p(\ell-1)\ge h$ and $\# E(\mathbf F_\ell)=N(1-u)$ has valuation exactly $2h$. Consider the square of the rational Hecke eigenvalue $a_\ell=\phi_{300}(\lambda)+\phi_{300}(\bar\lambda)$ of the original representation. If $\varepsilon^2\ne1$, then
$$
 (\ell+1)^2-a_\ell^2\equiv4-(\varepsilon+\varepsilon^{-1})^2
                 =3\pmod p,\qquad
        \phi_R(\lambda)\equiv\varepsilon^{-2}\not\equiv1\bmod p .
$$
Thus the branch with a unit auxiliary reference Euler factor is separated at this prime from a conductor-one unramified twist of Steinberg: the two possible arithmetic two-dimensional Frobenius traces of the latter are $\pm(\ell+1)$. No assertion about a general higher Iwahori depth is necessary.

For the rest take $\varepsilon=\pm1$. The two CM values at the chosen prime and its conjugate for $R$ now **equal** those for $E$, since $\phi_R(\lambda)=u/\varepsilon^2$. Write $n_\ell=N(1-u)$. The edge-to-vertex traces of the pair of endpoint degeneracies on the fixed original system give the matrix
$$
 G=\begin{pmatrix}\ell+1&a_\ell\\a_\ell&\ell+1\end{pmatrix},\quad
 G(1,-\varepsilon)=n_\ell(1,-\varepsilon),\quad
 G(1,\varepsilon)=N(1+u)(1,\varepsilon).                              \tag{1}
$$
Here $a_\ell=\varepsilon(u+\bar u)$, $N(1+u)$ is a $p$-unit, and the basis change has determinant a $p$-unit. The two elementary divisors over the local coefficient ring $\mathcal O=\mathcal O_{K_p}$ are $1,p^{2h}$ up to units. In particular the congruent Steinberg sign is $\varepsilon$ and its trace defect is $a_\ell-\varepsilon(\ell+1)=-\varepsilon n_\ell$, of precise order $2h$. In a probability normalization the matrix is divided by $\ell+1$, a $p$-unit. This calculation concerns the two **integral** degeneracy columns, before any division by the small eigenvalue. Both finite Robert arrays below have an auxiliary deletion pair with augmentation
$(1-u^{-1})(1-\bar u^{-1})=n_\ell/\ell$. This is one such factor for each curve, while (1) has only one small elementary divisor.

## A canonical harmonic cochain modulo the entire defect

Fix an old level small enough for the integral class table. Let $V$ be the $\mathcal O$-lattice of its functions and $B$ the analogous lattice at Iwahori level $\ell$, with no other change of level. There is a finite bipartite incidence graph with a copy of the vertex set on each side. An Iwahori class is an edge between its two vertex images. The map
$$
 D:V\oplus V\longrightarrow B,\qquad D(F,G)(e)=F(s(e))+G(t(e))
$$
has saturated image. Indeed changing the sign of the second set of columns turns its matrix into the usual edge-by-vertex incidence matrix. On each connected component the kernel consists of the signed constants. Integrate an integral coboundary along a spanning tree, setting the potential at the first vertex to zero, to see that a gradient with integral edge values has integral potentials. Parallel edges cause no problem. The pairings on these lattices use the counting weights reciprocal to the finite stabilizer orders, with a common volume scale at both ends. Their denominators are $p$-units for sufficiently large $p$ uniformly in $\ell$, since stabilizers at the edge are subgroups of the old vertex stabilizers. They are perfect pairings over $\mathcal O$. With these pairings $D^*$ takes the two sums over incident local edges, **including** their orbit multiplicities, and $D^*D$ is (1) on the fixed packet. Saturation and perfectness give $\operatorname{im}D^*=(\ker D)^\perp$ integrally: first pass to the torsion-free quotient by $\ker D$, then extend any linear form from the saturated image to $B$.

Put $\mathcal N=\ker D^*$. This is the integral conductor-one new lattice (the orthogonal complement of both endpoint degeneracies); any norm-character constituent lives in the old space. For each integral base eigenfunction $f$ above take
$$
 x=D(f,-\varepsilon f),\qquad v=(f,-\varepsilon f).
$$
Since $D^*x=n_\ell v$, the vector $v$ is orthogonal to the kernel over the fraction field and hence integrally. Choose $y\in B$ with $D^*y=(n_\ell/p^{2h})v$. Then
$$
                  \widetilde x=x-p^{2h}y\in\mathcal N,\qquad
       \mathcal C_\ell(f)=\widetilde x\bmod p^{2h}\mathcal N .         \tag{2}
$$
Different choices of $y$ give the same class. Equivalently the reduction of $x$ in $B/p^{2h}$ has a unique preimage in $\mathcal N/p^{2h}\mathcal N$, by saturation of the kernel. If $f$ has at least one unit value on the fixed base table, no lift in $\mathcal N$ can be congruent to $x$ modulo $p^{2h+1}$: applying $D^*$ would put $n_\ell v$ in $p^{2h+1}(V\oplus V)$. The fixed nonzero integral normalization has this unit property after finitely many exclusions.

The class (2) has the original eigenvalues at every good prime different from $\ell,p$. The operators commute with both endpoint degeneracies, and $\mathcal N\cap p^{2h}B=p^{2h}\mathcal N$. The reversing involution on edges has eigenvalue $-\varepsilon$ on the class because it exchanges the two endpoint maps. In particular the class is an actual system in the new lattice over $\mathcal O/p^{2h}$; an individual characteristic-zero newform carrying a congruence of that exact precision has not been required. For an integral measured flag $A$ orthogonal to the entire original old constituent, any lift in (2) has $\langle A,\widetilde x\rangle\equiv0\bmod p^{2h}$. This applies to the unweighted toric flags of [the fixed marked-level calculation](../notes/2026-12-08-the-integral-congruence-index-at-finitely-many-marked-split-places.md). A nonzero reading in some other part of the varying new lattice does not determine the reading of (2).

## The complete quadratic residue symbol on this class

Choose the two native eigenlines for $K_\lambda\times K_{\bar\lambda}$ at $\ell$ and retain the complete root star. Its other neighbours are $v_u$, $u\in\mathbf F_\ell^\times$, in the first-over-second chart. Put $F(u)=f(v_u)$. Both removed axial values vanish since a principal generator takes the axis to the root with its full old toric scalar. The spherical Hecke identity and $f(o)=0$ give $\sum F(u)=0$. The rational normalizer $b$ gives $\bar F(u)=F(\kappa/u)$, $\kappa=-2$, using the same root and the fixed old normalization. Write $G_\ell=\mathbf F_\ell^\times$ and form the integral tensor
$$
 W_\ell^{(2)}=\sum_{u\in G_\ell}\operatorname{Tr}_{K/\mathbf Q}F(u)
                  \,(u\otimes u)\in G_\ell^{\otimes2}.
$$
Then every integral lift of (2) reads the **whole** original symbol on the edges $e_u:o\to v_u$:
$$
  W_\ell^{(2)}\equiv-\varepsilon
        \sum_{u\in G_\ell}\operatorname{Tr}_{K_p/\mathbf Q_p}
                 \widetilde x(e_u)\,(u\otimes u)
       \pmod {p^{\min(k,2h)}}
       \quad\text{in the cyclic tensor coordinate}.                  \tag{3}
$$
Indeed the identity $\widetilde x(e_u)\equiv-\varepsilon F(u)\bmod p^{2h}$ holds at every neighbour, not merely after a toric average. Multiple edges mapping to the same finite quotient class retain their individual $u$ labels. A generator of the $p$-quotient identifies $u\otimes u$ with $\operatorname{ind}(u)^2\bmod p^k$. Formula (3) uses the smaller of the two precisions. Changing the origin multiplies the slope by a unit or inverts it. The total trace mass is zero, and reflection gives $\sum\operatorname{ind}(u)\operatorname{Tr}F(u)=0\bmod p^k$ for $p$ odd. Thus the second trace moment is independent of this choice up to the unit square coming from the generator.

Here the reference at the study prime is $E_{400}$, whereas the earlier [two split-prime indices](../notes/2026-12-08-two-indices-at-a-split-prime-for-all-inert-divisors-of-the-point-count-of-the-curve-with-coefficient-225.md) used another global lift and another reference. We verify how its positive-branch proof applies to these particular data. For $C=E,R$, use the integral primitive Robert system for the CM character of $C$ and the two full one-prime ray $p$-extensions of $K$ at $\lambda,\bar\lambda$, each of order $p^k$. They are unramified at $(p)$. The local functional $p\exp^*_{C,p}/(p+1)$ is integral also after finite unramified extension: the supersingular formal logarithm has lattice $p\mathcal O$, the residue group has order prime to $p$, and the trace-dual lattice for an unramified extension is integral. Corestriction is the sum on the full ray groups by restriction and localization. On their anti-diagonal quotient $(p)$ splits completely since its two rational residues are equal. Thus the deleted study factor in Kato's reciprocity formula is exactly $1+1/p$, cancelled by this same functional for both curves. Fixed smoothing and fixed Betti factors are units after excluding finitely many $p$. The primitive reference at zero is nonzero since $L(E_{400},1)\ne0$. These normalizations are detailed in [the split auxiliary proof](../notes/2026-12-08-a-finite-split-prime-symbol-for-the-ordinary-primary-group-of-the-curve-with-coefficient-225.md).

Let $\Theta=\sum_{u\in G_\ell}F(u)[u]$ on the full $p$-quotient, $\iota$ denote inversion and $\dagger$ inversion with coefficient conjugation. For every nontrivial character of this quotient the two associated ray characters have conductor one at the two primes and opposite angular values. Probability Haar divides the counting period by $\ell-1$. In the split unramified Kirillov calculation the nonaxial translate gives the one annulus of the spherical Whittaker vector at valuation zero, with value one; the primitive character Gauss sum is the whole residue-unit sum. The product with its conjugate has size $\ell$. The unramified spherical norm and the Waldspurger normalization cancel the adjoint factor, giving the same $\ell/(\ell-1)^2$ local factor as in the cited split calculation. The two counting periods multiply this by $(\ell-1)^2$; these factors must be kept even when $p\mid\ell-1$. The unramified part of the old character at $\ell$ contributes inverse phases in the two factors. At $2,3,5$ the wild $p$-character is trivial on all the old marked units; at the ramified ternary uniformizer its square is one, so its value is one. The two primitive factors are $\phi_E$ and $\phi_R$ by the actual full Hamilton lines, including the ternary uniformizer. The root identity for the trivial character has both sides zero, since $L(E,1)=0$ and the full count has mass zero. After the fixed choices of Betti vectors this proves on the integral anti-diagonal group ring
$$
 \Theta\Theta^\dagger= C\,\ell [v] Z_E^- (Z_R^-)^\iota, \qquad
                       \Theta^\dagger=[\kappa]^{-1}\Theta .           \tag{4}
$$
Here $C$ is a fixed nonzero comparison scalar up to the fixed excluded primes, and $[v]$ allows the common choice of the marked origin in the reciprocity formulas. Only its being a unit matters. One first checks the identities at all characters with the full primitive normalizations, then uses injectivity of Fourier evaluation in characteristic zero; the integral group ring is torsion free.

Suppose the usual primary group of $E/\mathbf Q$ is infinite at $p$. Apply the same two-prime Burns–Sakamoto–Sano derivative and Fitting inclusions for the **unchanged target $E$** over $\mathcal O/p^h$. The two auxiliary Frobenius actions are trivial there; the actual auxiliary groups still have order $p^k$. The canonical dual has the three free directions used in the split auxiliary proof. Hence the raw one-prime first derivatives and the raw mixed derivative vanish modulo $p^h$, by induction from the corrected derivatives. On each one-prime axis a deleted Euler factor with constant term zero modulo $p^h$ multiplies the corresponding one-prime array, whose augmentation and first derivative vanish modulo $p^h$. On the anti-diagonal $T=[\gamma]-1$ this gives $Z_E^-\in (p^h,T^3)$. For $R$ the two Frobenius values at the auxiliary prime **also** equal one modulo $p^h$. Each single-prime Robert array has zero augmentation modulo $p^h$; each axis of the two-prime array supplies another Euler factor with zero constant term. This gives $Z_R^-\in(p^h,T^2)$ without any infinite-primary hypothesis on $R$. Thus $\Theta^2\in(p^h,T^5)$ by (4). The coefficients through degree four are well defined modulo $p^h$ since $p>5$ and $p^k$ is the true order of $\gamma$.

For $c_j=\sum_u\binom{\operatorname{ind}(u)}j F(u)$ one has $c_0=0$ and
$$
             c_1^2=2c_1c_2=c_2^2+2c_1c_3=0\pmod {p^h}.
$$
These equations imply $v_p(c_1)\ge\lceil h/2\rceil$, $v_p(c_2)\ge\lceil h/3\rceil$: if $2v_p(c_2)<h$, the last equality requires $v_p(c_1)\le 2v_p(c_2)$, while the middle one requires $v_p(c_1)\ge h-v_p(c_2)$. Before taking the trace the square-index sum is $2c_2+c_1$. If $I^{(2)}_\ell$ is the index of $W_\ell^{(2)}$ in the cyclic group $G_\ell^{\otimes2}$, we have proved
$$
 v_p(I^{(2)}_\ell)\ge\lceil h/3\rceil \quad
                   \text{if }\Sha(E/\mathbf Q)[p^\infty]\text{ is infinite}.
                                                                        \tag{5}
$$
In particular $v_p(\#E(\mathbf F_\ell))>6v_p(I^{(2)}_\ell)$ proves finite usual primary. The $p^{2h}$ old/new precision in (2) transfers this second-order test without dividing either auxiliary Euler factor.

The coincidence with the new edge lattice does not identify (3) with any single new eigenform period. The complete unramified toric flag difference has zero pairing with the fixed old eigenspace and hence vanishes modulo $p^{2h}$ against (2); the actual quadratic weight in (3) has to be supplied separately. At the archimedean-split quaternion algebra ramified at $2,\ell$, the field $K$ cannot embed because $\ell$ splits in $K$. Thus the old CM symbol at a split auxiliary place is not automatically a Heegner divisor on that quaternionic Shimura curve. Existence of nonzero readings at some varying conductor-one representation, or of an auxiliary prime with prescribed Kummer Frobenius alone, does not imply (5) is violated for infinitely many study primes.
