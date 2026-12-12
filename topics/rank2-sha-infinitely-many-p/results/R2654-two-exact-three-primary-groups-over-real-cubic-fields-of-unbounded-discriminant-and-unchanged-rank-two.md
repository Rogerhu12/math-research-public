# R2654 — Two exact three-primary groups over real cubic fields of unbounded discriminant and unchanged rank two

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-two-exact-three-primary-groups-over-real-cubic-fields-of-unbounded-discriminant-and-unchanged-rank-two.md)。以下保留全部证明正文。

# Two exact three-primary groups over real cubic fields of unbounded discriminant and unchanged rank two

There is a fixed Fermat cubic $E=C_n:x^3+y^3=n$ of rational rank two with $\Sha(E/\mathbf Q)[3^\infty]=0$ having the following property. For every $J\ge3$, there are real cubic fields $L=\mathbf Q(\sqrt[3]Q)$ with $Q$ a product of $J$ distinct primes, $E(L)=E(\mathbf Q)$, and
$$
 \Sha(E/L)[3^\infty]\simeq(\mathbf Z/3)^{2J-2}.
 \qquad\text{There are also such fields with}\qquad
 \Sha(E/L)[3^\infty]\simeq(\mathbf Z/9)^2\oplus(\mathbf Z/3)^{2J-6}.       \tag{1}
$$
Either choice can be realized infinitely often for each $J$. In both cases the two nontrivial cubic twists have rational rank zero and their whole rational $3$-primary groups are $(\mathbf Z/3)^2$. A subgroup of dimension $J-1$ over $\mathbf F_3$ in (1) has explicit representatives given by the rational prime divisors of $Q$. The field $L$ has one real embedding and one conjugate pair.

There is additionally a nested version. Put $K=\mathbf Q(\omega)$ with $\omega^2+\omega+1=0$ and let $\phi:C_n\to A_n$, $A_n:y^2=x^3+16n^2$, be the isogeny with kernel $\mu_3$. There are disjoint products $Q_i$ of split primes,
$$
 K_t=K(\sqrt[3]{Q_1},\ldots,\sqrt[3]{Q_t}),\quad
 L_t=\mathbf Q(\sqrt[3]{Q_1},\ldots,\sqrt[3]{Q_t}),\quad K_\infty=\bigcup_t K_t,
$$
and nested sets $\Sigma_t$ of study primes of positive upper natural density. If $p\in\Sigma_t$, all the $6\cdot3^t-1$ nonidentity twists
$$
       C_{n p^a\prod_{i=1}^tQ_i^{h_i}}^{(p^b)},\qquad
       (h,a,b)\in\mathbf F_3^t\times\mathbf F_3\times\mathbf F_2
$$
have analytic rank zero and zero ordinary $\operatorname{Sel}_{p^\infty}$ over $K$. Those with $b=1$ have zero rational $3$-Selmer. Those with $b=0$ and $(h,a)\ne0$ have the whole rational $3$-primary group $(\mathbf Z/3)^2$ on the displayed curve and zero on its isogeny partner. The same assertions about the auxiliary prime $3$ and analytic rank hold for all the nonidentity twists using only the fixed $Q_i$.

Both $C_n$ and $A_n$ have unchanged point groups over $K_\infty/K$ and over $L_t/\mathbf Q$. At every finite level $\Sha(C_n/K_t)[3^\infty]$ is finite, killed over $K_t$ by $(1-\omega)3^t$. If there are $J_t$ primes in $\prod_{i\le t}Q_i$, the rational Kummer classes locally soluble over $K_t$ contribute a subgroup
$$
             (\mathbf Z/3)^{J_t-t}\ \subseteq\
             \Sha(C_n/K_t)[\phi]^{\operatorname{Gal}(K_t/K)} .              \tag{2}
$$
Here $\Sha(C_n)[\phi]$ denotes the kernel of the induced map to $\Sha(A_n)$. The dimension in (2) is exact for the subgroup obtained from rational radicands, and these groups stay embedded over $K_\infty$. The same subgroup descends to $L_t$. One can make $J_t$ arbitrarily large at each stage. Even with the minimum number of primes in this construction its dimension is at least $2^{t+1}-2$.

[R2642](R2642-all-nonidentity-shifts-in-arbitrarily-large-cubic-radical-extensions-vanish-for-one-fixed-rank-at-least-two-fermat-curve.md) obtained the study-primary vanishings on large packets for a curve with a lower rank bound and zero $3$-Selmer on the nontrivial twists. We instead start with the exact-rank-two curve and the rational $3$-primary computations of [R2650](R2650-an-exact-rank-two-fermat-cubic-has-five-vanishing-sextic-translates-at-the-study-prime.md). The varying nonzero pairings in the proof below give (1) and (2) even as all the nontrivial study-primary components vanish. The identity component at the varying prime, including its possible divisible part, is still unrestricted.

## Marked cubic twists with separately prescribed pairings

Use the exact-rank-two $n$ of R2650. Its four inert prime factors are $-1\bmod9$ and its six other prime factors split in $K$. In multiplicative Kummer groups we use additive vector notation, over $\mathbf F_3$. R2650 gives two rational classes $u,v$ from actual points of $A_n$ such that $n,u,v$ are independent. The rational $\phi$-Selmer has this basis, the opposite Selmer is zero, and $n\equiv1\bmod9$. On a positive-upper-density set $\Sigma_0$ the same marks are local cubes at $p$, $[n]_p\ne0$, and the two pure study twists have nonzero pairing of $u,v$. Each $p$ is a local cube at the original support, at $2,3$ and at the real place. The three quadratically twisted Selmer groups vanish there as in R2650.

Let $B_t$ be the span in $\mathbf Q^\times/\mathbf Q^{\times3}$ of $n,Q_1,\ldots,Q_t$. We construct a space $W_t$, in direct sum with $B_t$, and for each $h\in\mathbf F_3^t$ two marks $u_h,v_h\in W_t$. At $t=0$ take $W_0=\langle u,v\rangle$. With $m_h=n\prod Q_i^{h_i}$, always represented up to cubes, require
$$
   \operatorname{Sel}_\phi(C_{m_h}/\mathbf Q)=
        \langle m_h,u_h,v_h\rangle,\qquad \operatorname{Sel}_{\hat\phi}(A_{m_h}/\mathbf Q)=0 .
                                                                            \tag{3}
$$
For $h\ne0$ the isogeny Cassels–Tate pairing $\Theta_{m_h}(u_h,v_h)$ will be nonzero. The vectors $w_h=u_h\wedge v_h$ are to be linearly independent in $\bigwedge^2 W_t$. On $\Sigma_t$ require $[W_t]_p=0$, $[Q_i]_p=0$, $[n]_p\ne0$, with $p$ a local cube at every fixed prime of all parameters and nonsquare at every newly introduced split divisor of the $Q_i$. We will preserve the study-primary and auxiliary conclusions recursively.

Let $d=\dim W_t$ and choose $d$ new primes $\ell_j\equiv1\bmod9$. More such primes are allowed. They are to be pairwise cubic residues in both directions and individually cubes at every old support prime. Their evaluations on the old Kummer space are chosen as follows:
$$
       [n]_{\ell_j}=1,\quad [Q_i]_{\ell_j}=0,\quad
       ([x]_{\ell_j})_{j=1}^d=L(x)\qquad(x\in W_t),
$$
where $L$ is an isomorphism onto $\mathbf F_3^d$, written using the first $d$ new prime basis vectors. Any extra primes have evaluation zero on $W_t$ and the same other tests. These choices are realized one prime at a time. Over $K$ each rational prime $r$ of the old support splitting as $r=\alpha\bar\alpha$ supplies two independent cubic coordinates by the valuations of primary Eisenstein generators. Their sum and difference let us prescribe $[r]_\ell$ and $[\ell]_r$ independently by cubic reciprocity. An inert rational prime provides its unrestrained coordinate $[r]_\ell$, since $\ell$ is automatically a cube at it when it is a unit. The evaluation on $B_t\oplus W_t$ extends linearly to all radicands. The congruence $1\bmod9$ is independent of the fresh valuation coordinates away from $3$; all required old radicals can be represented using the primes dividing $n\prod Q_i$, all prime to $3$, as follows also from (3). Apply finite Chebotarev. Any finite additional list can be avoided.

Set $P=\prod_j\ell_j$ and temporarily twist by $P^e$, $e=\pm1$. The marks lift to the rational Kummer classes
$$
                 u_{h,e}=u_h+eL(u_h),\qquad v_{h,e}=v_h+eL(v_h).            \tag{4}
$$
Here a coordinate of $L$ is the exponent of its corresponding $\ell_j$ in the new class. The notation also applies to $e=0$, giving the earlier marks. Indeed at the original places the new primes are local cubes, so represent a candidate as an old Selmer class $x$ times the new primes to powers $y_j$. At a new $\ell_j$ the local Selmer condition is precisely that of lying on the line of $m_hP^e$. Because all other new factors are local cubes there and $[m_h]_{\ell_j}=1$, the single equation fixes $y_j=e[x]_{\ell_j}$. This lifts $m_h$ to $m_hP^e$ and gives (4). All candidates at other primes are unramified and the same support argument as R2650 applies also with valuations two. Hence (3) holds with the new marks and temporary parameter. The opposite Selmer is zero since the dimension difference stays three upon adding split primes $1\bmod9$.

Let $W'=W_t\oplus L(W_t)$ in the actual Kummer space. In $\bigwedge^2 W'$ the new marked wedges are
$$
      w_h+e X(w_h)+e^2Y(w_h),\quad
 X(u\wedge v)=u\wedge Lv+Lu\wedge v,\quad Y=\bigwedge^2 L.               \tag{5}
$$
The three maps here go into the three distinct direct summands. Each is injective: the middle map is the inclusion of alternating tensors in $W_t\otimes L(W_t)$ after identification by $L$. The functions $1,e,e^2$ are linearly independent on $\mathbf F_3$. Thus all $3^{t+1}$ wedges are independent. Moreover the wedges for $e=\pm1$ are independent modulo $\bigwedge^2 W_t$, since $e,e^2$ are independent on the two nonzero elements. This last statement will matter when the study prime is selected.

For each pair (4), take the Heisenberg field of R2650, unramified outside $3nP\prod Q_i$. It exists because these two classes are in the same local isogeny Selmer line at every split ramified divisor, are unramified at good primes, and $H^2(\mathbf Q_v,\mathbf F_3)=0$ at the remaining inert places and at $3$. The abelian coordinates are the two marked cubic Kummer cocycles; the center is constant of order three. The indicated ramification follows from removing superfluous central inertia by cubic Dirichlet characters as in R2650.

Here is the needed simultaneous choice of center values. In a family of such fields, if the wedges of the respective pairs are linearly independent in $\bigwedge^2 W'$, the center coordinates can be assigned independently after fixing a possible Frobenius on any abelian field over $K$ containing the marked radicals. Indeed, lift two elements of its Galois group to the joint field and take their commutator. On a field for a pair $u_i,v_i$ this is evaluation of $u_i\wedge v_i$ on the two given Kummer functionals, in a fixed nonzero central coordinate. Products of commutators realize their linear span. The abelian field realizes all functionals on $W'$ by Kummer theory, so decomposable alternating functionals span the required dual and independence gives every vector of center entries. This assertion allows a Frobenius at a prime which is not totally split on the *other* abelian coordinates.

Choose one last new prime $\ell_*\equiv1\bmod9$, a local cube at all old support and all markers, with $[n]_{\ell_*}=1$, all old $Q_i$ and all individual markers cubic at $\ell_*$, and $[W_t]_{\ell_*}=0$. These compatible abelian tests are realized as above and place the Frobenius in the center of every marked field. Complete $Q_{t+1}=P\ell_*$ and take $W_{t+1}=W'$. The new aggregate is independent of $W'$ and of the earlier $B_t$ by the valuation at $\ell_*$. The extra descent equation has $[\tilde m]_{\ell_*}=1$ for $\tilde m=m_hP^e$ and all marks (4) locally zero. It lifts $\tilde m$ to $\tilde m\ell_*^e$ while leaving the marks unchanged. For $e=\pm1$ the cochain comparison of R2650 gives
$$
  \Theta_{\tilde m\ell_*^e}(u_{h,e},v_{h,e})=
        \Theta_{\tilde m}(u_{h,e},v_{h,e})+
               \epsilon_{h,e} e\,z_{h,e}(\operatorname{Frob}_{\ell_*})/3,       \tag{6}
$$
with $\epsilon_{h,e}\ne0\bmod3$. All hypotheses hold: the new prime is a local cube at the old bad places, both marks are cubes at the new prime, and its governing field is unramified there. By (5) prescribe each value in (6) arbitrarily. In particular we may prescribe any **nonzero** values, independently for all $e\ne0$. This does not change $e=0$. No old pairing at the temporary parameter was presumed zero.

It follows from (3), as in R2650, that each nonidentity purely fixed twist has rank zero, $\Sha(C_{m_h}/\mathbf Q)[3^\infty]\simeq(\mathbf Z/3)^2$ and $\Sha(A_{m_h}/\mathbf Q)[3^\infty]=0$. Indeed the rank-two form factors through $\Sha(C_{m_h})[3]$ while its full $3$-Selmer has dimension two. The nondegenerate restriction excludes an element of order nine by adjointness. The full $3$-Selmer of the partner injects into the one-dimensional radical, which is its rational kernel-point class.

## Retaining varying study primes at each finite level

We select the actual $Q_{t+1}$ among finitely many candidates just constructed. A candidate consists of $d$ markers, any prescribed finite number of redundant primes, and its final correction prime. Construct as many candidates with disjoint supports as needed, with the same number of primes and the same choice of $L$ in the respective bases. For each candidate also form the governing fields for the pairs on the completed parameters for $e\ne0$. The fields used for (6) can themselves serve: the pairs have remained the same, their Heisenberg equations are independent of the curve, and the allowed set of ramification has only enlarged.

At a study prime $p$ in the retained set require that each new prime $r$ satisfy
$$
                      [p]_r=[r]_p=0,\qquad (p/r)=-1.                         \tag{7}
$$
Thus $[W_{t+1}]_p=0$ and $[Q_{t+1}]_p=0$, and $[m_h Q_{t+1}^e]_p=[n]_p\ne0$ for every $h,e$. As all old bad places see $p$ as a local cube, adjoining $p^a$ to a completed parameter, $a=\pm1$, keeps both marks and changes only the torsion generator exactly as for $\ell_*$. Formula (6) for $p^a$ now holds with the reference pairing at $m_hQ_{t+1}^e$. For $e\ne0$ that reference pairing is nonzero. It suffices to require the central Frobenius at $p$ to be the identity in every field for $(h,e)$ with $e\ne0$. Then both added powers preserve the nonzero values. The $e=0$ comparisons have already been achieved on $\Sigma_t$. The mixed twists with the quadratic character of $p$ remain controlled: at new split primes both local isogeny modules have zero full $H^1$ by (7); at old bad places the new aggregates are local cubes; at $p$ both ramified quadratic modules have zero $H^1$. At the other places the ordinary unramified conditions persist. Hence both rational isogeny Selmer groups stay zero on each mixed twist.

We verify the density step over $K$. First freeze a Frobenius conjugacy class in a finite old Galois extension $F_t/K$ containing the old abelian tests and the earlier Heisenberg fields, on a positive-upper-density subset of the degree-one primes over $\Sigma_t$. All old requirements have already been met there. The new abelian tests (7) for different candidates are mutually independent over this field, of individual probability $18^{-j}$ for $j$ new support primes. Indeed $F_t$ is unramified at the fresh primes. Independent valuations of $\alpha_r,\bar\alpha_r$ above $r$, the cubic reciprocity sum and difference, and the independent quadratic class of $r^*=(-1)^{(r-1)/2}r$ give the assertion. All assertions may first be made for a fixed old Frobenius representative. Conjugating it preserves the required success conditions.

In the compositum of all new marked Heisenberg fields, their centers for $e\ne0$ are separately adjustable **over both** $F_t$ and the combined new abelian tests. To verify this take commutators with at least one input a fresh Kummer functional for a specified candidate, zero on all old coordinates and all other fresh coordinates. Such an input can be lifted identically on $F_t$, by the independence just proved. For the other input take any old functional on $W_t$ or any fresh functional of the same candidate. It can be lifted globally, with whatever compatible value it has on $F_t$. Their commutator acts trivially on $F_t$ and on the combined abelian fields, and trivially in every other candidate's governing fields. Within the specified candidate these commutators evaluate the marked wedges on $W_t\otimes L(W_t)$ and $\bigwedge^2 L(W_t)$. Together they give all center coordinates for $e\ne0$ by the last independence statement after (5). This proves the conditional product assertion, even if the old and new governing fields have common abelian subfields. Extra abelian coordinates introduced by the redundant primes cause no obstruction.

Finite Chebotarev therefore makes each candidate succeed with a probability bounded below, conditionally on the old Frobenius, by $18^{-j}3^{-2\cdot3^t}>0$. The successes are independent for the finite list, by the two independence statements. On the abelian pattern (7) both marks vanish, so the prescribed central elements are conjugacy-invariant over $K$. Choosing sufficiently many disjoint candidates makes the density of the complement of their union smaller than the positive upper density of the prescribed old subset. Some one fixed candidate succeeds on a subset of positive upper density. Descend from degree-one primes of $K$ to rational primes and retain this candidate as $Q_{t+1}$. One can repeat the selection with all previously used supports excluded, or with the opposite choices in (6). In particular it gives infinitely many choices at the first step for either prescription in (1). This argument only uses the ordinary finite Chebotarev theorem on explicit fields; independence from the original class-group-defined set of primes is not required.

Apply the rank-zero CM converse at $3$ to all nonidentity curves. For fixed $t,n,Q_1,\ldots,Q_t$ the rational conductors of those involving $p$ are $O(p^2)$, and the $K$-periods are $\gg p^{-j/3}$ for the sextic twist exponents $1\le j\le5$. Thus analytic rank zero and the rank-zero CM BSD formula give $|\Sha/K|\ll_\epsilon p^{1+j/3+\epsilon}<p^4$ for $p$ sufficiently large. The $-3$ self-twist up to isogeny gives two isomorphic usual rational $p$-primary summands over $K$, each of square order if nonzero. This forces the entire $p$-primary group over $K$ to vanish; the rank-zero and point-torsion conditions then give $\operatorname{Sel}_{p^\infty}=0$. The fixed nonidentity twists have finite $\Sha$ by rank-zero CM theory, so only finitely many $p$ must be removed for them. These are the same analytic arguments as in R2650. The ordinary $p$-Selmer and $\Sha[p^\infty]$ in $K_t(\sqrt[6]p)/K$ consequently come entirely from the identity character by the integral tame-character decomposition of R2642. The conditional sets $\Sigma_t$ need not have positive-density intersection as $t\to\infty$.

## Integral points and ordinary three-primary classes in the fixed tower

Every nonidentity purely fixed twist has rank zero over $K$ since its rational $-3$ twist is its isogeny partner. The ordinary character decomposition over a characteristic-zero splitting field gives rank equality for $E$ and $A$ at each $K_t$; the CM characters are realized by actual geometric automorphisms. To obtain equality of the point groups, reserve two good primes of distinct residue characteristics away from $3n$. All $K_t/K$ are unramified there with residue degrees at most three. The two good reduction maps bound the exponent of the torsion over their union for both curves (use injectivity on torsion of order prime to the respective residue characteristic). The bound can be taken in advance from the orders over the two cubic residue-field extensions. Exclude from all new supports primes ramified in the division fields of those bounded orders. Any nontrivial subextension of $K_t/K$ ramifies at a fresh prime, by the independent valuations in each aggregate's support. Thus no new torsion occurs. Rank equality now implies that the Galois differences of an upstairs point are downstairs torsion, giving a homomorphism from an exponent-three group. Its triple is downstairs. At primes of the new supports the $3$-division field of a downstairs point is unramified by good reduction and the étale multiplication-by-three map. The intersection with $K_t$ is trivial, so the point itself is downstairs. This proves the point assertions over $K_\infty$ for both curves; the real assertions follow by conjugation.

The twist $\Sha$ groups on $C_{m_h}$ over $K$ also have order nine for $h\ne0$: their minus components identify with those of the rational isogeny partners and are zero. The base group over $K$ is zero by (1) of R2650. In particular the nonidentity twist groups are killed by $\phi$. Over $K$ the isogeny $\phi$ identifies, up to an isomorphism and a unit, with the endomorphism $1-\omega$. For $G=\operatorname{Gal}(K_t/K)$, twisted restrictions $r_\chi$ and twisted corestrictions $c_\chi$ obey
$$
                   \sum_\chi r_\chi c_\chi=|G|\ \text{ on }\Sha(E/K_t).
$$
Indeed the left side acts by $\sum_\chi\sum_{g\in G}\chi(g)g$, up to inversion of the character; the sum of character values in $\mathbf Z[\omega]$ is zero at a nonidentity $g$. All twists are included. It follows that $(1-\omega)3^t$ kills the $3$-primary group at level $t$. Cofinite generation then gives finiteness there.

Over $K$, the $\phi$-Kummer image of $A_n(K)$ is generated by $n,u,v$. These independent rational classes stay independent over $K$ of degree two. To see they exhaust, the rank of $A_n(K)$ over $\mathbf Z[\omega]$ is two by the rational rank and the rational isogeny to the $-3$ twist. Modulo $1-\omega$ there is also one torsion direction (the kernel contains three points and the nonzero torsion Kummer class is $n$). The quotient by $\phi E_n(K)$ thus has dimension three. Over $K_t$, and even over $K_\infty$, the point groups already proved constant give exactly the restrictions of these classes.

Every new rational prime $r$ in a support is everywhere locally $\phi$-soluble over $K_t$. At an original bad prime or at $3$ it is a local cube. At every good place away from $3$, the local $\phi$-Kummer subgroup is the unramified subgroup. The valuation of $r$ is zero except above $r$, where the local ramification index is three, hence zero modulo three. Thus each $r$ gives a class in $\Sha(E/K_t)[\phi]$ represented by a rational radicand. Exactly $t$ independent relations occur among these $J_t$ classes: the aggregates $Q_i$ are cubes, and by Kummer theory the kernel of $K^\times/K^{\times3}\to K_t^\times/K_t^{\times3}$ is their span. The three old point classes are independent on the original support. Conversely, a rational radicand locally soluble over $K_t$ can have no further support outside $3n\prod Q_i$, by unramifiedness at all other places and the unramified Kummer condition. At the original places $K_t/K$ is locally split; local restriction from $\mathbf Q$ to $K$ is injective modulo cubes and preserves and detects isogeny local conditions by degree two. Remove the new factors, which are cubes at those original places. The remaining class satisfies the original rational Selmer conditions, including valuation zero at $3$, and belongs to $\langle n,u,v\rangle$. This proves the exact dimension assertion of (2).

At higher levels the only additional cube relations have fresh support, so all these classes remain independent in the direct limit modulo the old aggregate relations. They remain in the ordinary $\Sha$ over the infinite union, since each torsor is locally soluble at a finite level and the point Kummer image is constant. They are Galois-invariant as restrictions of rational cohomology classes. Over $L_t$ each class is locally soluble by restriction-corestriction along $K_t/L_t$ of degree two, and independence persists by restriction back to $K_t$. With no redundant primes, $d$ doubles at each step starting at two; step $i$ adds $2^i$ markers and one final prime. Hence $J_t-t=2^{t+1}-2$ in that case.

## The exact order over a real cubic field

Take $t=1$, choose $J-1\ge2$ markers including any redundant ones, and one last correction prime. Write $L=\mathbf Q(\sqrt[3]Q)$, $m_+=nQ$ and $m_-=nQ^2$; $Q^2$ represents the exponent $-1$ modulo cubes. Define the rational homomorphism
$$
   \Phi:X=C_n\times C_{m_+}\times C_{m_-}
           \longrightarrow Y=\operatorname{Res}_{L/\mathbf Q}C_n
$$
by summing the three natural geometric isomorphisms over $L$, using the fixed real cube root of $Q$ and its square. After base change to a common splitting field the matrix has rows $(1,1,1)$, $(1,\omega,\omega^2)$ and $(1,\omega^2,\omega)$, up to interchange of the two nonidentity characters and the scalar identifications of the inputs. With the product principal polarizations its dual is the conjugate transpose. Thus $\Phi^t\Phi=\Phi\Phi^t=[3]$. The degree of $\Phi$ is a power of three and it is an isogeny. By Shapiro and the local Shapiro maps $\Sha(Y/\mathbf Q)=\Sha(C_n/L)$. Its $3$-primary group is finite by the tower argument, or directly by the isogeny and finiteness of the $3$-primary group of $X$.

Use $z(f)=|\operatorname{coker} f|/|\ker f|$ on rational or local points. For a map of $3$-power degree between these principally polarized varieties, the alternating duality and isogeny Selmer formula give
$$
 \frac{|\Sha(X/\mathbf Q)[3^\infty]|}{|\Sha(Y/\mathbf Q)[3^\infty]|}
      =\frac{z(\Phi^t(\mathbf Q))}{z(\Phi(\mathbf Q))}
                           \prod_v z(\Phi(\mathbf Q_v)).                     \tag{8}
$$
Indeed the quotient of the two finite primary orders equals the ratio of the two Sha kernels by adjointness and perfectness on these primary groups. Divide the isogeny Selmer-size formula by the two rational point cokernels to obtain the displayed expression. This uses finiteness only at $3$. [Tate–Milne isogeny formula and its primary form, Dokchitser–Dokchitser, §4.1](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n1-p11-p.pdf)

The kernel/cokernel ratio of $\Phi$ on rational points has trivial $3$-part: the rank-two factor already maps isomorphically onto $C_n(L)=C_n(\mathbf Q)$, and the other two factors have rank zero and no rational $3$-torsion. There is also no rational $3$-torsion on $C_n$. From $\Phi^t\Phi=[3]$ the dual ratio on rational points has $3$-part $3^2$.

Here is the local calculation in (8). At each original place $v\mid 6n\infty$, $Q$ is a local cube. Write $k=\mathbf Q_v$ and $k'=k\otimes K$. Then $L\otimes k=k\times k'$ and the three source curves are each locally isomorphic to $E$. The output of $\Phi$ is
$$
     (P_0+P_++P_-,\, P_0+\omega P_++\omega^2P_-)\ \in E(k)\times E(k').
$$
To compute the $3$-part take the plus and minus components of $E(k')$ using the involution of $k'/k$. This decomposition is exact up to groups of $2$-power order, also at the real place; equivalently use the natural degree-$2$ isogenies to the plus curve and its $-3$ twist and their duals. Replacing $(P_+,P_-)$ by their sum and difference has index or kernel only at $2$. On $P_0$ and the sum coordinate the first two outputs are $(P_0+S,P_0-S/2)$; the matrix is equivalent away from $2$ to $\operatorname{diag}(1,3)$. On the difference coordinate the output is $(\omega-\omega^2)(P_+-P_-)/2$. Under the isomorphism from the minus curve to $A_n$ this is, up to $3$-adic unit factors, the rational isogeny $\phi$. Indeed the CM endomorphism $\omega-\omega^2$ has degree three, lies in the minus part and has the same kernel as $\phi$. Thus the $3$-part of $z(\Phi(k))$ is that of $z([3]:E(k)\to E(k))z(\phi:E(k)\to A_n(k))$.

Outside $6nQ$ all curves and the unramified Weil restriction have good reduction, so all pertinent local ratios are one. At each of the $J$ primes $\ell\mid Q$ the original curve has good reduction also over $L_w$, and the Weil restriction has component number one. For the latter fact the Néron model of a Weil restriction is the restriction of the integral Néron model; reduction through a ramified local algebra has a connected kernel by smoothness, so its component quotient is the one over the residue extension. The other two source curves have types IV and IV*, respectively, by valuations $2,4$ of their Mordell coefficients. Both component groups have order three: in Tate's test the leading unit has square class $-3$, which is square at the split $\ell>3$. The isogeny differential is a unit on the local Néron lattices since its composite with the dual is $[3]$, a unit there. Consequently $z(\Phi(\mathbf Q_\ell))=3^{-2}$.

Over the original places the local $[3]$ ratios have product one: the $3$-adic factor is $3$ by the local differential and the real one is $1/3$ since the real elliptic group is connected. All other finite local factors are one. The original local $\phi$ ratios have product $3^4$ by the four inert prime divisors in R2650, each contributing $3$, with real, $3$-adic and other factors one. Therefore $\prod_v z(\Phi(\mathbf Q_v))$ has $3$-part $3^{4-2J}$. Since the left numerator in (8) is $3^4$, the exact order is
$$
                        |\Sha(C_n/L)[3^\infty]|=3^{2J-2}.                   \tag{9}
$$

## The elementary divisors from the two pairing values

Let $S=\Sha(C_n/L)[3^\infty]$, $S_\pm=\Sha(C_{m_\pm}/\mathbf Q)[3^\infty]$. Let $r_\pm:S_\pm\to S$ be the two natural maps induced by the corresponding columns of $\Phi$, and $c_\pm:S\to S_\pm$ their dual maps. Write the two $S_\pm$ as $\mathbf F_3^2$ in the respective bases from (4). The restricted marks are
$$
      u+L(u),\ v+L(v) \quad\hbox{and}\quad u-L(u),\ v-L(v).
$$
After restriction and the twist identifications, the rational factors $u,v$ come from points on the original $A_n$ and vanish in $S$. The marked parts $L(u),L(v)$ are independent in (2): their two non-redundant marker directions are independent even modulo the aggregate containing the final correction prime. The identification induces the identity on the isogeny kernel $\mu_3$, on which the cubic twisting automorphism acts trivially. Thus $r_+=r$, $r_-=-r$ in these bases, for a single injection $r:\mathbf F_3^2\to S$.

Each $S_\pm$ carries a perfect alternating Cassels–Tate form with matrix $a_\pm J_0$, writing $J_0$ for the standard alternating matrix over $\mathbf F_3$ and identifying $j/3\bmod\mathbf Z$ with $j$. Its scalar is the actual pairing value prescribed in (6), in the order of the displayed marks, and both nonzero scalars can be prescribed independently. The global and Weil-restriction Cassels–Tate pairings make $c_\pm$ the adjoints of $r_\pm$. Let $b:S\to(\mathbf F_3^2)^*$ be the map pairing with $r(\mathbf F_3^2)$. It is surjective: the pairing of $S$ is perfect and characters of its subgroup extend to $S$, since $\mathbf Q/\mathbf Z$ is divisible. The base $3$-primary group over $\mathbf Q$ is zero. Therefore $\Phi\Phi^t=[3]$ on $S$ gives
$$
      3\,\mathrm{id}_S=r_+c_++r_-c_-=
                (a_+^{-1}+a_-^{-1})\, r J_0^{-1} b,                        \tag{10}
$$
up to the same harmless sign convention for $J_0$ in both terms. In the second product the negative sign occurs twice, once in $r_-$ and once in its adjoint.

If $a_-=-a_+$, (10) gives $3S=0$. If $a_-=a_+$, then $3S=r(\mathbf F_3^2)$, of dimension two, and $9S=0$. Together with (9) these alternatives give exactly (1), including $J=3$ in the second case. The same choices of $a_\pm$ were compatible with the varying study prime in (7), so either family of real cubic fields also has all seventeen nonidentity study-primary vanishings at the first level on its positive-upper-density set.
