# The full usual primary order on genuine wild fields and a single Jordan block with even tame action

Fix $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, a sufficiently large split prime $p$, $s$ calibrated rational inert marks $q_i$, and a fixed full-support tame character $\eta$ as in [the two cyclotomic thresholds](2026-12-13-two-exact-cyclotomic-thresholds-for-a-tame-cm-character-and-the-valuation-on-every-anticyclotomic-line-between-them.md). Thus $s=\dim\operatorname{Sel}_p(E/\mathbf Q)$, $a_i=v_p(q_i+1)$, the inertia order of $\eta$ at $(q_i)$ is $p^{b_i}$, $B=\max b_i$, $e=\phi(p^B)$, $\mathcal O=\mathbf Z_p[\zeta_{p^B}]$, $\varpi=\zeta_{p^B}-1$, and $m_i=p^{B-b_i}$. Work on one of the two split CM components of the actual integral primitive orbit variety of $\eta$, with usual discrete coefficient $A_\eta$ and coefficient ring $\mathcal O$. All lengths refer to this native ring unless an extension is indicated.

Let $L$ be any finite subextension of the compositum $K^cK^-$ of the cyclotomic and anticyclotomic $\mathbf Z_p$-extensions of $K$. Let $G=\operatorname{Gal}(L/K)$ and let $p^n$ be the order of the image of the cyclotomic generator in $G$, using the generator fixing $K^-$. This works for diagonal subfields as well as rectangular ones. Put $k_i=\max(0,n+1-a_i)$. There are $|G|/p^{k_i}$ places of $L$ over the inert prime $(q_i)$ because the wild anticyclotomic Frobenius is trivial and the cyclotomic Frobenius generates the subgroup of the cyclotomic image of order $p^{k_i}$.

**Theorem.** If $n<\min_i(a_i+b_i)$, the entire usual group $\operatorname{Sel}(L,A_\eta)$ is finite, is all on the $\Sha$ side of Kummer, and satisfies
$$
 \operatorname{length}_{\mathcal O}\operatorname{Sel}(L,A_\eta)
     =\sum_i m_i\left(|G|-\frac{|G|}{p^{k_i}}\right).
 \tag{1}
$$
In particular over $C_nN_t$, where $[C_n:K]=p^n$, $[N_t:K]=p^t$ on the two indicated axes, this is
$$
      p^t\sum_i m_i\big(p^n-p^{\min(n,a_i-1)}\big).
 \tag{2}
$$
These formulas include a range of arbitrarily many cyclotomic layers in which every individual wild character on its native lattice has zero whole Selmer. The true integral field lattice need not have zero Selmer.

More generally take any $n$, assuming that every wild character factor occurring in $L$ has finite usual Selmer at the native coefficient place and on the dual determination. Choose a finite extension $\mathcal O'$ of $\mathcal O$ containing the values of all characters of $G$, with ramification index $r$, and let $d_\chi$ be the $\mathcal O'$-length of the corresponding actual discrete usual Selmer on $A_{\eta\chi}$ after this scalar extension. Then
$$
 \operatorname{length}_{\mathcal O}\operatorname{Sel}(L,A_\eta)
  =\frac1r\sum_{\chi\in\widehat G}d_\chi+
  \sum_i \frac{|G|}{p^{k_i}}
  \left[m_i\big(p^{\min(k_i,b_i)}-1\big)
                    +e\max(0,k_i-b_i)\right].
 \tag{3}
$$
Inverting all wild characters gives the same sum. Both (1) and (3) concern the field's full usual primary and retain the integral correction to the sum over character lattices.

**A determined Galois module.** Prescribe $b_i=1$ at every mark, $a_1=1$ and $a_i\ge2$ for all others. Take $L=C_1$ and $G=C_p=\langle g\rangle$. With its natural wild Galois action,
$$
 M=\operatorname{Sel}(C_1,A_\eta)\simeq
              \mathbf F_p[C_p]/((g-1)^{p-1}).
 \tag{4}
$$
In particular the actual underlying primary group is $(\mathbf Z/p)^{p-1}$ on this single CM component. The native tame coefficient $\varpi=\zeta_p-1$ acts on (4) by a polynomial in the square of the Cayley parameter $z=(g-1)/(g+1)$, with zero constant term. Thus
$$
                   \varpi M\subseteq z^2 M,\qquad
                   \varpi^{(p-1)/2}M=0 .
 \tag{5}
$$
The assertions are unchanged on the opposite old CM component. The prescribed depths can be achieved by the exact cyclotomic lift of reflection Frobenius and the independent old Kummer rows in the two-threshold theorem.

## An additive length after relaxing the tame places

Consider first any one of the character factors over $K$ and work over $\mathcal O'$. Denote the discrete coefficient by $A$ and its Tate dual lattice by $T^*$. At a marked place the tame inertia generator acts by a nontrivial scalar $\lambda_i$ with $v_\varpi(\lambda_i-1)=m_i$ in the native ring. The $p$-primary quotient of tame inertia is procyclic and the residue-characteristic wild inertia has no positive $p$-cohomology. The remaining prime-to-$p$ inertia acts trivially on this good-old, angular coefficient. Thus $H^1(I,A)=0$, since multiplication by the nonzero scalar $\lambda_i-1$ on the divisible module is onto. Consequently the entire local $H^1(K_{q_i},A)$ is unramified. Its length, in native $\mathcal O$ valuation units, is
$$
 c_i(\chi)=\begin{cases}
 m_i,&\operatorname{ord}(\chi(\mathrm{Fr}_{(q_i)}))\le p^{b_i},\\
 e/\phi(p^j),&\operatorname{ord}(\chi(\mathrm{Fr}_{(q_i)}))=p^j,\ j>b_i .
 \end{cases}
 \tag{6}
$$
Indeed $A^I$ has length $rm_i$ over $\mathcal O'$, and unramified cohomology is its quotient by Frobenius minus one. The old scalar $-q_i$ is one modulo $p$; thus the order of the wild multiplier gives (6), including equality of its depth with the tame depth. The usual discrete condition away from $p$ is zero. Over $L$ itself all such inertia modules for the *fixed* $A_\eta$ still have native length $m_i$ and the unramified Frobenius is a power of $-q_i$, hence acts trivially. The full local quotient there consequently has length $m_i$ at each of the $|G|/p^{k_i}$ places.

Relax the usual structure fully at every marked prime, denoting it by $\mathcal R$. For each character whose usual group and dual usual group are finite, finite-level Poitou–Tate and passage to the discrete limit give
$$
 \operatorname{length}_{\mathcal O'}\mathcal R(A)
                =d_\chi+r\sum_i c_i(\chi).
 \tag{7}
$$
The quotient onto the direct sum of these local groups is surjective since the compact dual usual Selmer is zero: its rational group is zero and its global degree-one cohomology has no integral torsion by zero global residual invariants. This same reasoning applies over $L$ once rational finiteness is known there. It follows by isogeny decomposition from finiteness of the rational Selmer groups of all character constituents. The actual point rank is then zero.

We justify why the left side of (7), unlike the primitive usual length, adds across the **true regular lattice**. Shapiro uses the coefficient $A_\eta\otimes_\mathcal O\mathcal O[G]$ over $K$ with the Galois action on the regular lattice. After extending to $\mathcal O'$, filter that free lattice by saturated sublattices with rank-one character quotients: take a full flag of character subspaces over its fraction field and intersect with the original lattice. Each successive quotient is a free rank-one $\mathcal O'$-lattice of the indicated character. Tensoring by the discrete cofree coefficient preserves the short exact sequences since their lattice quotients are free.

Here is a direct cohomological proof of additivity on this filtration. Let $S$ contain the marked places, old bad primes, primes over $p$ and infinity. At all unmarked good primes away from $p$ the discrete unramified condition is zero since Frobenius has no eigenvalue one on the rational representation. This also holds on the successive extensions, as is seen from their eigencharacters. At the old bad places the local $H^1$ is zero: residual inertial invariants of the coefficient and the dual vanish, and the local Euler characteristic away from $p$ gives the assertion on residual modules, hence on their extensions and direct limits. At the two places over $p$ the usual conditions on the chosen CM line are full at the connected place and zero at the étale place, including after these finite wild twists. This follows from nonanomalous residual characters, the two Hodge–Tate weights and the Bloch–Kato dimension calculation in the [two-threshold theorem](2026-12-13-two-exact-cyclotomic-thresholds-for-a-tame-cm-character-and-the-valuation-on-every-anticyclotomic-line-between-them.md). For the regular lattice these conditions are the same under Shapiro; for each filtered lattice the corresponding rational representation is a direct sum of the same types, and the same residual invariant vanishing removes integral corrections. Thus the relaxed discrete group is the kernel of localization from $H^1(G_{K,S},A)$ to the single strict étale $p$-place's $H^1$, with the full condition at all marks.

For a rank-one graded piece, $H^2(G_{K,S},A)=0$. Its local degree-two groups vanish since the dual lattice has zero invariants at every place of $S$ with nonzero $p$-cohomological dimension. At the marked places its inertia is nontrivial, at old bad places use the prime-to-$p$ inertial type, and at the ordinary $p$-places use the residual nonanomalous characters on the étale line and the nonzero Hodge–Tate weight on the other line. The remaining everywhere locally trivial kernel is dual by Poitou–Tate to the compact locally trivial group in degree one, which lies in the zero compact dual usual Selmer. The relaxed localization onto the strict $p$-place's $H^1$ is also surjective by Poitou–Tate: the compact dual conditions are usual at $p$ and strict at the marks, hence their Selmer group is contained in that same zero compact dual. Global degree zero of the discrete coefficient and local degree zero at the strict $p$-place vanish on the filtration by their residual characters. At that local place the degree-two discrete group vanishes by duality on the graded pieces and therefore also on their extensions. It now follows successively from the long exact cohomology sequences that global and strict local $H^1$ form short exact sequences for each filtration step. The surjectivity of localization and short exactness for the relaxed kernels follow by induction and the snake lemma. This proves the asserted length additivity with the original saturated lattice. Equivalently one may use the compact Selmer complex with zero local complex at each mark and its relaxed dual.

It follows that over $\mathcal O'$ the relaxed regular length is $\sum_\chi(d_\chi+r\sum_i c_i(\chi))$. Descent of lengths to $\mathcal O$ divides by $r$. Subtract the full local correction $m_i|G|/p^{k_i}$ on the actual wild field, by the surjectivity for (7) over $L$. The restriction of the characters of $G$ to the cyclic decomposition group at $q_i$ runs over its full character group with multiplicity $|G|/p^{k_i}$. For its characters of order at most $p^{b_i}$ the length (6) is $m_i$. For each larger exact order $p^j$ the total over the $\phi(p^j)$ characters is $e$. Therefore
$$
 \sum_{\chi\in\widehat G}c_i(\chi)=
 \frac{|G|}{p^{k_i}}\big(m_i p^{\min(k_i,b_i)}
                            +e\max(0,k_i-b_i)\big).
$$
This proves (3). In the specified zero region every $d_\chi$ is zero and $k_i\le b_i$ by the two-threshold theorem. Equations (1) and (2) follow. For fixed $n$ in (2), exact nonanomalous control on extending $N_t$ to $K^-$ also identifies the usual anticyclotomic dual over $C_nK^-$ as torsion with characteristic ideal $\big(\varpi^{\sum_i m_i(p^n-p^{\min(n,a_i-1)})}\big)$. Indeed the finite coinvariant lengths equal that coefficient times $p^t$ for every $t$; the one-variable structure theorem gives precisely this $\mu$ and zero $\lambda$. In this control the marked places split in the added anticyclotomic direction, so their usual condition descends exactly.

## A single full Jordan block

Under the choices of (4), $e=p-1$, $m_i=1$ and only the first mark has nontrivial wild decomposition group. Formula (1) gives $\mathcal O$-length $p-1$. Thus $p$, a unit times $\varpi^{p-1}$, kills the entire module, which has $\mathbf F_p$-dimension $p-1$. Its $G$-invariants have dimension one by the fixed-subgroup formula of the two-threshold theorem. Hence the nilpotent operator $g-1$ has precisely one Jordan block. This gives (4). The coefficient operator $\zeta_p-1$ commutes with $g$, so it has a unique polynomial representative $f(g-1)$ of degree less than $p-1$ with $f(0)=0$.

There is already a check on the linear term from the individual integral twists. For every $a\bmod p$, twist the fixed coefficient by the character $g\mapsto\zeta_p^a$. Over $K$ its full usual Selmer vanishes. Its group of fixed classes on restriction to $C_1$ has dimension one, by the local restriction proof of the two-threshold theorem: at $q_1$ the unramified multiplier $\zeta_p^a$ acts trivially on the length-one inertia invariants and the residue degree is $p$; every other marked place splits. Thus $\ker(g-\zeta_p^a)$ on $M$ has dimension one for every $a$. In the polynomial representation a nonzero linear coefficient of $f$ would give some $a$ such that $(1+t)-(1+f(t))^a$ is divisible by $t^2$, for $t=g-1$. This gives a kernel of dimension at least two, a contradiction.

To get all the parity in (5), take the actual orbit variety $D=\ker(\operatorname{Res}_{H/K}E\to E)$, where $H/K$ is the tame order-$p$ field cut out by $\eta$. A chosen tame generator $h$ acts by the coefficient $\zeta_p$ on the native lattice, up to choosing the corresponding embedding. Over $K$, the map $h-1$ induces an isomorphism $\theta:D^\vee=\operatorname{Res}_{H/K}E/E\to D$. Under it the dual endomorphism of $h$ on $D^\vee$ corresponds to $h^{-1}$ on $D$, since the split product polarization transposes the permutation matrix. The same identification carries old CM dual action to conjugate old CM action. Complex conjugation $c$ preserves the norm kernel, inverts $h$ and interchanges the two split old CM components. It commutes with $g$, because the wild extension is cyclotomic. From the perfect Cassels–Tate pairing on the finite primary groups of $D,D^\vee$ over $C_1$ obtain a nondegenerate pairing on the chosen single CM component by pairing $x$ against $\theta^{-1}cy$. Indeed the compact dual branch is the opposite old CM component, and $c$ carries the chosen component isomorphically onto it. Naturality gives
$$
           (hx,y)=(x,hy),\qquad (gx,y)=(x,g^{-1}y).
$$
For the first identity use $\theta h^\vee\theta^{-1}=h^{-1}$ and $ch=h^{-1}c$. For the second use Galois invariance of Cassels–Tate and the fact that $g$ commutes with $c$ and $\theta$. No symmetry type of this auxiliary pairing is required. In (4) its adjoint on the polynomial algebra therefore sends $g$ to $g^{-1}$ and fixes $h-1$. As $p$ is odd, $z=(g-1)/(g+1)$ is an alternative parameter with $g^{-1}$ corresponding to $-z$. A polynomial representing $h-1$ must be unchanged by $z\mapsto-z$ modulo $z^{p-1}$, hence has only even powers and zero constant. This proves (5).

The [invariant-subgroup theorem](2026-12-13-two-exact-cyclotomic-thresholds-for-a-tame-cm-character-and-the-valuation-on-every-anticyclotomic-line-between-them.md) calculated the classes fixed by the entire cyclotomic group. Formula (3) calculates the full order by keeping the regular lattice throughout and accounts separately for every order of wild Frobenius. In (4) only one of the $p-1$ actual dimensions is fixed. The construction still uses an original residual basis at each varying study prime and imposes no upper bound on $s$.
