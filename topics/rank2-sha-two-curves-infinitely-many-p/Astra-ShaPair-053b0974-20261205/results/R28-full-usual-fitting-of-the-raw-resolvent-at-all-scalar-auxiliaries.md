# R28. Full usual Fitting factors for the original raw Robert resolvent, including scalar auxiliaries

**Proved intermediate result. The original infinitude problem remains open.**
2026-12-05. This extends the integral original resolvent; every usual Kummer local condition is retained.

**Theorem.** Fix $d=137$ or $219$, the original $E_d:y^2=x^3-d^2x$, a sufficiently large split study prime $p$, and a formal place $v$ above $p$ of $K=\mathbf Q(i)$. Let $\xi=\psi_{d,v}$,
\[
 T=\mathbf Z_p(1)\xi^{-1}=T_{\bar v}E_d,\qquad
 D=T^*(1)\otimes\mathbf Q_p/\mathbf Z_p=(\mathbf Q_p/\mathbf Z_p)(\xi).
\]
Let $r$ be the corank for the Selmer group of $D$ with **zero condition at both $v,\bar v$** and the usual finite conditions outside $p$, exactly as in [#53 R17](../../Astra-ShaPair-371d49f5-20261204/results/R17-integral-augmentation-and-arbitrarily-deep-actual-paired-points.md), commit b1a09ed1c47aeba100ac62cf1a4073cccaa13b1e, blob 2891100aa843cb2bf522abbe129e7aa695e5081c. The two-conjugate-axis descent there gives the usual single-line Selmer corank $s=2+\delta$, where $\delta$ is the original rational usual Sha corank. At $v$ the connected $\xi$-line contributes Kummer corank one, and at $\bar v$ the étale line contributes zero. Hence $r\ge s-1$. Under usual primary infinitude the parity input of #53 R17 gives $\delta\ge2$ and $r\ge3$.

Take any Gaussian split $Q=\lambda\bar\lambda$ outside $6pd$ and any $p^a\mid Q-1$, $a\ge1$. Use the original complete degree-$p^a$ ratio quotient $A_Q/K$, $P=\mathrm{Gal}(A_Q/K)$, $R=\mathbf Z_p[P]$, and $I=\ker(R\to\mathbf Z_p)$. The completely raw marked Robert resolvent of #53 R17 satisfies the **usual-rank** bound
\[
                              W_{d,a}\in I^s O[P].                 \tag{1}
\]
Here $O$ is the original unramified angular coefficient ring; the normalization of the present R18 differs by fixed study units. More precisely, if $p^{t_j}$ are the nontrivial finite elementary divisors of the original usual Sha dual, then $W_{d,a}$ and the applicable square $H_{Q,a}^2$ below belong to $I^s\prod_j(I,p^{t_j}) O[P]$. This includes both scalar residual Frobenius classes without the former restriction $p\nmid\operatorname{Im}\lambda$.

For $d=219$ and $Q\equiv1\bmod8$, take the actual eight-term-per-angle definite word $H_{Q,a}$ of R18. Then
\[
 H_{Q,a}^2\in I^s O[P],\qquad
 v_{\mathfrak p}(m_{1,p^a}(H_Q))\ge\lceil a/2\rceil
 \quad\text{if the original usual primary group is infinite}.       \tag{2}
\]
The second assertion holds at either study place. No scalar Brandt-index equivalence or nonzero horizontal moment is asserted.

## The actual equivariant elliptic unit

Put $\mathfrak f=\mathfrak f_dQ$, $S=\{w\mid p\mathfrak f\}\cup S_\infty$, $G_{\mathfrak f}=\mathrm{Gal}(K(\mathfrak f p^\infty)/K)$ and $\Omega=\mathbf Z_p[[G_{\mathfrak f}]]$. On the coefficient representation the tautological action is inverse. The ring map $[g]\mapsto\xi(g)[g|_{A_Q}]$ thus specializes $\Omega(1)$ to $T\otimes R$ with inverse tautological action on $R$. A simultaneous change of angular orientation applies the ring involution. Take the complete local factor $L$ of $\Omega$ at the resulting residual character, using the idempotent for the prime-to-$p$ finite character. No order of an auxiliary finite $p$-group was inverted.

Johnson-Leung–Kings, *On the equivariant main conjecture for imaginary quadratic fields*, J. reine angew. Math. 653 (2011), [published paper](https://doi.org/10.1515/crelle.2011.020), [author manuscript v2](https://arxiv.org/pdf/0804.2828v2), Definition 3.2, Proposition 3.3, Definition 3.5, Lemma 3.7, Theorems 5.6 and 5.7 and (21), use the perfect complex
\[
               C=R\Gamma(\mathcal O_K[1/p\mathfrak f],\Omega(1)).
\]
The auxiliary and old conductor places are all removed from this open scheme. Theorem 5.7 gives $\mathrm{Div}(\kappa_{\mathfrak f})=0$ for the natural comparison with the elliptic-unit module $J_\Omega(\zeta(\mathfrak f))$. Theorem 5.6 supplies its $\mu$ assumption at split $p>3$. Immediately before 5.7 the smoothed generators are given by ${}_{\mathfrak a}\zeta(\mathfrak f)=(N\mathfrak a-\sigma_{\mathfrak a})\zeta(\mathfrak f)$. Take the same $\mathfrak a=(2+i)$, primary generator $\alpha=-1+2i$, used in #53 R17. The image of $5-\sigma_{\mathfrak a}$ has residual augmentation $5-\chi_d(5)\alpha$ or its conjugate after switching study places. Its norm is $20$ or $40$, so it is a unit of $L$. Thus this actual smoothed class $z$ generates the zeta line over $L$.

JLK Definition 3.2 takes the inverse rigidified Kato theta at the primitive CM pair and norms from increased $p$-precision. At levels $\mathfrak f p^n$, $n>0$, both study places already divide the modulus, so lowering positive exponents at a still-present prime introduces no new Euler factor by Proposition 3.3(2). Definition 3.5 and Lemma 3.7 identify coefficient specialization with tensoring by the chosen character basis and then full corestriction. At finite precision and in the limit these are the original full $p$-imprimitive twisted elliptic units $c_{\mathfrak a,A_Q}$ of #53 R17's genuine-system paragraph. Taking inverse theta changes the additive Kummer sign. A coherent change of primitive torsion generator gives a group translation. Where a twelfth-power theta normalization is used, the logarithmic derivative is scaled by a study unit, as in JLK immediately after Proposition 3.3. The omitted opposite-study Euler between this system and its primitive one-sided Coleman computation is kept below. Both auxiliary primes are retained throughout.

## Maximal minors before specializing

The residual line $\mathbf F_p(\omega\bar\xi^{-1})$ has nontrivial inertia at the conjugate study place, so global residual $H^0=0$. The $p$-cohomological dimension of $G_{K,S}$, the Galois group unramified outside $S$, is at most two. The perfect complex $C_L$ therefore has a minimal free model
\[
                         [L^{t+1}\xrightarrow{M}L^t]                 \tag{3}
\]
in degrees one and two, by cochain base change to the residue field. The rank difference is one by the global Euler characteristic over the imaginary quadratic field, or by the rank-one $H^1$ and torsion $H^2$ of JLK 5.7. As all coefficient ramification lies in $S$, derived base change is computed on (3), also for the nonflat $L\to R$, by the perfect Galois-cochain base change used in JLK (21) and its cited Fukaya–Kato §1.6.5(3). One may also use [Lim–Sharifi, Proposition 3.1.3(1), Remark 3.1.5 and Theorem 3.1.8](https://www.math.ucla.edu/~sharifi/publ/noncomm.pdf): the Galois group has finite $p$-cohomological dimension and the coefficient complex is bounded, so this derived base change requires no finite Tor dimension for the map of rings. The cofactor equality is established before specializing; goodness of the JLK comparison is not asserted on a fiber where the rank drops.

Over the total quotient ring $M$ has full row rank. In these free bases the canonical generic map from inverse determinant to the kernel takes a basis to the signed maximal-minor vector $V$. Since the comparison $\kappa_{\mathfrak f}$ is the natural one and its divisor is zero, its equality of integral determinant lines gives $z=uV$ generically for a single $u\in L^\times$, up to a common determinant sign. Both vectors belong to the free module $L^{t+1}$ which injects into the total quotient module. Thus the equality already holds over $L$. This uses no assertion that $L$ is normal or factorial. Specializing the integral equality gives every free coordinate of the true $c_{\mathfrak a,A_Q}$ in
\[
                   I_t(M_R)=\mathrm{Fitt}^0_R H^2(C_R).             \tag{4}
\]
It applies even on components at which the specialized matrix loses rank.

## The strict rank and the local functional

At the rightmost term taking cokernels gives
\[
 H^2(C_R)\otimes_R\mathbf Z_p=H^2(\mathcal O_K[1/p\mathfrak f],T). \tag{5}
\]
Poitou–Tate duality identifies the dual of the kernel of global-to-local $H^1(D)$ at all $w\in S$ with the corresponding localization kernel on this base $H^2(T)$. In particular the dual **injects** into base $H^2$. The group defining $r$ already imposes zero at both study places. At finite places outside $p$, imposing zero on the usual Kummer image costs no divisible corank. In particular at good places the unramified discrete line has $D/(\mathrm{Fr}_w-1)D=0$ since its characteristic-zero Frobenius eigenvalue is not one. This includes residual scalar-one auxiliaries. At old bad primes the nontrivial residual inertia is unchanged. Hence the all-zero kernel has corank at least $r$. The injection bounds the rank of the finitely generated base $H^2$ below by $r$. Choose a quotient of the latter onto $\mathbf Z_p^r$. Composing with (5) gives an $R$-linear surjection $H^2(C_R)\twoheadrightarrow\mathbf Z_p^r$ with trivial $P$ action on the target, so (4) lies in $\mathrm{Fitt}^0_R(\mathbf Z_p^r)=I^r$. No scalar-auxiliary local $H^2$ was dropped from an integral equality. The argument uses $r$, not the usual $s$.

At $v$, both $H^0(K_v,\bar T)$ and $H^0(K_v,\bar T^*(1))$ vanish: the connected line has nontrivial inertia and the étale Frobenius is non-anomalous by full rational two-torsion and Hasse for $E_d$. Local duality and the Euler characteristic give a rank-one free $R[-1]$ model for $R\Gamma(K_v,T\otimes R)$ by the same residual minimal-complex argument. Hence chain localization on (3) is represented by a row on the degree-one free module. The map $p\exp^*$ on the resulting local $H^1$ takes values in $\prod_{w\mid v}\mathcal O_{A_{Q,w}}\omega_d$, as in #53 R17: the formal logarithm of the dual connected line has lattice $p\mathcal O_{A_{Q,w}}$, and unramified trace duality gives the indicated integrality. The semilocal target is $R$-free by the unramified integral normal basis and induction. Composing the actual chain row and the integral local map puts the physical semilocal class in $I^r$ times that target. Arbitrary functionals on submodules of free modules have not been extended.

## Identifying the raw resolvent

Apply #53 R17's paragraph “Which integral central section is read,” including its Flach Proposition 4.1 and Lemma 4.4 computation. Removing the opposite study prime from the full $p$-ray norm gives $1-\mathrm{Fr}_{\bar v}^{-1}$ on the untwisted inputs. Its twisted image is
\[
        1-\xi(\mathrm{Fr}_{\bar v}^{-1})[\mathrm{Fr}_{\bar v}^{-1}].
\]
This is a unit by the non-anomalous unramified value at $\bar v$. This operation compares the $p$-imprimitive JLK class with the primitive one-sided Coleman sequence; no auxiliary conductor prime is removed. For each full old-and-new mark $S'$ that sequence is evaluated at $\eta_n+[\pi^{-n}]S'$. Flach and the complete first formal-layer trace give $\pi\exp^*(c_{S'})=(\pi-\varphi^{-1})f(0)\omega$, with $\pi/p$ a unit and $\pi-\varphi^{-1}$ an integral automorphism of unramified coefficients. The smoothing transfer for the entire old signed Jacobi divisor has augmentation $5-\chi_d(5)\alpha$. These maps commute with $P$. The raw sum retains every old mark and the whole kernel of $(u_1,u_2)\mapsto(u_1/u_2)_P$. Its map $b\mapsto\sum_{h\in P}\iota(hb)[h]^{-1}$ is $R$-linear. This proves the preliminary bound with the strict exponent $r$ for the raw resolvent before the **last two** ordinary study Euler operators, which differ from the preceding opposite-study norm operator. The earlier non-scalar condition was used in the BSS global Fitting argument, now replaced.

## The extra ordinary localization recovers the full usual rank

Let $s=2+\delta$ be the usual single-axis Selmer corank above. We now obtain (1) and the first inclusion in (2) with their asserted exponent $s$. This comes from appending the actual chain localization; the global $H^2$ rank estimate just proved only used the strict $r$.

Retain the free model (3). Choose a free degree-one basis of $R\Gamma(K_v,T\otimes R)\simeq R[-1]$ and represent localization by a row $\ell$ on $R^{t+1}$. Append $\ell$ to $M_R$ to form the square matrix $N_R$. The cofactor identity gives $\ell(c_{\mathfrak a,A_Q})=\pm u_R\det N_R$. The subsequent integral $R$-linear map $p\exp^*$ to the free semilocal lattice is multiplication in suitable bases by one element of $R$. No inverse to that multiplier is needed. The later invertible semilocal and full marked-resolvent maps of the preceding section are $R$-linear. Thus the actual $W_{d,a}$ belongs to $(\det N_R)O[P]$.

The localization morphism and both perfect cochain complexes commute with the augmentation $R\to\mathbf Z_p$. The chosen local free basis specializes to a local basis. Over $\mathbf Q_p$ the kernel of $N_{\mathbf Z_p}$ is precisely the global $H^1$ of $T\otimes\mathbf Q_p$ with localization zero at $v$. At $v$ that CM line is étale and its rational Kummer subspace is zero. At $\bar v$ it is connected and its rational Kummer subspace is all of $H^1$: ordinary decomposition gives local tangent dimension one there, and local duality and the Euler characteristic give total dimension one. At each finite $w\in S$ outside $p$, both the rational Tate line and its Tate dual have no invariants (at good places use the weight-one Frobenius eigenvalues, at the bad primes the old inertia character). Thus the whole rational local $H^1$ there is zero by the Euler characteristic. Outside $S$ one has the usual unramified condition. Consequently this kernel is the ordinary rational Selmer group of the conjugate CM line, of dimension $s$ by the same conjugate-axis descent as for $D$. In particular it already accounts for the single local Kummer dimension lost when both study places were made strict.

Since $N_{\mathbf Z_p}$ is square, its cokernel has $\mathbf Z_p$-rank $s$. Right exactness gives $(\mathrm{coker}\,N_R)_P=\mathrm{coker}\,N_{\mathbf Z_p}$ and therefore an $R$-linear quotient $\mathrm{coker}\,N_R\twoheadrightarrow\mathbf Z_p^s$ with trivial action on the target. It follows that $(\det N_R)=\mathrm{Fitt}^0_R(\mathrm{coker}\,N_R)\subset I^s$, which proves the asserted strengthening. In particular usual primary infinitude forces the raw $W$ and $H^2$ to lie in $I^4$ and unconditional rational rank two already puts both in $I^2$. The complementary duality calculation below also keeps all finite elementary factors.

## All finite elementary divisors of the usual group

The same augmented matrix retains the finite elementary divisors as well. Write
\[
 X=\mathrm{Sel}_{p^\infty}(E_d/\mathbf Q)^\vee
      \simeq\mathbf Z_p^s\oplus\bigoplus_j\mathbf Z/p^{t_j}.
\]
The finite elementary factors are those of the Pontryagin dual of the original primary Sha. Indeed the global Kummer sequence has quotient by the Sha dual a free $\mathbf Z_p$-module of rank two and splits as a sequence of $\mathbf Z_p$-modules. We claim the inclusions for the raw $W_{d,a}$ and, when applicable, $H_{Q,a}^2$ in fact take values in the ideal
\[
                       I^s\prod_j(I,p^{t_j})O[P].                    \tag{3a}
\]

To see this integrally let $C_v(T)=\mathrm{Cone}(R\Gamma(\mathcal O_K[1/S],T)\to R\Gamma(K_v,T))[-1]$, where $\mathcal O_K[1/S]$ denotes the open scheme with the finite places of $S$ removed. Then $Y=H^2(C_v(T))=\mathrm{coker}\,N_{\mathbf Z_p}$. The complementary cone for $D$ imposes zero at the other places in $S$:
\[
 C_{\ne v}(D)=\mathrm{Cone}\!\left(R\Gamma(\mathcal O_K[1/S],D)
                 \longrightarrow\bigoplus_{w\in S,\ w\ne v} R\Gamma(K_w,D)\right)[-1].
\]
Use the modified Tate local complexes at infinite places in Poitou–Tate; for $K$ imaginary and $p$ odd they give no terms here. The complementary full and zero localization conditions in global Poitou–Tate and local Tate duality, as in [Nekovář, *Selmer complexes*, Theorems 5.4.5 and 6.3.4](https://www.numdam.org/item/AST_2006__310__R1_0.pdf), give $Y^\vee=H^1(C_{\ne v}(D))$. Equivalently apply the global compact-support triangle followed by the local dualities at the places outside $v$. The relevant exact sequence is
\[
 H^0(K,S,D)\longrightarrow\bigoplus_{w\ne v}H^0(K_w,D)
 \longrightarrow Y^\vee\longrightarrow H^1(K,S,D)
 \longrightarrow\bigoplus_{w\ne v}H^1(K_w,D),
\]
where each sum is over $S$. In particular $Y^\vee$ surjects onto the displayed global localization kernel. Any residual scalar-one local $H^0$ terms enter its kernel and do not obstruct this surjection.

That localization kernel is the **integral usual** Selmer group on the $\xi$-line. At $v$ the dual étale Tate line $T$ has $H^1(K_v,T)\simeq\mathbf Z_p$ by the two residual-invariant vanishings and local Euler characteristic. Local Tate duality therefore gives $H^1(K_v,D)\simeq\mathbf Q_p/\mathbf Z_p$. The Kummer image on the connected $D$-line has corank one and is divisible, so it is the whole group. At $\bar v$ the $\xi$-line is étale and its usual Kummer image is zero: the formal points lie on the other CM factor and the reduction group is finite (indeed prime to $p$). At each finite $w\nmid p$, the compact local point group is an extension of a pro-residue-characteristic group by a finite group and its tensor with $\mathbf Q_p/\mathbf Z_p$ is zero. Outside $S$ an unramified class of $D$ has zero localization since $D/(\mathrm{Fr}_w-1)D=0$. This proves the identification with every actual usual local condition retained. For odd $p$, restriction and corestriction identify $\mathrm{Sel}_{p^\infty}(E_d/\mathbf Q)$ integrally with the plus part over $K$ ($2$ is a unit). The two integral CM idempotents at $p$ are exchanged by complex conjugation, so projection from the plus part onto either line is an isomorphism: its inverse sends $x$ to $x+cx$. Thus the dual of this kernel is precisely $X$, yielding an injection $X\hookrightarrow Y$ over $\mathbf Z_p$.

By the rational calculation above $X,Y$ have equal free rank $s$. The injection restricts to $X_{\mathrm{tors}}\hookrightarrow Y_{\mathrm{tors}}$. Dualizing these two finite abelian $p$-groups and choosing their abstract self-dualities gives a surjection $Y_{\mathrm{tors}}\twoheadrightarrow X_{\mathrm{tors}}$. With a choice of free bases and splittings there is consequently a $\mathbf Z_p$-linear surjection $Y\twoheadrightarrow X$. This surjection is noncanonical and is made only at the base where the $P$ actions are trivial; no analogous conclusion about arbitrary equivariant embeddings is needed. Composition with $(\mathrm{coker}\,N_R)\twoheadrightarrow Y$ and multiplicativity of zeroth Fitting ideals on direct sums gives
\[
 (\det N_R)\subset \mathrm{Fitt}^0_R(X_{\mathrm{triv}})
      = I^s\prod_j(I,p^{t_j}).
\]
The same integral localization and full raw-resolvent maps therefore prove (3a), and R18(11) multiplies by the integral reference for $H^2$. All conclusions about the original rank and infinitude follow without assuming any of these finite elementary divisors vanish.

## Consequence for the original eight-term word

R18(11) was proved on the entire angular group and gives
\[
        Q^{-1}W_{219,a}W_{3,a}^{\#}
             =c\varepsilon_Q[t_0]^{-1}H_{Q,a}^2 .
\]
The constant $c$ is fixed, nonzero and rational, hence a unit outside finitely many study primes. The remaining right multipliers are units and $W_{3,a}$ is integral. Multiplication by $W_3$ proves the group-ring inclusion in (2) even if its reference augmentation is a nonunit. If the usual primary group is infinite, $s\ge4$. Write $h_j=\sum_k\binom{k}{j}[T^k]H_{Q,a}$ for $j=1,2$, using the representatives $0\le k<p^a$. In $O[C_{p^a}]/(p^a,(T-1)^4)$ the relation $T^{p^a}-1$ has zero linear, quadratic and cubic coefficients, since $p>3$. Since the actual augmentation of $H$ is zero, its square has quadratic coefficient $h_1^2$ and cubic coefficient $2h_1h_2$. Consequently $h_1^2\equiv 2h_1h_2\equiv0\bmod p^a$. Unramifiedness yields the valuation in (2). A genuinely nonzero first residue on this enlarged family remains necessary to use the criterion for the original infinitude.

**Boundary of the conclusion.** The first moment on this enlarged auxiliary family has not been proved shallow for infinitely many study primes. In particular neither the additional usual Fitting factors nor the two displayed necessary congruences prove the main two-curve problem.
