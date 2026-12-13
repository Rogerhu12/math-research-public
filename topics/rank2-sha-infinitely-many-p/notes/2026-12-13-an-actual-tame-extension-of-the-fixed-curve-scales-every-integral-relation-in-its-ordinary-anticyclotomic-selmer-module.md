# An actual tame extension of the fixed curve scales every integral relation in its ordinary anticyclotomic Selmer module

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $p$ a sufficiently large rational prime split in $K$. Let $s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$, $N/K$ the anticyclotomic $\mathbf Z_p$-extension unramified away from $p$, $\Gamma=\operatorname{Gal}(N/K)$, $\Lambda=\mathbf Z_p[[\Gamma]]$, and $N_n/K$ its degree-$p^n$ layer. All Selmer groups below are the usual groups of this same elliptic curve or of the indicated integral CM orbit variety. For the infinite fields take direct limits of the finite-layer usual groups.

For any $B\ge1$ there exists a cyclic extension $H_{B+1}/K$ of order $p^{B+1}$, anticyclotomic and tamely ramified at $s$ distinct rational inert primes $q_i$, with full inertia order at each. Put $H_j/K$ for its degree-$p^j$ layer and
$$
 M_j=\operatorname{Sel}_{p^\infty}(E/H_jN)^\vee,\qquad
 M_{j,n}=\operatorname{Sel}_{p^\infty}(E/H_jN_n)^\vee .
$$
In particular $M_0$ is the original anticyclotomic usual module over $K$. All $\Gamma$-actions use the lift fixing $H_{B+1}$, which exists uniquely since the towers are disjoint over $K$.

**Theorem.** Put $m=2s$. For some minimal generating presentation $M_0=F/L_0$, $F=\Lambda^m$, one has simultaneous abstract $\Lambda$-module isomorphisms
$$
                    M_j\simeq F/(p^j L_0)\qquad (0\le j\le B).
 \tag{1}
$$
The presentation can be chosen compatibly with multiplication by $p$ between successive layers. In particular
$$
 M_j/p^jM_j\simeq(\Lambda/p^j)^m,\qquad p^j M_j\simeq M_0.
 \tag{2}
$$
All integral Fitting ideals satisfy
$$
 \operatorname{Fitt}_{i,\Lambda} M_j
  =p^{j(m-i)}\operatorname{Fitt}_{i,\Lambda} M_0\qquad(0\le i\le m).
 \tag{3}
$$
The ordinary CM module is torsion. Its Iwasawa invariants consequently satisfy $\mu(M_j)=\mu(M_0)+jm$ and $\lambda(M_j)=\lambda(M_0)$. More precisely, at the height-one prime $(p)$ every elementary exponent increases by $j$ after padding the original list by zero exponents to $m$ places. At every other height-one prime the whole localized module is unchanged. Assertions (1)–(3) apply to either CM component over $K$ with $m=s$. No hypothesis on the original $\Sha(E/\mathbf Q)[p^\infty]$ is imposed.

The same chosen presentation gives, at once for every $n\ge0$,
$$
 M_{j,n}\simeq
   \mathbf Z_p[\Gamma/\Gamma^{p^n}]^m/(p^j\overline{L}_{0,n}),
 \qquad
 M_{0,n}\simeq\mathbf Z_p[\Gamma/\Gamma^{p^n}]^m/\overline{L}_{0,n},
 \tag{4}
$$
where the bar is the image of $L_0$ in the indicated free module. These are isomorphisms of actual integral modules, including all finite submodules. In particular in $H_jN_n$ the full residual Selmer group has dimension $2sp^n$ for every $1\le j\le B$. The point lattice has the same $p$-adic completion as in $N_n$.

## Nonanomalous ordinary descent of the primitive orbit

Apply the [all-inert reflection-field construction](2026-12-13-the-first-layer-where-all-inert-marks-ramify-determines-the-entire-usual-primary-in-every-higher-reflection-field.md) with equal inertia orders $p^{B+1}$ and any prescribed rational dual basis of the original residual Selmer. We use only the first $B$ layers in (1). The extra layer will prove an injection at the top. Each $q_i$ is inert with $q_i\equiv-1\bmod p^{B+1}$. Every $(q_i)$ splits completely in $N$: its unramified Frobenius is fixed by complex conjugation in a torsion-free group on which conjugation acts by inversion. The tame and wild towers intersect trivially since every nontrivial subfield of the cyclic tame tower ramifies at a $q_i$.

The ordinary residual eigenvalue of $E$ is nonanomalous for every such sufficiently large split $p$. Indeed $(0,15)$ is a flex and a rational point of order three. Its reduction at $p>5$ gives a factor of three in $\#E(\mathbf F_p)$. A split $p$ is $1\bmod3$. For large $p$, $p\mid\#E(\mathbf F_p)$ would give $\#E(\mathbf F_p)=p$ by the Hasse bound, an impossibility. In particular the ordinary unramified quotient and the corresponding dual ordinary quotient have zero residual local invariants. This persists in local $p$-extensions and on multiplying the character by any finite $p$-power angle.

For each $1\le j\le B+1$ let $C_j/K$ be the relative primitive orbit variety, that is the kernel of
$$
 \operatorname{Res}_{H_j/K}E\longrightarrow\operatorname{Res}_{H_{j-1}/K}E .
$$
Its integral Galois lattice is $\mathbf Z[\zeta_{p^j}]$, by identifying the kernel in the cyclic group ring with $(g^{p^{j-1}}-1)\mathbf Z[C_{p^j}]$. Its dual is isomorphic to it since over $H_{j-1}$ the endomorphism $h-1$ of the split product identifies the quotient by the diagonal with the norm kernel for the step generator $h$. All faithful characters at this layer have full support with $s$ independent transverse old CM rows and independent dual rows. The integral calculation in the reflection-field theorem gives $\operatorname{Sel}_{p^\infty}(C_j/K)=0$, including both split coefficient factors.

In fact
$$
         \operatorname{Sel}_{p^\infty}(C_j/N_n)=0
               \qquad(1\le j\le B+1,\ n\ge0).
 \tag{5}
$$
Work on each coefficient line. The old residual character over $K$ is nontrivial prime-to-$p$ and stays nontrivial on a Galois $p$-extension. Hence invariants in global $H^1$ descend, by inflation-restriction for the discrete coefficient. At the marked places local conditions descend because all places split completely in $N$. At other good places away from $p$ the wild extension is unramified, inertia is unchanged, and unramified $H^1$ on the divisible good coefficient is zero since the weight-one Frobenius is not one. The old bad places have a prime-to-$p$ inertia element acting without residual invariants and give no unramified restriction kernel. At places above $p$ our variety has good ordinary reduction: the tame tensor factors are unramified there. On the connected CM component the usual discrete condition is full, and on the étale component it is zero. One can see this from the usual ordinary condition on the quotient and the absence of local invariants on the quotient and the dual quotient. Equivalently the connected rational line has $H^1_f=H^1$ by the local Bloch–Kato dimension formula and vanishing of its dual invariants, with no integral $H^2$ correction. The étale line has $H^1_f=0$. Restriction on the unramified quotient cohomology is injective by the same absence of invariants over the extension. Consequently an invariant of the usual discrete Selmer over $N_n$ descends to the zero group over $K$. Every nonzero discrete $p$-primary module of a finite $p$-group has nonzero invariants (apply this to a nonzero finite residual submodule). This proves (5) and the identical assertion for duals. The vanishing holds on the entire tower by passage to the direct limit.

For comparison, [the zero anticyclotomic tower for a level-raised form](2026-12-13-an-entire-anticyclotomic-tower-of-zero-usual-selmer-groups-its-exact-greenberg-module-and-the-original-full-two-variable-module-in-a-divided-native-presentation.md) already uses this complete splitting and nonanomalous descent. Here (5) applies to every *integral relative norm factor* of one tame extension of the original $E$, and (1) concerns the ordinary Selmer of $E$ itself on that extension.

## All marked residual evaluations on the primitive layers

Fix $n$ and write $A_{j,n}=\operatorname{Sel}_{p^\infty}(E/H_jN_n)$, $S_{j,n}=\operatorname{Sel}_{p}(E/H_jN_n)$. Since every field in question is a $p$-extension of $K$ disjoint from the residual Cartan extension, there is no rational $p$-torsion and $A_{j,n}[p]=S_{j,n}$. Each marked prime splits into $p^n$ primes along the wild direction, each with unaltered residue field $\mathbf F_{q_i^2}$ and full rational $E[p]$. These primes are totally tamely ramified in every tame step. We claim
$$
 \begin{aligned}
  S_{j,n}&\ \xrightarrow[\rm loc]{\ \sim\ }\
    \bigoplus_{v\mid\prod_i q_i}E(k_v)/p
          &&(1\le j\le B),\\
  \operatorname{res} A_{j-1,n}&=pA_{j,n},\qquad
     \operatorname{Nm}:A_{j,n}\twoheadrightarrow A_{j-1,n},
     \qquad \operatorname{res}\operatorname{Nm}=p
          &&(1\le j\le B).
 \end{aligned}
 \tag{6}
$$
All the displayed restrictions in the second line are injective. The first line is $\Gamma/\Gamma^{p^n}$-equivariant, with the places above each individual $q_i$ a regular orbit and fixed residue identifications.

Here are the steps needed to apply the primary division argument on the higher, possibly ramified, wild base. For any $0\le j\le B$ set $F=H_jN_n$, $L=H_{j+1}N_n$. The relative norm kernel $D/F$ and its dual have zero entire integral Selmer by Shapiro and (5) at $j+1$. The underlying isogeny $\delta=h-1$ of $D$ has kernel the diagonal $E[p]$. The $\delta$-Selmer vanishes and the usual $S_{j,n}$ strict at all marked places injects into it. At places above $p$ the base may be ramified: instead of using full faithfulness of finite flat models over this base, the generic identification $D[\delta]=E[p]$ respects the two CM ordinary components. Both discrete and residual conditions on the first component are full (the dual has no residual invariants) and on the other are zero (it has no residual invariants). These statements hold for $D$ as well: the step is unramified at $p$ and its unramified $p$-power lattice twists reduce to the same prime-to-$p$ scalar on the étale quotient. At other unmarked good places the finite conditions are unramified; at old bad places the prime-to-$p$ inertia has no residual invariants. Thus localization in (6) is injective on $S_{j,n}$ even for $j=B$. This is the use of the extra layer.

On each step let $R_F$ be the rank of $E(F)$, which equals that of $E(L)$ by the vanishing for the relative norm factor. The completed point lattices agree because there is no new $p$-torsion. Consequently restriction on usual Weil–Châtelet is injective by inflation-restriction. Global duality for $D,D^\vee$ gives an isomorphism of the primary Weil–Châtelet of $D$ to the sum of its local groups. Applying the global and local norm sequences gives the kernel of norm on $\Sha[p^\infty]$ as the cokernel of the global point-norm quotient in the sum of local point-norm quotients. Only the $sp^n$ marked places contribute, with full quotients $E(k_v)/p$ of dimension two. The unramified norm is onto on the connected special fiber by Lang and on the formal group via traces on successive residue layers, also at $p$. The old bad geometric component groups are prime to large $p$. The global source $E(F)/p$ injects on these marks by the preceding strict injectivity. The norm kernel on the whole primary therefore has dimension $2sp^n-R_F$.

This norm kernel equals $\Sha(E/L)[p]$: all upstairs primary classes are invariant since their map to $\Sha(D^\vee/F)[p^\infty]$ is zero in the dual norm sequence, and restriction on Weil–Châtelet is injective. Thus $\dim S_{j+1,n}=2sp^n$, proving the first line of (6) for $1\le j+1\le B$ by the just-established strict injectivity on the upper layer. Norm on primary $\Sha$ is onto: a lower locally trivial class has global $p$-division by vanishing of the degree-two locally trivial obstruction on $E[p]$ (finite duality, Chebotarev and the prime-to-$p$ central scalar $-I$). By finite Poitou–Tate and strict injectivity on the lower layer, the local values of the division can be canceled outside the marks using a global $E[p]$-class. Restriction at the totally ramified marks kills all local Weil–Châtelet $p$-torsion by duality with the full norm quotient $E(k_v)/p$. The restricted division is then locally trivial and has the required norm. These norm-kernel and norm-surjectivity arguments are written out in the [first full-ramification step](2026-12-13-the-first-layer-where-all-inert-marks-ramify-determines-the-entire-usual-primary-in-every-higher-reflection-field.md).

Finally restriction on $A_{j,n}$ is injective by zero global invariants of $E[p^\infty]$, and the norm is surjective by the Kummer sequence using the primary surjectivity and multiplication by $p$ on the divisible point contribution. All upstairs discrete Selmer classes are invariant as well. Indeed the map from $\operatorname{Res}_{L/F}E[p^\infty]$ to $D^\vee[p^\infty]$ in the dual norm sequence sends them to its zero usual discrete Selmer, hence they come from the diagonal global cohomology of $E[p^\infty]$. Restriction followed by norm in the upper group is therefore multiplication by $p$. This proves the second line of (6), with its identifications commuting with $\Gamma$ and all wild restrictions.

## The integral relation module

Let $A_j=\varinjlim_n A_{j,n}$. On residual marked evaluations, restriction along $N_{n+1}/N_n$ repeats each local value on all $p$ places above it, with unaltered residue field. Thus the first line of (6) gives
$$
 M_j/pM_j=(A_j[p])^\vee\simeq(\Lambda/p)^m\qquad (1\le j\le B).
 \tag{7}
$$
More explicitly, at each finite level the dual map is the natural quotient between the regular finite group algebras, with two marked residual coordinates per rational mark. The interchange of the direct limit and the $p$-kernel is exact. Norm and restriction in (6) give $A_{j-1}\simeq pA_j$; dualizing, $pM_j\simeq M_{j-1}$, compatibly from the fixed surjective dual of restriction. In fact the duals of the two maps compose to multiplication by $p$ and the dual of norm is injective with image $pM_j$.

Choose lifts in $M_B$ of a basis in (7) to give a surjection $F=\Lambda^m\to M_B$ by compact Nakayama. These generators are minimal. Multiplying by $p^i$ gives $p^iM_B/p^{i+1}M_B\simeq(\Lambda/p)^m$ for $0\le i<B$. The surjection from the corresponding graded piece of $F$ to each such piece is an isomorphism, being a surjection between free modules of the same finite rank over the local ring $\mathbf F_p[[\Gamma]]$. Hence $F/p^BF\to M_B/p^BM_B$ is an isomorphism, and its relation submodule $L_B$ lies in $p^BF$. Identifying $p^BF$ with $F$ by division by $p^B$ identifies $p^BM_B$ with $F/(p^{-B}L_B)$, so $L_0=p^{-B}L_B$ gives the presentation of the original group. Applying the same argument with $p^{B-j}M_B=M_j$ gives (1) simultaneously for all $j$.

The chosen generating set is minimal also at $j=0$. Indeed $(A_0[p])^\Gamma$ agrees with the original $S_K$: global restriction has zero invariant obstruction, the ordinary conditions descend as in (5), and at unramified good places away from $p$ any class restricting into the usual discrete condition belongs to the zero unramified discrete group already. Old additive places descend as before. Thus $M_0/(p,\gamma-1)M_0$ has dimension $2s$ by the two conjugation signs. Presentations over $\Lambda$ are finite because it is noetherian. Every minor of a relation matrix with $m-i$ columns and rows acquires a factor $p^{j(m-i)}$ when the whole relation module is multiplied by $p^j$, proving (3), with the convention $\operatorname{Fitt}_m=\Lambda$. Localizing the presentation gives the elementary exponent and invariant assertions. Torsion of the original split ordinary anticyclotomic module follows from the CM main conjecture and nonvanishing at sufficiently deep anticyclotomic characters of the original positive-sign branch. [Burungale–He–Kobayashi–Ota, Theorem 1.3(a)](https://arxiv.org/pdf/2408.13932#page=4).

For (4), exact ordinary control gives $A_j^{\Gamma^{p^n}}=A_{j,n}$. Global and ordinary local conditions descend using the absence of residual invariants; at the marked good places the anticyclotomic tower splits completely, and at all other primes away from $p$ one uses unramified restriction as above. This works for the actual curve $E/H_j$, which still has good ordinary reduction and is nonanomalous over its unramified local $p$-extension. Dualizing gives the quotient by $\gamma^{p^n}-1$, proving (4). Every map and decomposition in the proof is compatible with the two CM idempotents at a split study prime. Each marked local residue group supplies one dimension per idempotent and the two original residual component dimensions are $s$, giving the asserted single-component versions.

This extends [the finite reflection-field primary calculation](2026-12-13-the-first-layer-where-all-inert-marks-ramify-determines-the-entire-usual-primary-in-every-higher-reflection-field.md) from finite layers of the tame variable to the actual integral original module in the independent wild variable. Rationally all additional tame character factors vanish throughout this tower. The positive $\mu$ increment in (3) records the integral difference between the actual regular lattice and the direct sum of its character lattices. Formula (1) retains the original relations $L_0$; it does not calculate their vanishing order at the trivial wild character.
