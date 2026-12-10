# R1586 — Both signs of all tame ring class characters of 89-power order

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-prime-89-division-field-and-both-signs-of-all-its-tame-ring-class-characters.md)。以下保留全部证明正文。

# The prime 89 division field and both signs of the tame ring class characters of 89-power order

Let $E:y^2=x^3+225$, let $K=\mathbf Q(\sqrt{-3})$, and put $\ell=89$, $k_\ell=\mathcal O_K/\ell=\mathbf F_{\ell^2}$. Write $\psi$ for the CM Hecke character of this specific curve. The auxiliary prime $\ell$ has good supersingular reduction. A finite, exact calculation with the original marked theta sequence proved $\Sha(E/\mathbf Q)[89^\infty]=0$ in [the R1516 exact certificate at 89](../notes/2026-12-09-two-original-conductor-ninety-traces-at-eighty-nine-and-the-vanishing-usual-primary-group.md), [Actions run 48277818655](https://github.com/Rogerhu12/math-research-public/actions/runs/48277818655). We use it as information about this one fixed auxiliary prime. The rational primes $q$ in the following assertion vary.

There are Chebotarev sets $\mathcal Q_+$ and $\mathcal Q_-$ with the following properties. Write $\epsilon=+1$ for the first and $\epsilon=-1$ for the second. The primes $q$ lie in $\epsilon\bmod 6\ell$. In every fixed invertible progression contained therein their relative densities are
$$
     d_+=\frac{(\ell-1)^2}{\ell^3},\qquad
     d_-=\frac{\ell-1}{\ell}.                                      \tag{1}
$$
For every $q$ in the indicated set, **all** nontrivial characters $\theta$ of $\ell$-power order of the ring class group of conductor $q$ satisfy
$$
 \operatorname{ord}_{s=1}L(\psi\theta,s)=
       \begin{cases}0,&q\in\mathcal Q_+,\\1,&q\in\mathcal Q_-.\end{cases}       \tag{2}
$$
In particular both a character and its inverse occur. If $90\mid L$ and $\ell\mid(q-\epsilon)/(q-\epsilon,L)$, it follows for the original numerator ideals that
$$
                        v_q J_m(L)=0\qquad(m\ge1).                    \tag{3}
$$
Here and below for their ordinary and supersingular comparisons $q$ is taken outside the fixed exceptional set in the corresponding transfers. Formula (2) applies before introducing any stride or Hankel matrix.

## The old Selmer module and the two local places used by the descent

Let $V=E[\ell]$, a one-dimensional $k_\ell$-space over $K$. The two independent rational points and the proven rank of $E(\mathbf Q)$ give $\operatorname{rank} E(\mathbf Q)=2$. Over $K$, restriction and conjugation decompose odd-primary Mordell–Weil and Selmer modules into the original and the quadratic twist by $K$. The $(-1)$-eigenspace is isogenous to the $(+1)$-eigenspace by the CM endomorphism $[\sqrt{-3}]$, of degree three. These assertions also follow from the maps $1\pm c$ and $[\sqrt{-3}]$, whose denominators divide $6$. Thus $\Sha(E/K)[\ell^\infty]=0$ and
$$
      S=\operatorname{Sel}_{\ell}(E/K)=E(K)/\ell
        =k_\ell P_1\oplus k_\ell P_2.                              \tag{4}
$$
Take $P_1,P_2$ from a saturated basis of the rational Mordell–Weil group modulo torsion. Here $V^{G_{K}}=0$. Indeed the local CM group at the inert prime $\ell$ is the height-two Lubin–Tate formal group over the unramified quadratic extension, up to an unramified twist. Tame inertia on $V$ has image $k_\ell^\times$ (equivalently the level-two fundamental character for a supersingular curve with this CM). In particular $V^{G_{K_\ell}}=0$ as well.

We will need a nonzero *residual* localization of the rational group at $\ell$. There is a short exact check for this curve. Put $P=(-6,3)$ and $Q=(6,21)$. Then $2P=(336,-6159)$, and the slope from $P$ to $2P$ is $-1027/57$. Hence
$$
                 x(3P)-6=-\frac{89\cdot415}{3249}.
$$
Modulo $89$ the slope is $3/2$ and $3P=(6,-21)$. The slope in the addition $3P+Q$ thus has valuation $-1$, since the difference of ordinates is a unit. The resulting point has abscissa of valuation $-2$ and ordinate of valuation $-3$, so its formal parameter has valuation exactly one. The order of $E(\mathbf F_{89})$ is $90$ by supersingularity. An $89$-division in $E(\mathbf Q_{89})$ of this point would already lie in the formal group, by reduction, and there multiplication by $89$ sends the first neighborhood into the second. This is impossible. The same formal valuation argument works over $K_\ell$: its reduction group has order $(89+1)^2$, prime to $89$. The inclusion $E(\mathbf Q_{89})/89\to E(K_\ell)/89$ is injective also by restriction and trace. With a compatible formal logarithm basis the image of $E(\mathbf Q)/\ell$ in $E(K_\ell)/\ell$ is the $\mathbf F_\ell$-line of rational logarithms. It is described on the rational basis in (4) by a fixed nonzero row $w=(w_1,w_2)\in\mathbf F_\ell^2$, up to a common unit.

Let $q$ be as in (1), let $a\ge1$ with $\ell^a\mid(q-\epsilon)$, and take the cyclic ring class subextension $D/K$ of degree $\ell^a$ of conductor $q$. Indeed class number one identifies the ring class group with the quotient of $(\mathcal O_K/q)^\times/(\mathbf Z/q)^\times$ by the image of the global units, of order three. Thus its order is $(q-\epsilon)/3$ and it is cyclic. All its $\ell$-power characters satisfy the original sixfold mask. The extension $D/K$ is anticyclotomic, ramified only above $q$ and totally ramified there (both projected inertia groups at split $q$ surject). It splits completely at the primes above $2,3,5,\ell$. Each of those four primes of $K$ is fixed by complex conjugation. Its unramified Frobenius in the cyclic group then equals its inverse, hence is trivial by odd order.

Let $A_D$ be the faithful cyclic twist of $E$ over $K$ in Mazur and Rubin, with endomorphisms by $\mathbf Z[\zeta_{\ell^a}]$; take $\varpi=1-\zeta_{\ell^a}$. Concretely it is the kernel of the relative trace on the Weil restriction from $D$ at the highest step of degree $\ell$. The CM action by $\mathcal O_K$ commutes with the cyclotomic endomorphisms. Its $\ell$-adic coefficient ring $\mathcal O_{K,\ell}[\zeta_{\ell^a}]$ is a DVR, with uniformizer $\varpi$ and residue $k_\ell$. The Galois identification $A_D[\varpi]\simeq E[\ell]$ respects the CM action. Over a splitting field of coefficients its rational Tate module consists of the characters $\psi_\ell\theta$ and their CM and cyclotomic conjugates for all faithful characters $\theta$ of $D/K$; this follows from the augmentation representation at the highest step. These facts, including the integral identification and the twisted Kummer condition, are [Mazur–Rubin, Theorem 3.4, Proposition 4.1, Definition 4.3 and Proposition 5.2](https://annals.math.princeton.edu/wp-content/uploads/annals-v166-n2-p08.pdf).

View the $\varpi$-Selmer group of $A_D$ as a subgroup $S_D$ in $H^1(K,V)$. Away from $q$ its local conditions equal the original ones in (4). At $2,3,5,\ell$ this follows from splitting. At other good primes away from $\ell$ the extension is unramified and the norm is onto for an unramified extension with good reduction (on the reduction this is finite-field Lang surjectivity, and on the formal group multiplication by the relative degree is a unit). At $q$, on each prime $v\mid q$, the two local Kummer spaces have zero intersection. In the norm description of Proposition 5.2 an element of $E(K_v)$ in the norm from the last degree-$\ell$ step must reduce to an $\ell$-multiple in the original reduction group, since the extension is totally ramified. It is then an $\ell$-multiple already in $E(K_v)$ by Hensel lifting. This applies at every degree $\ell^a$.

Suppose the original localization from $S$ onto the sum of its finite local spaces at $v\mid q$ is surjective. In the full relaxed Selmer group, with the conditions at $q$ removed, global reciprocity says that its localization is orthogonal to that whole sum. The original local Kummer images are self-annihilators for their Weil–Tate pairings, and therefore the relaxed localization is contained in the same sum. Consequently
$$
              S_D=\ker\Big(S\longrightarrow
                 \bigoplus_{v\mid q} E(K_v)/\ell\Big).               \tag{5}
$$
One inclusion uses zero intersection at $q$; the converse uses the common conditions outside $q$. This argument only needs the original polarization for the self-annihilator assertion.

## The full division field and the Frobenius rows

Let
$$
     N=K\big(E[\ell],\,\ell^{-1}P_1,\,\ell^{-1}P_2\big).
$$
All divisions here are taken in a common algebraic closure. This field and its Galois group are fixed as $q,a$ and the stride vary. It is Galois over $\mathbf Q$ since the marked basis points are rational. Over $K$ the linear image on $V$ is $k_\ell^\times$ by the local computation at $\ell$. The group $U=\operatorname{Gal}(N/K(E[\ell]))$ embeds by the two Kummer translations in $k_\ell^2$. It is additive and stable under the common scalar group $k_\ell^\times$; thus it is a $k_\ell$-subspace. A proper such subspace would annihilate a nonzero $k_\ell$-linear combination of the two Kummer classes upon restriction to $K(E[\ell])$. Restriction is injective, since the degree $\ell^2-1$ is prime to $\ell$. This contradicts (4), so $U=k_\ell^2$.

The full linear image over $\mathbf Q$ is the normalizer $k_\ell^\times\rtimes\langle c\rangle$, with $c$ acting on scalars by their $\ell$-th powers. In a suitable basis on $V$, $c$ is Frobenius on $k_\ell$ by Hilbert 90. Its coset acts by maps $z\mapsto b z^\ell$. In the full affine image, all translations over every linear element occur since $U$ is full. Its abelianization kills the translations (conjugation by the scalar $-1$), and on the scalar part it kills precisely $(k_\ell^\times)^{\ell-1}$. Its order is therefore $2(\ell-1)$. By the Weil pairing and the quadratic quotient of the normalizer, the maximal abelian subfield of $N/\mathbf Q$ is exactly $K(\mu_\ell)$. Consequently in any fixed invertible arithmetic progression specified in (1) the distributions below are unchanged. More explicitly, the compositum with the fixed cyclotomic field is the fiber product of Galois groups over the common subfield; the indicated residue fixes both restrictions to $K(\mu_\ell)$ and Chebotarev gives uniform counting within that fiber. This also permits an arbitrary fixed refinement within the original old ray.

For split $q$, impose trivial linear Frobenius at either prime over $q$. Given $q\equiv1\bmod6\ell$, the linear Frobenius belongs to the norm-one subgroup of $k_\ell^\times$ with $\ell+1$ elements; exactly one is trivial. Let $(v_1,v_2)$ be the joint translation at one marked prime. It is uniform in $k_\ell^2$. The other prime has the row $(v_1^\ell,v_2^\ell)$ up to one common scalar: conjugation exchanges the primes, acts semilinearly on $V$ and fixes the two rational source points. For trivial linear action the two unramified local Kummer maps are read by evaluating their cocycles on Frobenius. Their targets are one copy of $k_\ell$ each, since reduction modulo $\ell$ and unramified Kummer coincide at these good primes. The resulting $2$ by $2$ matrix is invertible precisely when $v_1,v_2$ form an $\mathbf F_\ell$-basis of $k_\ell$. The fraction is $(1-\ell^{-2})(1-\ell^{-1})$. With the preceding linear factor this gives $d_+$. Equation (5) then yields $S_D=0$.

For inert $q\equiv-1\bmod6\ell$ the rational linear Frobenius $s:z\mapsto b z^\ell$ has square $1$: on $V$ its determinant is $q\equiv-1\bmod\ell$, so $N(b)=1$. Equivalently the good supersingular Frobenius satisfies $\operatorname{Fr}_q^2=[-q]$. Conditional on $s$, let $(v_1,v_2)$ be uniform in $k_\ell^2$. The translations of the squared Frobenius at the unique $K$-prime are $((1+s)v_1,(1+s)v_2)$. Since $\ell$ is odd, $1+s$ surjects onto the $\mathbf F_\ell$-line fixed by $s$, and its two outputs are independent uniform elements there. After choosing any generator for this line write the row $(h_1,h_2)\in\mathbf F_\ell^2$. Choose all $q$ for which
$$
                         h_1w_2-h_2w_1\ne0.                          \tag{6}
$$
This condition is invariant under changing the generator and under Frobenius conjugation. It occurs for $(\ell^2-\ell)/\ell^2=d_-$ of the entire fiber. The $q$-localization of (4) then surjects onto one $k_\ell$-line and (5) is its $k_\ell$-linear kernel. Condition (6) says precisely that the localization of this kernel at **$\ell$** is injective, since the local row there is $w$. In particular the strict residual Selmer group of $A_D$, with zero localization at $\ell$, vanishes. The identification of the two actual finite local conditions there is given by the same $\varpi$-Kummer comparison: $D/K$ splits completely at $\ell$, so there is no ramified local translation or Frobenius correction. The zero class in $H^1(K_\ell,V)$ is intrinsic under the identification.

## Rational specialization and the two analytic signs

The vanishing statements for $A_D[\varpi]$ transfer to the usual discrete $\varpi^\infty$-Selmer group and to its strict counterpart. Indeed $A_D(K)[\varpi]=A_D(K_\ell)[\varpi]=0$ since both are contained in $V^{G_{K_\ell}}=0$. The global map in degree one from $A_D[\varpi]$ to the subgroup killed by $\varpi$ for $A_D[\varpi^\infty]$ is then an isomorphism; at $\ell$ it is injective as well. For the finite local conditions at every place the usual Kummer sequence gives the exact Selmer comparison, equivalently the local image of the finite Kummer group surjects onto the killed subgroup of $A_D(K_v)\otimes\mathbf Q_\ell/\mathbf Z_\ell$ with the corresponding coefficient lattice. Thus $S_D=0$ in the split case implies vanishing of the discrete group, and in the inert case the strict discrete group has trivial subgroup killed by $\varpi$ and hence is zero. One may also use the inclusion of the strict killed subgroup into the full killed subgroup via the global finite Selmer comparison and apply the local injectivity at $\ell$.

After inverting $\ell$ and extending the coefficient field, this gives respectively zero finite Selmer and zero strict Selmer for every faithful $\psi_\ell\theta$-component over $K$. The use of eigenspaces here takes place in characteristic zero. Local finite conditions commute with direct sums and coefficient extension. For the associated weight-two CM newform $f_\theta=\mathrm{AI}_{K/\mathbf Q}(\psi\theta)$ the same vanishing holds over $\mathbf Q$, by Shapiro (or restriction, since the restriction contains just the two conjugate characters). It is a primitive weight-two form of trivial nebentypus: anticyclotomic ring class characters factor through the torus modulo rational ideles, and the untwisted form is the one of $E$. It has good nonordinary reduction at $\ell$, with $a_\ell=0$, since $\ell$ is inert, the original conductor is prime to $\ell$ and the new character is ramified only at $q$.

For split $q$, [Burungale–Tian, Annals of Mathematics 203, Theorem 3.1](https://annals.math.princeton.edu/2026/203-1/p01) applies to this individual CM newform. Zero rational finite Selmer implies $L(f_\theta,1)\ne0$, proving the positive part of (2).

For inert $q$ the toric character of the unramified quadratic extension $K_q/\mathbf Q_q$ has conductor one, is trivial on $\mathbf Q_q^\times$, and takes value one on a trace-zero unit (the latter has projective class of order two). The local sign of the self-dual twisted Hecke character changes by $-1$ there as in the [negative tame transfer](../notes/2026-12-10-the-negative-tame-elliptic-unit-line-and-prime-exclusion-in-every-original-hankel-size.md). Concretely the finite-field Gauss sum for a nontrivial multiplicative character trivial on $\mathbf F_q^\times$ is $q$ times its value at a nonzero trace-zero element, by summing the nonzero trace fibers. Multiplying its normalized value $1$ by the original unitary $\psi_q$ at the uniformizer $q$, namely $-1$ since $\operatorname{Fr}_q^2=[-q]$, gives $-1$ relative to the untwisted sign. The character has trivial unramified components at the old bad primes and contributes no archimedean twist. Other good, unramified components do not alter the global sign (the different of $K$ is supported above $3$). The original sign is $+1$. Thus $L(f_\theta,1)=0$.

Let $V_\theta$ denote the self-dual-up-to-$(1)$ two-dimensional weight-two $\ell$-adic representation in the Tate module normalization. Its strict finite Selmer group over $\mathbf Q$ is zero by the preceding paragraph on descent. At every finite $v\ne\ell$, the characteristic-zero local complex is acyclic: $H^0$ vanishes both for the representation and its Tate dual since the corresponding abelian variety has finite $\ell$-power torsion over the local field, and the local Euler characteristic gives $H^1=0$. Also $H^2(\mathbf Q_\ell,V_\theta)=0$. Thus the kernel of localization at $\ell$ in the global $H^1$ unramified outside the bad primes and $\ell$ equals the strict group, for both dual representations. Poitou–Tate gives $H^2=0$ globally. The global Euler characteristic of the odd two-dimensional representation gives dimension one for this global $H^1$ over the coefficient field. Its localization is injective.

Now apply the characteristic-zero cyclotomic main conjecture for CM newforms [Burungale–Tian, Theorem 2.6 and the specialization in the proof of Theorem 3.1](https://annals.math.princeton.edu/2026/203-1/p01). The vanishing of $H^2$ at the specialization makes the localized Iwasawa $H^2$ zero by base change and Nakayama; the characteristic ideal equality makes Kato's class generate the free rank-one localized $H^1$, up to a unit. Specialization gives a nonzero Beilinson–Kato class $z_{f_\theta}$ in the actual global line, for a Betti normalization with nonzero positive component. Its localization is nonzero by the injectivity just proved. Kato's explicit reciprocity puts this localization in $H^1_f$ since $L(f_\theta,1)=0$. Finally [Burungale–Kobayashi–Ota, JIMJ 23 (2024), Appendix B, Theorem B.3](https://www.cambridge.org/core/journals/journal-of-the-institute-of-mathematics-of-jussieu/article/7F847A218FE1F6DBB390CC0279089C34) applies to a weight-two newform with good nonordinary reduction at $\ell$, including nonrational coefficient fields. The logarithm on this finite local line is an isomorphism. The theorem expresses its value on the localized Kato class as a nonzero multiple of a point logarithm squared, and identifies nontorsion of that point with a simple complex zero. This proves the negative part of (2). The use of this theorem is at the fixed **good** prime 89. At no point is a Perrin-Riou comparison at the varying bad prime $q$ required.

## Keeping the actual stride at the negative tame comparison

The [original negative tame comparison](../notes/2026-12-10-the-negative-tame-elliptic-unit-line-and-prime-exclusion-in-every-original-hankel-size.md) used an additional multiplier $c_0=90\cdot89^{t_0}$ in its positive-weight witnesses. We remove this multiplier here. This matters, for example, when $(q+1)/(q+1,L)=89$.

More generally let $r=q+1$, $90\mid L$ and let $0<i<r$ satisfy $(L,r)\mid i$. Choose a sufficiently large split ordinary auxiliary prime $s>r$ with $s\equiv7\bmod36$ and $s\equiv-1\bmod d$ at every prime $d\ge5$ dividing $r$. Dirichlet's theorem and CRT permit these simultaneous choices; the size may depend on $q$. At $s$ consider the physical **reference** $V$ for $E_{5625}$ on its trivial tame branch. Its ordinary unit-restricted Mellin germ has nonzero value at zero. Indeed the primitive rank-zero central value is nonzero, and both unramified factors in the split ordinary comparison at zero are nonzero, since the relevant ordinary roots (or conjugate Frobenius roots) have complex absolute value $\sqrt s$ and cannot be $1$. The fixed period and old-vector scalars are nonzero. Equivalently use the original physical mass at the split origin. For positive $n\equiv0\bmod(s-1)$ the normalized raw derivative $\Omega_s^n h_n(V)$ differs from this unit Mellin value at $(1+s)^n-1$ by a term of valuation at least $n-O_s(1)$, by the full inner-ball estimate in the [ordinary comparison](../notes/2026-12-10-the-split-prime-support-of-the-original-hankel-ideals-from-tame-central-values.md). Continuity at its nonzero origin gives an integer $t\ge0$ such that
$
                       h_n(V)\ne0\qquad
             \big((s-1)s^t\mid n,\ n\ \text{sufficiently large}\big).
$
The scale $\Omega_s^n$ never vanishes. This uses only the rank-zero section at $s$ and imposes no auxiliary assumption on the primary group of the target. Put $M=(s-1)s^t$, $L'=\operatorname{lcm}(M,L)$. The choices above give $(M,r)\mid6$ and hence $(L',r)=(L,r)$. Also $q$ cannot divide $M$ if $q\mid s-1$ is avoided: include $s\equiv-1\bmod q$ as one further CRT condition (with $q\ne2,3$). Thus $L'/L$ is a $q$-unit, as is $r/(L',r)$.

For the nonzero $q$-adic angular coordinates $D_{i,U},D_{i,V}$ used in the reciprocity argument, there is a separate direct witness. At every sufficiently deep even conductor the underlying twists of both physical characters have positive sign and nonzero primitive central value by [the higher wild layers, uniformly in the tame character](../notes/2026-12-10-the-third-wild-layer-and-all-deeper-positive-layers-uniformly-in-the-tame-character.md). In the indicated even conductors the local sign is positive independently of this six-divisible tame exponent. Yang's full local orbit and global square in the cited negative comparison then give nonzero Fourier evaluations of the actual sections; those evaluations factor through $\Pi_i W=D_{i,W}(\rho(\gamma)-1)e_i$ in the same integral frame. In particular neither scalar series is identically zero. This proves the nonidentity input to (4) and (5) of that comparison without any congruence restriction on weights involving 89. Its local Kato and toric-square comparison now proves $\operatorname{ord}_0 F_i\le0$ under the same simple-zero hypothesis. For the last antidiagonal argument use the subgrid $L'$ in place of $c_0L$. CRT produces arbitrarily large weights divisible by $L'$ and congruent to $i$ modulo $r$, including the finite lists of shifted row and column sums. All their reference denominators are nonzero by the ordinary auxiliary estimate. Their ratios are therefore the actual $F_i$ evaluations by positive-weight angular interpolation. The factor $(L'/L)^{-2}$ returning to the original matrix is a $q$-unit. The negative-valuation minors in all sizes transfer as before. This proves the negative angular exclusion with $(L,r)\mid i$ for **every** allowed angle, including the $\ell$-power angles in this note.

The positive [split angular transfer](../notes/2026-12-10-the-split-prime-support-of-the-original-hankel-ideals-from-tame-central-values.md) and negative [inert angular transfer](../notes/2026-12-10-the-negative-tame-elliptic-unit-line-and-prime-exclusion-in-every-original-hankel-size.md) give (3). The tame group generated by the actual stride contains an order-$\ell$ character whenever the displayed effective index is divisible by $\ell$. On the inert side it is (2) that supplies the simple-zero hypothesis of the transfer. In both cases all original projectors and the finite reference denominator in those transfers are retained.

## The exact index windows

For fixed $90\mid k$ and every fixed integer $a\ge1$ one obtains
$$
 \lim_{X\to\infty}\frac1{X\log X}
 \sum_{X<n\le2X}\ \sum_{\substack{q\in\mathcal Q_\epsilon,\ q\le X\\
       (q-\epsilon)/(q-\epsilon,kn)=\ell^a}}\log q
             =d_\epsilon\,\frac{c(k)}{v_\ell(k)+1},\qquad
 c(k)=\sum_{d\mid k}\frac{\varphi(d)}{\varphi(\operatorname{lcm}(3,d))}.
                                                                    \tag{7}
$$
Here $q$ varies in a genuinely deleted all-size prime support of $J_m(kn)$. To see the coefficient, let $e=(q-\epsilon)/(q-\epsilon,k)$. If $\ell^a\mid e$, the required $n$ have density $\varphi(\ell^a)/e$. In an interval of length $X$ the error is $O_{\ell,a}(1)$ by imposing exact gcd in one cyclic group; equivalently inclusion–exclusion at the single prime $\ell$ gives error $O(1)$ by two divisibility tests. Otherwise there is no such $n$. Expand the gcd of $q-\epsilon$ and $k$ as a sum of $\varphi(d)$ over its divisors, using (1) inside each fixed progression, followed by partial summation. For $\epsilon=-1$ the residues in these progressions are all $-1$ instead of $1$, with the same totients. Writing $b=v_\ell(k)$, the condition $\ell^a\mid e$ imposes $q\equiv\epsilon\bmod\ell^{a+b}$. At $\ell$ the replacement in the divisor sum is
$$
      \varphi(\ell^a)\sum_{j=0}^b
         \frac{\varphi(\ell^j)}{\varphi(\ell^{a+b})}=1
$$
in place of $b+1$. All other prime factors remain those of $c(k)$, proving (7). The windows for different $a$ are disjoint. This controls nonnative primes of the original ideals. The finite test at 89 and the angle exclusions by themselves do not prove that the usual primary group is finite for infinitely many distinct study primes.


## 补证：The actual dyadic Kato class of negative prime twists

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-dyadic-localization-of-negative-prime-twists-and-their-beilinson-kato-class.md)。以下保留全部证明正文。

# An exact dyadic localization and a nonzero Beilinson–Kato class for negative prime twists of the coefficient-225 curve

Let $E:y^2=x^3+225$, $P=(-6,3)$, $Q=(6,21)$ and $V=E[2]$. In the fixed joint half-division field $\mathcal M$ of $P,Q$ write Frobenius as $(a,b,g)\in V^2\rtimes S_3$. Consider primes
$$
         q\equiv-1\bmod12,\qquad
               a\ne0\quad\text{in }V/(g-1)V.                          \tag{1}
$$
Here $g$ is a transposition and the quotient has order two. The primes in (1) have relative density $1/2$ in every fixed invertible progression contained in $-1\bmod12$, or density $1/8$ among all primes. Put $D=-q$, and use the twist $E^{(D)}$ and its $2$-adic Tate module $T_D$. For each such prime, away from the fixed old bad set, localization induces an isomorphism of discrete groups
$$
       \operatorname{Sel}_{2^\infty}(E^{(D)}/\mathbf Q)
          \ \xrightarrow{\ \sim\ }\
       E^{(D)}(\mathbf Q_2)\otimes\mathbf Q_2/\mathbf Z_2
          \simeq \mathbf Q_2/\mathbf Z_2.                            \tag{2}
$$
The specialization of the Beilinson–Kato element of this twist has nonzero localization in $H^1_f(\mathbf Q_2,T_D[1/2])$. In particular its Bloch–Kato logarithm for a Néron differential is nonzero. This supplies a dyadic cohomology class for the actual quadratic genus twist, at its additive reduction prime $2$.

## The free coordinate in the dyadic Kummer image

The [complete quadratic genus calculation](../notes/2026-12-10-quadratic-genus-characters-and-the-index-two-window-of-the-original-hankel-grid.md) gives $\operatorname{Sel}_2(E)=\langle P,Q\rangle$ and $\operatorname{Gal}(\mathcal M/\mathbf Q)=V^2\rtimes S_3$, with maximal abelian subextension $\mathbf Q(\sqrt{-3})$. It also shows that for these twists the local Kummer image in $H^1(\mathbf Q_\ell,V)$ agrees with the original one away from $q$. At $q$ the original local image and its twisted counterpart are disjoint lines. When $a\ne0$ the original Selmer group maps onto the original local line, and the strict kernel is already the whole twisted Selmer group. In particular, the generator is $Q$ if the image of $b$ in the coinvariants is zero and $P+Q$ if that image is nonzero. These descriptions use cohomology classes under $E^{(D)}[2]=V$ and make no claim that the same affine points belong to $E^{(D)}(\mathbf Q)$. The stated densities follow from the joint field: in the relevant congruences all three transpositions are equidistributed and, over each, the first translation has nonzero coinvariant in exactly two of its four choices. The second translation is unrestricted.

To locate these two classes in the dyadic free coordinate, let $s=\sqrt[3]{15}\in\mathbf Q_2$ and $\alpha=-s^2$. The point $T=(\alpha,0)$ generates $E[2](\mathbf Q_2)$. The local minimal model has type IV with component group of odd order. Its nonsingular reduction has additive group $\mathbf F_2$, with $T$ reducing to the nonidentity point $(1,0)$. Write $E_1$ for the formal subgroup and $E_0$ for the inverse image of the nonsingular reduction. Then
$$
                      E_0(\mathbf Q_2)=\langle T\rangle\oplus E_1(\mathbf Q_2).
$$
The formal parameter $t=-x/y$ has values in $2\mathbf Z_2$ on $E_1$. The logarithm gives an isometry there. For instance $w=x^{-1/2}$ is related to $t$ by $t=w(1+225w^6)^{-1/2}$ on the formal disc with the sign of $w$ chosen at zero. The integral formal group in $t$ has its doubling series $[2]t=2t+O(t^3)$ since $a_1=0$. Hence if $v_2(t)\ge1$ then $v_2([2]t)=v_2(t)+1$; the formal logarithm is isometric by taking repeated doubles inside its isometry disc. Consequently the image of $R\in E_0(\mathbf Q_2)$ in the free local coordinate modulo two is nonzero exactly when the translate into the formal subgroup has parameter valuation one.

For an integral point $R=(x_R,y_R)$ reducing to $(1,0)$ and distinct from $T$, the elliptic addition formula gives
$$
 x(R-T)=\alpha+\frac{3\alpha^2}{x_R-\alpha},\qquad
 y_R^2=(x_R-\alpha)(x_R^2+\alpha x_R+\alpha^2).
$$
The second factor is odd. Hence $v_2(x_R-\alpha)=2v_2(y_R)$ and $v_2(t(R-T))=v_2(y_R)$. We compute the necessary values for $R=3P,3Q$ directly. Doubling $P$ gives $(336,-6159)$ and the slope from $P$ to $2P$ is $-1027/57\equiv1\bmod4$. Thus $x(3P)\equiv3$ and $y(3P)\equiv0\bmod4$. For $Q$ the doubling slope is $18/7$, giving $x(2Q)=-264/49\equiv0$ and $y(2Q)\equiv7\bmod8$. The slope from $Q$ to $2Q$ is therefore $1\bmod4$, giving $x(3Q)\equiv3$ and $y(3Q)\equiv2\bmod4$. Multiplication by three preserves the mod-two coordinate. It follows that
$$
     P\longmapsto0,\qquad Q\longmapsto1,\qquad P+Q\longmapsto1
                                                                   \tag{3}
$$
in the quotient of the local Kummer image by the Kummer image of the dyadic torsion.

We verify that the same quotient reads (3) after twisting. The dyadic character $\chi_D$ is trivial or unramified quadratic, since $D\equiv1\bmod4$. The twisted curve again has a minimal type IV model with odd component group (an unramified twist preserves the geometric type), and its unique nonzero rational two-torsion point reduces to the nonsingular nonidentity point. Indeed its abscissa is $D\alpha$, an odd unit, on $y^2=x^3+225D^3$. Its formal doubling series has the same valuation property. Hence the full dyadic two-primary torsion on either curve has order two. For a chosen half $S$ of $T$ over $\overline{\mathbf Q}_2$, the two Kummer cocycles of the respective rational two-torsion points differ by $\chi_D T$: under the twist, the two actions on $S$ differ at $\sigma$ by $( (-1)^{\chi_D(\sigma)}-1)\sigma S=\chi_D(\sigma)T$. The $G_{\mathbf Q_2}$-module $V$ is unramified since $\mathbf Q_2(E[2])=\mathbf Q_2(\zeta_3)$, with Frobenius a transposition $\tau$. If $\chi_D$ is nontrivial, then $T$ generates $(\tau-1)V$ and $\chi_DT$ is an unramified coboundary. The local torsion classes thus agree in $H^1(\mathbf Q_2,V)$, as do the two full Kummer images. This proves that either generator of the twisted line in (1) has nonzero image in the free dyadic quotient.

## Localization and the characteristic-zero Kato element

There is no global rational two-torsion. The mod-two Selmer group therefore identifies with the subgroup killed by two in $\operatorname{Sel}_{2^\infty}$. Its dimension is exactly one. The finite quotient of the two-primary Tate–Shafarevich group by its maximal divisible subgroup has an alternating perfect pairing, so the finite direct summand of the discrete Selmer group has an even number of cyclic factors. Its corank must be one and this finite summand is zero. Localization is thus a homomorphism between two copies of $\mathbf Q_2/\mathbf Z_2$; equation (3) says it is nonzero on the subgroup of order two. Its multiplier is a $2$-adic unit, proving (2). In particular, the strict dyadic Selmer group is zero.

Let $V_D=T_D[1/2]$, with the usual self-duality. Rationally the compact finite Selmer group maps isomorphically onto $H^1_f(\mathbf Q_2,V_D)$ by taking Tate modules in (2). At each finite $v\ne2$, $H^0(\mathbf Q_v,V_D)=H^2(\mathbf Q_v,V_D)=0$: the torsion in $E^{(D)}(\mathbf Q_v)$ has bounded $2$-part and the representation is self-dual up to Tate twist. The local Euler characteristic therefore gives $H^1(\mathbf Q_v,V_D)=0$ there. At $2$ the torsion is also finite, giving $H^2(\mathbf Q_2,V_D)=0$. The positive-degree real cohomology vanishes with rational $2$-adic coefficients.

Take the global complex unramified outside the bad places and $2$. By Poitou–Tate, the image of its global $H^1$ at $2$ annihilates the finite local line, because the global finite classes already map onto it. The finite line is its own annihilator. All the relaxed global classes are therefore finite, and $H^1$ is the one-dimensional Selmer line in (2) after rationalization. The strict kernel is zero. Poitou–Tate and the vanishing local $H^2$ now give $H^2=0$ globally as well. Allowing the finite bad primes in this computation agrees with the minimal cohomology of the Tate module used in Kato's theorem at the specialization: the bad primes here have potentially good additive reduction, no weight-one Frobenius eigenvalue equal to $1$ on inertia invariants, and zero rational local cohomology. 

Use the rational cyclotomic CM main conjecture proved in [Burungale–Tian, Theorem 2.6](https://annals.math.princeton.edu/2026/203-1/p01). Their proof of Theorem 3.1, equations (3.1)–(3.2), gives the specialization step that we need. At the weight-two specialization, vanishing of the rational global $H^2$ gives zero for the localized Iwasawa $H^2$ by base change and Nakayama. In the localized cyclotomic cohomology the characteristic-ideal equality then makes the Beilinson–Kato class of the appropriate nonzero Betti sign a generator of $H^1$. Its reduction at the specialization spans the global $H^1(\mathbf Q,V_D)$ unramified outside the fixed places for this twist. The nonzero Betti normalization specifies a basis over $\mathbf Q_2$. Its integral valuation depends on that normalization. By (2) its localization belongs to the finite line and is nonzero, which also gives the claimed nonzero Bloch–Kato logarithm.

The prime in (2) is $2$, at which this curve has additive, potentially supersingular reduction. Passing from this nonzero local Kato element to a simple complex zero would require an applicable Perrin–Riou formula at that prime. The good supersingular hypothesis in [Burungale–Skinner, Appendix A, Theorems A.1 and A.8](https://arxiv.org/pdf/2210.10730#page=51) is not satisfied. Consequently the use of analytic rank one in the [negative tame transfer for the original Hankel ideals](../notes/2026-12-10-the-negative-tame-elliptic-unit-line-and-prime-exclusion-in-every-original-hankel-size.md) remains conditional on this family.


## 补证：Both cubic characters and their joint distribution with the quadratic angle

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-two-cubic-tame-characters-and-their-prime-twist-cassels-tate-pairings.md)。以下保留全部证明正文。

# The two cubic tame characters at a split prime and a second descent for the coefficient-225 curve

Let $E:y^2=x^3+225$, $K=\mathbf Q(\zeta)$ with $\zeta=(-1+\sqrt{-3})/2$, and let $q\equiv1\bmod18$ be prime. At these primes the two order-three characters on the original split angular torus are permitted by the old sixfold symmetry. There is a Chebotarev set $\mathcal C$ of relative density $52/81$ in every fixed invertible progression contained in $1\bmod18$ such that, for **both** $j=1,2$,
$$
         E_j:y^2=x^3+225q^{2j},\qquad
       \operatorname{Sel}_{3^\infty}(E_j/\mathbf Q)=0,\qquad
                             L(E_j,1)\ne0 .                           \tag{1}
$$
In particular, for the original Hermite numerator ideals $J_m(L)$, outside the finite exceptions of the ordinary comparison,
$$
 q\in\mathcal C,\quad 90\mid L,\quad 3\mid\frac{q-1}{(q-1,L)}
       \quad\Longrightarrow\quad v_{\mathfrak q}J_m(L)=0
                              \quad(\mathfrak q\mid q,\ m\ge1).       \tag{2}
$$
The Frobenius conditions use the three fixed numbers $2,3,5$ and one central cubic character over the associated Kummer field for each of its thirteen planes. We compute the two descent pairings together, including their different multipliers at $q$.

## The two isogeny Selmer groups

For $b>0$ put $A_b:y^2=x^3+b^2$ and $T_b=(0,b)$. The rational three-isogeny $\phi:A_b\to A'_b$ with kernel $\langle T_b\rangle$ has target $A'_b:y^2=x^3-27b^2$. Its dual $\hat\phi$ has kernel $\mu_3$; full $3$-descent uses the sequence
$$
       0\longrightarrow\mathbf F_3\longrightarrow A_b[3]
                    \longrightarrow\mu_3\longrightarrow0 .           \tag{3}
$$
We use $T_b$ for the first identification and a compatible Weil-pairing identification on the quotient. In the dual isogeny descent the Kummer coordinate is $y-b$ modulo cubes: its divisor is $3[T_b]-3[O]$, its leading coefficient at $O$ is a cube, and its value at $T_b$ as a descent class is $(2b)^{-1}$, by $(y-b)(y+b)=x^3$. Reversing the common identifications inverts the descent coordinates and leaves the subspaces below unchanged. See also [van Beek–Fisher, *Computing the Cassels–Tate pairing on 3-isogeny Selmer groups*, §§1–2](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/185/4/112589/computing-the-cassels-tate-pairing-on-3-isogeny-selmer-groups-via-cubic-norm-equations).

At $b=15$ the points $(-6,3),(6,21),T_{15}$ give the classes $-12,6,(30)^{-1}$. They span
$$
               W=\langle 2,3,5\rangle\ \subset\mathbf Q^\times/
                                     \mathbf Q^{\times3}.             \tag{4}
$$
In fact the first two exponent pairs at $2,3$ are $(2,1)$ and $(1,1)$ modulo three and the third class has nonzero exponent at five. All of $W$ is represented by rational points on the original curve. At the primes $2,5$ this spans the whole local cube quotient by valuation. At $3$ its image spans both local coordinates, since $3$ is a uniformizer and $2$ is a unit which is not a cube modulo $9$.

For $b=15q^j$ the ratio $q$ is a local cube at $2,3,5$ and at the real place. At $2,5$ the cube map on units is an automorphism and at $3$ one uses $q\equiv1\bmod9$. Scaling $x,y$ by a cube root of $q^{2j}$ and by $q^j$, respectively, identifies the curves with the original curve there, preserving the Kummer coordinate modulo cubes. Hence the dual-isogeny local conditions at $2,3,5$ are still full, and the local conditions for $\phi$ are zero by isogeny local duality.

At $q$ both minimal models have split type IV if $j=1$ and split type IV* if $j=2$. The discriminant valuations are respectively four and eight, and the leading unit in the constant coefficient is a square for each model since $-3$ is a square modulo $q$. In particular both component groups have order three. Equivalently the two curves are locally isomorphic at $q$ since $-27=(\sqrt{-3})^6$. The local isogeny ratio at $q\ne3$ is the quotient of their Tamagawa numbers, as the isogenies have degree prime to $q$ and give unit multipliers on the minimal differentials. As $\mu_3(\mathbf Q_q)$ has order three, $A_b(\mathbf Q_q)/\hat\phi A'_b(\mathbf Q_q)$ therefore has order three. Its image is the line of $30q^j$ since that class is represented by $T_b$ and has valuation $j\ne0\bmod3$.

For a choice of prime above $q$ in $K$, let $u\in W^\vee$ assign to each element of $W$ its cubic residue exponent at $q$. Changing the prime negates $u$, hence preserves its kernel. The $\hat\phi$-Selmer classes lie in the span of $2,3,5,q$, by the unramified conditions at the other finite places. Quotienting by the line of $30q^j$ removes the $q$-valuation uniquely. On $W$ the condition at $q$ is now just local cubeness. Thus
$$
 \operatorname{Sel}_{\hat\phi}(A'_b)
        =\langle 30q^j\rangle\oplus\ker(u:W\to\mathbf F_3).           \tag{5}
$$
When $u\ne0$, $\operatorname{Sel}_{\phi}(A_b)=0$. Indeed its elements are cyclic cubic characters of $\mathbf Q$ locally trivial at $2,3,5$, and unramified outside those primes and $q$. By Kronecker–Weber, or class field theory over $\mathbf Q$, a possible nontrivial character has conductor $q$ and is one of its two cubic Dirichlet characters. Its values at $2,3,5$ are the cubic symbols above, up to simultaneous inversion. At least one is nontrivial. This proves the claim.

## A fixed central extension for each plane

Fix a nonzero $u$ and write $W_0=\ker u$. Select a basis of $W_0$ represented by positive products of $2,3,5$, with Kummer cocycles $A,B$ valued in $\mu_3$. Use the exponents relative to $\zeta$ and write $h(g)=1$ or $-1$ for the action on $\mu_3$. Then $A\cup B$ takes values in $\mu_3^{\otimes 2}\simeq\mathbf F_3$ with trivial action, by multiplication of the exponents. Its global class is zero. Outside $2,3,5$ it is unramified, and the unramified quotient has cohomological dimension one. At each of $2,3,5$ local duality gives $H^2(\mathbf Q_v,\mathbf F_3)=0$ since $\mu_3(\mathbf Q_v)=1$. The real group has order prime to three. Finally the locally trivial subgroup of $H^2(\mathbf Q,\mathbf F_3)$ is dual to the locally trivial subgroup of $H^1(\mathbf Q,\mu_3)$, which is zero by valuations and the fact that $-1$ is a rational cube. We can therefore fix a continuous $\mathbf F_3$-valued cochain $\Gamma$ with
$$
                             d\Gamma=A\cup B.                        \tag{6}
$$

Let $M=K(\sqrt[3]{2},\sqrt[3]{3},\sqrt[3]{5})$, whose Kummer group over $K$ is $W^\vee$. The three classes are independent over $K$ by valuations, including the ramification index two at $3$. With $v_g\in W^\vee$ the vector of Kummer exponents, the map $g\mapsto(v_g,\Gamma(g),h(g))$ is a homomorphism into the group
$$
 (v,t,h)(v',t',h')=
     (v+hv',\,t+t'-A(v)B(hv'),\,hh').                               \tag{7}
$$
Here $A,B$ in the evaluations also denote the corresponding two characters of $W^\vee$. The minus sign gives the convention in (6). The image projects onto $W^\vee\rtimes\{\pm1\}$. In lifts of translations the central commutator is the alternating form $-A\wedge B$, nonzero because $A,B$ are independent. Thus the image contains the full order-three center over $M$, and has order $162$. Write $\widetilde M_{W_0}$ for the field. Its abelianization is exactly the order-two quotient with field $K$: the center lies in the derived group and complex conjugation acts as $-1$ on the translations modulo that center.

The cochain may be normalized unramified outside $2,3,5$. Over a further ramified prime $\ell$, inertia in (7) has image in the central $\mathbf F_3$. The tame inertia relation forces $\ell\equiv1\bmod3$. An appropriate power of a cubic Dirichlet character of conductor $\ell$ cancels that inertia; adding the sum of these characters to $\Gamma$ preserves (6). This normalization is available for each of the thirteen planes separately; only the plane determined by the actual $q$ enters its test.

At a prime with nonzero translation $u$ and $W_0=\ker u$, the restrictions of $A,B$ to $G_{\mathbf Q_q}$ are zero cocycles, since $\mu_3\subset\mathbf Q_q$ and their elements are cubes there. Hence $\Gamma$ restricts to an unramified character there. Write
$$                            t_q=\Gamma(\operatorname{Fr}_q)
                                      \quad\text{in }\mathbf F_3.     \tag{8}
$$
This is conjugacy invariant on the marked pair of translations $\{u,-u\}$: $u$ belongs to the radical of the commutator in (7), and conjugation by a lift of complex conjugation sends $(u,t,1)$ to $(-u,t,1)$. In particular nonvanishing in (8) is independent of the prime above $q$.

## Comparing the two actual three-descent pairings

We give the cochain comparison for the single prime, to specify which curve and which local term are measured. Its only general inputs are the descent pairing and its kernel. We use [Morgan–Smith, *Field change for the Cassels–Tate pairing*, Theorem 2.1 and Definition 2.2](https://doi.org/10.1007/s40993-024-00545-2), or the three-isogeny form of [van Beek–Fisher, §1](https://arxiv.org/pdf/1711.02432). It is related to the variation formula in [Koymans–Smith, Proposition 4.1](https://arxiv.org/pdf/2405.09311#page=30); the single-prime comparison used here follows below.

Write $\delta=\sqrt{-3}$ and $\zeta=(-1+\delta)/2$. Choose $\beta_b^3=-4b^2$ and put $R_b=(\beta_b,\delta b)$. This is a point of order three since the nonaxial factor of the three-division polynomial is $x^3+4b^2$. Moreover $(x,y)\mapsto(\zeta x,y)$ sends $R_b$ to $R_b+T_b$. For example the addition formula for $R_b-T_b$ gives $(\zeta^2\beta_b,\delta b)$. Thus $T_b,R_b$ form a basis of $A_b[3]$. If $\ell_b$ denotes the cubic Kummer exponent of $\beta_b$, then
$$
 gT_b=T_b,\qquad gR_b=h(g)(R_b+\ell_b(g)T_b).
$$
For $b=15q^j$ choose $\beta_b=\beta_{15}(\sqrt[3]q)^{2j}$. Let $\chi_q$ denote the $\mu_3$-valued Kummer cocycle of $q$ itself, distinct from the cubic Dirichlet character in the calculation of $\operatorname{Sel}_\phi$. We have $\ell_b-\ell_{15}=2j\chi_q$. The Weil identification of the quotient of (3) associated to the ordered pair $T_b,R_b$ differs from the exponent convention by a fixed nonzero factor independent of $b$, by the displayed scaling of the two points from $b=15$. In particular the following comparison has one common nonzero constant.

For a cocycle $A$ as above, choose the lift $f_b(g)=A(g)R_b$ to a one-cochain for (3), in additive exponent notation. Its coboundary in the $T_b$ coordinate is $\ell_b\cup A$, since $g$ acts on the second factor $A(g')$ by $h(g)$. For the descent pairing with $B$, choose a two-cochain $\epsilon_{15}$ with differential $(\ell_{15}\cup A)\cup B$ using the Weil evaluation. Absorb its common fixed normalization in the identification of the final $\mu_3$. For $b=15q^j$ take
$$
                   \epsilon_b-\epsilon_{15}=-2j\chi_q\cup\Gamma .    \tag{9}
$$
Indeed $d(\chi_q\cup\Gamma)=-\chi_q\cup A\cup B$ with the above graded convention. The local contribution to the pairing is the invariant of $(f_{b,v}-\phi_{b,v})\cup B_v-\epsilon_{b,v}$, taking the first difference in the $T_b$ coordinate, for a local Kummer cocycle $\phi_{b,v}$ lifting $A_v$.

At $2,3,5$ choose the embedding in the algebraic local closure so that $\sqrt[3]q$ maps to a cube root in the ground local field. Such embeddings can be selected independently at the places; conjugation of a local decomposition map does not change its invariant. Now $\chi_q|_v=0$ as a cocycle. The actual isomorphism between the local curves sends $T_{15},R_{15}$ to $T_b,R_b$ and transports the local Kummer lifts. The two contributions there agree, including (9). The same holds at the real place. At every other place outside $q$ the difference has zero invariant: the curves have good reduction, the degree-three maps are étale, and each local lift can be chosen unramified. In this difference all the fixed $\epsilon_{15}$ terms cancel and (9) is unramified. At $q$ both $A_v$ and $B_v$ vanish and the remaining difference of the local invariants is $2j\operatorname{inv}_q(\chi_q\cup\Gamma)$, in the one common normalization. The Kummer class of $q$ is the uniformizer, so its local pairing with the unramified character is the Frobenius value (8), with a possible common sign from reciprocity. The original pairing on $W_0$ vanishes because its classes in (4) come from rational points and hence lift to full three-Kummer classes. We conclude that for one $\eta\in\mathbf F_3^\times$,
$$
          \operatorname{CTP}_{15q^j}(A,B)=
                      \frac{\eta j t_q}{3}\pmod{\mathbf Z},
                                      \qquad j=1,2.                  \tag{10}
$$
In particular the two pairings on this common plane vanish together. The torsion class $30q^j$ in (5) lifts to $\operatorname{Sel}_3(A_b)$ as it comes from a rational point. When $t_q\ne0$ the pairing is nondegenerate on its complementary plane. Its radical on the three-dimensional group (5) is therefore exactly that torsion line. By the kernel theorem for (3), this radical is the image of the full $3$-Selmer group. Since $\operatorname{Sel}_{\phi}(A_b)=0$, the map from the full $3$-Selmer group to (5) is injective. Thus $\operatorname{Sel}_3(A_b)$ is exactly one rational torsion Kummer line. Its image in $\operatorname{Sel}_{3^\infty}(A_b)[3]$ is zero. This proves the first part of (1), including absence of nontrivial $3$-primary Tate–Shafarevich elements on either twist. The [published CM rank-zero converse, Burungale–Tian, Theorem 1.1](https://annals.math.princeton.edu/2026/203-1/p01) at the prime three now gives the two asserted complex nonvanishings.

## The physical angular characters and the index-three window

Let $\mathcal C$ consist of the primes $q\equiv1\bmod18$, $u\ne0$ and $t_q\ne0$. This is a Chebotarev set in the fixed compositum of the thirteen extensions. Its count can be made one plane at a time with **no independence assumption between planes**. For a fixed plane its two nonzero annihilating vectors in $W^\vee$ account for $2/27$ of the primes in each permitted invertible progression. This follows since the maximal abelian subfield of $\widetilde M_{W_0}$ is $K$, and $q$ is split in $K$. Over either such vector the three values of $t$ are equally frequent; two are nonzero. The thirteen cases are disjoint, giving the claimed $13(2/27)(2/3)=52/81$.

The extension $K(\sqrt[3]q)/K$ is anticyclotomic, unramified outside the two primes over $q$. At the prime over three this uses $q\in(\mathbf Q_3^\times)^3$. At each prime over $q$ its tame character is nontrivial. It therefore gives one of the two cubic characters on the split angular group via $x_1/x_2$, with its square giving the other. More explicitly, the finite anticyclotomic quotient of conductor $q$ is $\mathbf F_q^\times/\operatorname{im}(\mu_6)$ in the first-over-second ratio, where the image has order three. This follows from the ring class description since $K$ has class number one. There are exactly two characters of order three because $9\mid q-1$, and both $\theta_{\pm(q-1)/3}$ are trivial on the displayed units and on the enlarged old sixfold mask. The local action on the two CM lines under the scaling $A_{15}\to A_{15q^j}$ is through the inverse cubic powers on the conjugate lines. Thus, up to their ordering, the two degree-one CM Hecke factors $\psi_{225}\theta_{\pm(q-1)/3}$ give precisely the two individual rational curves in (1). This identification introduces no character at $2,3,5$ or auxiliary Euler factor. At a fixed line it is a direct consequence of $(x,y)\mapsto ((\sqrt[3]q)^{2j}x,q^j y)$ and the original elliptic endomorphism $(x,y)\mapsto(\zeta x,y)$.

For $(q-1)/(q-1,L)$ divisible by three the actual allowed indices include $\pm(q-1)/3$. The [ordinary split angular transfer](../notes/2026-12-10-the-split-prime-support-of-the-original-hankel-ideals-from-tame-central-values.md) at either index now gives (2), with the two positive-weight Euler factors and the estimate for the inner ball of the same ordinary Hermite data. One can take $q\equiv1\bmod270$ and $L=(q-1)/3$ to obtain the original index-three subgroup exactly.

For fixed $90\mid k$, set $b_3=v_3(k)$ and $c(k)=\sum_{d\mid k}\varphi(d)/\varphi(\operatorname{lcm}(3,d))$ as in the [native stride average](../notes/2026-12-10-averaging-the-stride-of-the-original-hankel-numerator-ideal-over-ordinary-primes.md). Then
$$
 \lim_{X\to\infty}\frac1{X\log X}
 \sum_{X<n\le2X}\ \sum_{\substack{q\in\mathcal C,\ q\le X\\
                            q-1\mid3kn,\ q-1\nmid kn}}\log q
       =\frac{52}{81}\,\frac{c(k)}{b_3+1/2}.                         \tag{11}
$$
Indeed for $e=(q-1)/(k,q-1)$ the index window requires $3\mid e$ and contributes $2X/e+O(1)$ indices $n$. Expand $(k,q-1)$ into the divisor sum of $\varphi(d)$. In each fixed progression $1\bmod\operatorname{lcm}(18,3^{b_3+1},d)$ the fraction $52/81$ is unchanged. Partial summation and the $O(1)$ total normalized floor error give (11): the replacement factor at three including the multiplier $2$ is $2\sum_{j=0}^{b_3}\varphi(3^j)/\varphi(3^{b_3+1})=1$, whereas its factor in $c(k)$ is $b_3+1/2$. The window (11) is disjoint from the index-two window $q-1\mid2kn$ with $q-1\nmid kn$, and from the native window $q-1\mid kn$.

## The shared cubic subfield in the simultaneous quadratic and cubic count

If $q\equiv1\bmod36$ and $6\mid(q-1)/(q-1,L)$, one can use either the [quadratic Cassels–Tate test](../notes/2026-12-10-the-cassels-tate-pairing-on-the-order-three-frobenius-classes-of-the-coefficient-225-curve.md) or (2). Their certified union has relative density $521/648$ in each fixed invertible progression contained in $1\bmod36$ (the density concerns the Frobenius tests, with the stride divisibility imposed for their application). We give the correlation because the quadratic and cubic probabilities cannot be multiplied independently.

Write $B_2=K(\sqrt[3]{15})$, the linear two-division field of $E$. It lies in $M$ by (4). For any of the planes, the quadratic governing extension $\widetilde M_2$ has degree $96$ over $K$ and $\widetilde M_{W_0}$ has degree $81$. Their common subfield thus has degree dividing three over $K$, so is exactly $B_2$. Their joint Galois group is the fiber product over $\operatorname{Gal}(B_2/\mathbf Q)=S_3$. Its maximal abelian subfield is still $K$. Here are details for also imposing the fixed progressions. The kernel over $B_2$ is the product of the two separate kernels. On the two-primary side the center is a commutator of elements of that kernel, and the two translation copies have zero coinvariants under the three-cycle. On the three-primary side the translations in this kernel form the plane $u(15)=0$ after quotienting by the cubic center. This plane has dimension two, strictly greater than the one-dimensional radical of $A\wedge B$. Thus a pure translation in this kernel and a lift of a suitable unrestricted translation have commutator equal to a nontrivial element of the cubic center, with trivial component in the other group. The remaining cubic translation quotient has zero coinvariants under complex conjugation. These computations kill the whole kernel in the abelianization, leaving just the sign of $S_3$. This proves the assertion about the abelian subfield.

Consequently one may count first the vector $u\in W^\vee$ under the fixed progression, then the quadratic translations and the cubic central character independently conditional on their common restriction to $B_2$. Again only one cubic plane at a time is used. The quadratic linear part is the identity for the nine vectors with $u(15)=0$. Given this linear part the quadratic test succeeds exactly on the independent translation pairs, with probability $6/16$. For the remaining eighteen vectors the linear part has order three and the quadratic test succeeds on half its lifts, including the fixed old local correction for that progression. The cubic test succeeds on two thirds of the lifts over each nonzero $u$ and has not been asserted at $u=0$. The proportion where both tests fail is therefore
$$
      \frac{1}{27}\frac58
      +\frac{8}{27}\frac58\frac13
      +\frac{18}{27}\frac12\frac13=\frac{127}{648}.
$$
This gives the stated $521/648$. In the exact index-six window $(q-1)/(q-1,kn)=6$, the analogous normalized logarithmic mass of this certified union is
$
                 \frac{521}{648}\,
                 \frac{c(k)}{(v_2(k)+1)(v_3(k)+1/2)}.
$
In fact $6\mid e$ is necessary and the congruence condition on $n$ then contributes $\varphi(6)X/e+O(1)$. In the divisor sum the replacements at two and three are $1$ and $1/2$ respectively, and $\varphi(6)=2$ cancels the latter factor. These are exclusions for nonnative support in the same original ideals. They leave the size of the contribution from the other primes, and the infinite-prime assertion for the fixed coefficient-225 curve, undetermined.


## The inert index-three components and localization at three

There is a complementary exact Selmer calculation on $q\equiv-1\bmod18$. We state the arithmetic conclusions separately from the analytic conclusion (1). For relative density $26/27$ in every fixed invertible progression contained in $-1\bmod18$,
$$
       \operatorname{Sel}_{3^\infty}(A_{15q^j}/\mathbf Q)
                        \simeq \mathbf Q_3/\mathbf Z_3,\qquad j=1,2.
                                                                        \tag{12}
$$
On a subset of relative density $2/3$ in the original progression, both localization maps in (12) to $A_{15q^j}(\mathbf Q_3)\otimes\mathbf Q_3/\mathbf Z_3$ are isomorphisms.

Indeed the positive rational unit $q$ is again a cube locally at all of $2,3,5$; this time $q\equiv-1\bmod9$. At $q$ all units in $\mathbf Q_q$ are cubes. The dual-isogeny local image contains $30q^j$ and hence is the entire one-dimensional local cube quotient. The first Selmer group for $\phi$ vanishes, since a cubic character of $\mathbf Q$ trivial at the old places cannot ramify at the only remaining prime $q\equiv-1\bmod3$. Thus (5) now holds with the entire three-dimensional $W$ in place of $\ker u$.

Use the three basis pairs from the ordered basis $2,3,5$ of $W$. For each pair choose (6) with the same normalization at the primes away from $30$. The single extension over $M$ obtained by adjoining all three cochains has center $\mathbf F_3^3$: commutators of lifts of the three pairs of basis translations give the three independent alternating coordinates. Its abelianization over $\mathbf Q$ is still the sign quotient $K$. Write an element over complex conjugation as $(v,t,-1)$, with $v\in W^\vee$ and $t$ in the three central coordinates as in (7). Conjugation by a translation changes $v$ to $v+2w$. One can and does make $v=0$. The resulting vector $t$ is unique on the conjugacy class: further translations preserving $v=0$ have $2w=0$ and are trivial, and the center and a lift of the pure sign with zero translation fix $(0,t,-1)$. The conjugacy classes indexed by these 27 possible $t$ have the same size. Thus every $t$ has relative density $1/27$ on each of the stated progressions by (4)'s abelianization argument applied to this extension.

This Frobenius marking selects the local embeddings at $q$ in which all three rational cube roots for (4) lie in $\mathbf Q_q$. Hence all three cocycles vanish there. Exactly as in (9)–(10), their three descent-pairing coefficients are given by $\eta j$ times the three entries of $t$. The uniformizer is now paired with an unramified $\mathbf F_3$-character by $H^1(\mathbf Q_q,\mu_3)\times H^1(\mathbf Q_q,\mathbf F_3)\to H^2(\mathbf Q_q,\mu_3)$, which does not require $\mu_3$ in the ground field. For $t\ne0$ this alternating form on $W$ has rank two, so its radical is a line $D_t$ common to both twists. Including the torsion class, (3) and the vanishing of the first isogeny Selmer group give $\dim\operatorname{Sel}_3(A_{15q^j})=2$. Its rational three-primary torsion maps to precisely the line generated by $30q^j$; the class has nonzero $q$-valuation and so the rational three-torsion point cannot be the triple of another rational point. The discrete Selmer group has therefore one-dimensional three-torsion. By the alternating perfect pairing on the finite quotient of $\Sha[3^\infty]$ by its divisible subgroup, the number of finite cyclic summands of the discrete Selmer group is even. This proves (12).

Finally the Kummer map at $3$ identifies the quotient by three with the whole dual-isogeny cube quotient there. In fact the $\phi$ local image is zero and $A'_b[\hat\phi](\mathbf Q_3)=\mu_3(\mathbf Q_3)=1$. The local point $T_b$ generates the three-primary local torsion: the quotient representation in (3) has no local rational elements, and the Kummer class $30q^j$ has valuation one at $3$, preventing divisibility of $T_b$ by three. Under (4) the map from $W$ onto the local cube quotient modulo this torsion line is surjective of rank one, the same for both twists since $q$ is a local cube. Its kernel is a fixed plane $H$ in $W$. When $D_t$ is outside $H$, the discrete Selmer localization is nonzero on its order-three subgroup and hence is an isomorphism. Each of the thirteen lines in $W$ occurs as $D_t$ for exactly two choices of $t\ne0$, and nine lines are outside $H$. This gives the claimed relative density $18/27=2/3$. On this set the rational cyclotomic CM main conjecture and specialization, as in [Burungale–Tian, Theorem 2.6 and equations (3.1)–(3.2)](https://annals.math.princeton.edu/2026/203-1/p01), likewise give a nonzero *ternary* finite localization of the Beilinson–Kato element of each twist. Here Poitou–Tate gives zero global $H^2$ because the strict kernel is zero, local $H^2$ vanishes by finiteness of local torsion, and the global relaxed $H^1$ is the one-dimensional finite line since its local image annihilates the already globally filled finite line. The cited specialization then gives a generator. These assertions refer to the cohomology at $3$. For a negative tame component the passage to its simple complex zero, needed to exclude the research prime $q$ from $J_m(L)$ by the [negative tame transfer](../notes/2026-12-10-the-negative-tame-elliptic-unit-line-and-prime-exclusion-in-every-original-hankel-size.md), would require a rank-one comparison at the additive, CM-ramified prime three. Equations (12) and the localization computation make no such analytic inference.


## 补证：Polynomially many exact index windows for the fixed 89 division field

完整补证原稿见 [来源笔记](../notes/2026-12-10-polynomially-many-exact-index-windows-in-the-large-gcd-part-of-the-original-hankel-majorant.md)。以下保留全部证明正文。

# Polynomially many exact-index windows in the large-gcd part of the original Hankel majorant

Let $\ell=89$. Fix $90\mid k$, a sign $\epsilon\in\{1,-1\}$, and the set $\mathcal Q_\epsilon$ in [the 89-division field theorem](../notes/2026-12-10-the-prime-89-division-field-and-both-signs-of-all-its-tame-ring-class-characters.md). Write $d_+=(\ell-1)^2/\ell^3$, $d_-=(\ell-1)/\ell$, $b=v_\ell(k)$ and
$$
   c(k)=\sum_{j\mid k}\frac{\varphi(j)}{\varphi(\operatorname{lcm}(3,j))}.
$$
We count deleted terms of the actual numerator-ideal support for $J_m(kn)$, uniformly in its matrix size $m$. The number of disjoint exact-index windows used in a single count will grow as a power of $X$.

Let $N$ be the fixed full division-and-two-point field of that theorem, and take the fixed Galois extension
$$
       B=N\,\mathbf Q(\mu_A),\qquad A=\operatorname{lcm}(6,k,\ell^{b+1}).
$$
Let $D$ be the product of the primes dividing $6\ell k\,\operatorname{disc}(B)$. Fix $0<\eta<1$ and choose
$$
  0<\vartheta<\min(1/2,2/[B:\mathbf Q]),\qquad
  0<\beta<\min(\eta\vartheta,\eta/3),\qquad Y=X^\beta.              \tag{1}
$$
For $X<n\le2X$ and primes $q\equiv\epsilon\bmod3$ put
$$
           g=(kn,q-\epsilon),\qquad e=(q-\epsilon)/g.
$$
Take $Y/2<d\le Y$ with $(d,D)=1$ and require **exactly** $e=\ell d$. These conditions assign at most one $d$ to any $(n,q)$. Impose also $q\nmid kn$, so $\tau_q=1+v_q(kn)=1$ for the remaining primes.

With all these conditions, the actual set deleted simultaneously from every $J_m(kn)$ satisfies
$$
 \lim_{X\to\infty}\frac1{XY\log X}
   \sum_{\substack{X<n\le2X,\ X^\eta<q\le X\\
                    e=\ell d,\ Y/2<d\le Y,\ (d,D)=1\\
                    q\in\mathcal Q_\epsilon,\ q\nmid kn}}
                 \log q
      =(1-\eta)\,\frac{\varphi(D)}{2D}\,
                 d_\epsilon\,\frac{c(k)}{b+1}.                       \tag{2}
$$
In particular $g=(q-\epsilon)/(\ell d)\gg q^{1-\beta/\eta}$ for every pair counted, so these are large-gcd windows even in relation to the moving prime $q$. The formula counts arbitrarily many index values in a *single* limit. Its $g$-range lies beyond the small-gcd criterion $g\le q^{1/3-o(1)}$.

On a dyadic prime interval one can keep the full size of the upper-bound summand. For any fixed real $\nu\ge0$, put
$$
  K_{\nu}=\frac{\varphi(D)}{D\ell^\nu}
            \int_{1/2}^1 t^{\nu-1}\,dt\,
            \int_{1/2}^1 u^{-\nu}\,du.
$$
With the same exact index and coprimality conditions,
$$
 \lim_{X\to\infty}\frac1{XY(X/Y)^\nu}
       \sum_{\substack{X<n\le2X,\ X/2<q\le X\\
                    e=\ell d,\ Y/2<d\le Y,\ (d,D)=1\\
                    q\in\mathcal Q_\epsilon,\ q\nmid kn}}
                     g^\nu\log q
       =K_\nu\,d_\epsilon\,\frac{c(k)}{b+1}.                         \tag{3}
$$
For the full candidate window, replacing $q\in\mathcal Q_\epsilon$ by $q\equiv\epsilon\bmod3$, the constants in (2) and (3) have $d_\epsilon$ replaced by $1$. In particular for $\nu=3+\xi$, $\xi>0$, the ratio of the two limits in (3) is the *exact* fraction of the explicit $\tau_q g^{3+\xi}\log q$ majorant in this window eliminated by the fixed test. The [cubic support theorem](../notes/2026-12-10-cubic-support-and-a-fourth-power-all-size-bound-for-the-actual-hankel-capacity.md) gives that majorant for the local all-size quadratic coefficient up to a fixed constant. At the deleted pairs the actual coefficient is zero at every prime above $q$. The fraction concerns the specified majorant. Actual nonzero valuations outside the deleted window, or the prime divisors of an individual reference derivative, may have a different distribution.

## Uniform counting with the exact index

For $q$ fixed put $r=q-\epsilon$, $w=(k,r)$, $t=r/w$. The index is $t/(t,n)$, since $k/w$ is prime to $t$. Therefore $e=\ell d$ requires $\ell d\mid t$. As $(d,D)=1$, this is equivalent to
$$
             q\equiv\epsilon\bmod d,\qquad
             q\equiv\epsilon\bmod\ell^{b+1}.
$$
The integer $n$ is then $(t/e)h$ with $(h,e)=1$. Also $(q,t)=1$, so excluding $q\mid n$ excludes precisely the $h$ divisible by $q$. For $X^\eta<q$ sufficiently large $q\nmid k$. Inclusion and exclusion gives the count
$$
           X\,\frac{w\,\varphi(\ell d)}{q-\epsilon}(1-1/q)
                     +O\big(2^{\omega(\ell d)+1}\big).              \tag{4}
$$
The finite error in (4) can be summed even without prime distribution. The count of candidate integers $q\le X$ in the residue class modulo $d$ is at most $X/d+1$. Since $2^{\omega(d)}\le\tau(d)$, the sum of the errors in (2) before normalization is
$$
       O\big(\log X\,\{X(\log(2Y))^2+Y\log(2Y)\}\big).
$$
Here $\sum_{d\le Y}\tau(d)/d\ll(\log(2Y))^2$ and $\sum_{d\le Y}\tau(d)\ll Y\log(2Y)$ follow by counting ordered divisor pairs. This error is $o(XY\log X)$ and even $o(XY)$ for $Y=X^\beta$. In (3) $g^\nu\ll_\nu(X/Y)^\nu$ on the indicated dyadic windows. The same bound proves that the normalized floor error in (3) tends to zero. The positive factors $1-1/q$ in the leading sum may be replaced by one with relative error $O(X^{-\eta})$.

Expand $w=\sum_{j\mid k,\ j\mid r}\varphi(j)$ in the main term of (4). For each one of these finitely many $j$, the constant conductor condition is
$$
    q\equiv\epsilon\bmod A_j,\qquad
    A_j=\operatorname{lcm}(3,j,\ell^{b+1}).
$$
The primes in this progression and $\mathcal Q_\epsilon$ form a fixed union of conjugacy classes in $\operatorname{Gal}(B/\mathbf Q)$ of absolute natural density $d_\epsilon/\varphi(A_j)$. Indeed the 89-division field has maximal abelian subfield $K(\mu_\ell)$, and every one of these progressions has the required restrictions there. The parity condition is automatic for odd primes. In the full candidate calculation the set is just the indicated progression. The remaining congruence modulo $d$ is prime to $\operatorname{disc}(B)$.

For a fixed union $\mathcal C$ of Frobenius classes in $B/\mathbf Q$ of natural density $\delta_{\mathcal C}$, the [Murty–Murty Bombieri–Vinogradov theorem for Chebotarev sets, CMS Conference Proceedings 7 (1987), 243–272](https://mrammurty-ai.github.io/index2.html) gives level $\vartheta$ as in (1) on moduli prime to $\operatorname{disc}(B)$; see also [Thorner, Research in the Mathematical Sciences 1 (2014), §2](https://doi.org/10.1186/2197-9847-1-4). In particular, on each dyadic interval at $U\gg X^\eta$, for $d\le Y$ prime to $D$, one may replace the counts of these primes in class $\epsilon\bmod d$ by $\delta_{\mathcal C}\operatorname{Li}/\varphi(d)$, with the sum of the maximal prefix errors $O_{B,H}(U/\log^H U)$ for every fixed $H$. Boundary points of dyadic intervals can be truncated at either end. The inequality $Y<U^\vartheta$ for large $X$ follows from (1). The needed maximal version also follows by integration from the conventional prime-weighted formulation, or by applying the dyadic theorem on a mesh of spacing $U/\log^{H'} U$ and using monotonicity of the counts, increasing its logarithmic exponent to pay for the mesh. In the latter argument the main-term mesh error sums with $\sum_{d\le Y}1/\varphi(d)\ll\log(2Y)$.

In (2), after dividing out the outer factor $X$ from (4), partial summation on a dyadic interval uses a weight of supremum plus total variation $O(\log U/U)$, and $\varphi(d)\le Y$. The summed discrepancy costs $O(Y/\log^{H-1} U)$ there. Summing over $O(\log X)$ intervals is $o(Y)$ for $H>3$. The resulting main integral is
$$
      \int_{X^\eta}^X\frac{du}{u-\epsilon}=(1-\eta)\log X+o(1).
$$
In (3) first divide out $(X/Y)^\nu$. Then the extra factor is $((q-\epsilon)/X)^\nu(\ell d/Y)^{-\nu}$. Both the latter $d$-factor and the relative variation of the $q$-factor are bounded on the two dyadic intervals. Thus the normalized discrepancy is again $o(Y)$ after removing the outer $X$. The main $q$-integral tends to $\int_{1/2}^1 t^{\nu-1}\,dt$ and the mean of the $d$-weights tends to
$\ell^{-\nu}(\varphi(D)/D)\int_{1/2}^1 u^{-\nu}\,du$. The corresponding unweighted $d$-count in (2) is $Y\varphi(D)/(2D)+O_D(1)$.

Finally $\varphi(\ell d)=\varphi(\ell)\varphi(d)$, so the growing modulus costs no residual factor $\varphi(d)$ after the Chebotarev substitution. The remaining finite divisor sum is
$$
       \varphi(\ell)\sum_{j\mid k}
           \frac{\varphi(j)}{\varphi(A_j)}
              =\frac{c(k)}{b+1},
$$
by replacing the local factor at $\ell$ by
$\varphi(\ell)\sum_{u=0}^b\varphi(\ell^u)/\varphi(\ell^{b+1})=1$.
This proves (2) and (3), also with the full progression in place of $\mathcal Q_\epsilon$.

Each enumerated Frobenius test uses the same fixed source curve and excludes the corresponding $q$ from every matrix size before summing. The proof does not require a prime ideal among the reference denominators to be equidistributed in the division field. It supplies no bound for the entire complementary prime sum strong enough to conclude the infinitude assertion about the usual primary group.
