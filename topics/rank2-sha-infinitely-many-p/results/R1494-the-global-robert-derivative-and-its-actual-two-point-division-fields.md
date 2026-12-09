# R1494 — 真实Robert首导、两点Kummer除法域及其精确次数

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-first-global-derivative-of-the-twisted-elliptic-unit-and-the-two-mordell-weil-division-fields.md)。以下保留全部证明正文。

# The first global derivative of the twisted elliptic unit and the two Mordell–Weil division fields

Let $E/\mathbf Q$ be $y^2=x^3+225$, let $K=\mathbf Q(\delta)$, $\delta^2=-3$, and take a sufficiently large prime $p$ inert in $K$ of good reduction. Write $F=K_p$, $\mathcal O=\mathcal O_F$, $T=T_pE$, $V=T[1/p]$, and take the two independent rational points $P,Q$ spanning $E(\mathbf Q)$ up to finite index. Finite exclusions in this note include the index of the two points over $\mathcal O_K$, the fixed smoothing and the bad Tamagawa factors. Here $P,Q$ span $E(K)$ over $K$ in CM coefficients: the quadratic twist by $-3$ is rationally 3-isogenous to $E$, and rational independence gives CM independence by conjugation. Use the invariant differential $dx/(2y)$, the anticyclotomic tower $D_\infty/K$ with $[D_n:K]=p^n$, $\Gamma=\operatorname{Gal}(D_\infty/K)$, $t=\gamma-1$ for a topological generator, $\Lambda=\mathcal O[[\Gamma]]$, and $R=\widehat{\Lambda_{(t)}}=F[[t]]$.

We compute the actual class obtained by dividing the global system of twisted elliptic units by $t$ and specializing it. At every finite layer its restriction is represented by two explicit radicals of standard elliptic units. The joint radical extension is a particular subfield of the division field of $P,Q$; its degree and its unramified property are determined below. A vanishing specialization gives two genuine powers at every layer. The full division field of the two points still exists in this case.

## The two global orders at the augmentation

Use $S_{\rm rel},S_{\rm str}$ for the compact relaxed and strict anticyclotomic Selmer groups, $X_{\rm str}$ for the dual of the discrete strict group, and $C\subset S_{\rm rel}$ for the module of actual twisted elliptic units as in [Agboola–Howard II](https://arxiv.org/pdf/math/0401124), §§2–4. The true compact local lines are written $L_+,L_-$; with their signs $L_-(0)=H^1_f(K_p,V)$. Their sum is direct by [Burungale–Kobayashi–Ota](https://annals.math.princeton.edu/2021/194-3/p08). Write $S_f=H_f^1(K,V)$, $r=\dim_F S_f$, and $M=E(K)\otimes\mathbf Q_p$. In particular $r\ge2$ and $\dim_F M=2$.

Agboola–Howard, Propositions 3.1, 3.3 and Theorem 4.2 (positive functional equation), give a rank-one torsion-free $S_{\rm rel}$, $S_{\rm str}=0$, ${\rm loc}_p S_{\rm rel}\subset L_+$, and ${\rm char}(S_{\rm rel}/C)={\rm char}(X_{\rm str})$, with the usual involution allowed on the dual. Take a generator $u$ of $S_{\rm rel}\otimes R$, a basis $v$ of $L_+\otimes R$, and $z$ the actual smoothed global elliptic unit specified below, generating $C\otimes R$. Then
$$
 {\rm loc}_p u=t^a A(t)v,\qquad z=t^b B(t)u,\qquad
 {\rm loc}_p z=\mathcal L(t)v,\qquad
 \mathcal L=t^{a+b}AB,\quad A,B\in R^\times .                 \tag{1}
$$
Thus $\mathcal L$ uses the specified smoothing and local generator. Its augmentation order equals that of Rubin's signed $E_{225}$ measure; the basis-normalized leading coefficient in this note always refers to (1).

At the base, $H^1_{\rm rel}(K,V)=S_f$. Indeed the image of $M$ in the finite local line is onto, as a non-torsion rational point has nonzero formal logarithm, and the same holds for the polarized dual. Global duality puts the localization of a relaxed class in the annihilator of this finite dual line, which is the finite line itself. Away from $p$ local rational cohomology at the finitely many excluded places vanishes by local duality and the local Euler characteristic. Hence ${\rm loc}_p u(0)$ belongs to $L_+(0)\cap L_-(0)=0$, so $a\ge1$.

The $t$-specialization of $X_{\rm str}\otimes R$ has $F$-dimension $r-1$. In detail the unrestricted global Iwasawa complex has degree two $X_{\rm str}\otimes R$ at this localization: Poitou–Tate leaves the dual of the strict kernel, as the local degree-two terms vanish. At $p$ this follows from absence of local $p$-torsion on the anticyclotomic tower (the residual Lubin–Tate extension has degree $p^2-1$); away from $p$ the rational base local complexes are acyclic and derived Nakayama applies. The global complex has no degree three, so derived base change identifies this specialization with $H^2(G_{K,S},V)$. At the bottom, duality identifies its dimension with the dimension of the strict dual Selmer kernel: the local degree-two terms vanish there also, and the finite dual local line is the image of $S_f$. The kernel has dimension $r-1$. Thus
$$
 b={\rm length}_R(X_{\rm str}\otimes R)\ \ge r-1\ge1.          \tag{2}
$$
These are the complexes and signs of [the signed Bockstein calculation, (S1)–(S4)](../notes/2026-12-09-the-supersingular-mixed-regulator-and-the-signed-bockstein-of-the-coefficient-225-curve.md).

Consequently $z(0)=0$ in global rational cohomology. It vanishes integrally because $H^0(K,E[p^\infty])=0$ and $H^1(G_{K,S},T)$ is $p$-torsion-free. The coefficient exact sequence for multiplication by $t$ on the induced Iwasawa representation and $H^0(K,T)=0$ now give a unique
$$
            Z\in H^1_{\rm Iw}(G_{K,S},T),\qquad z=t Z.         \tag{3}
$$
This division is in integral unrestricted global cohomology. After tensoring at $(t)$ it is the class in the relaxed group obtained from (1). Its specialization $Z_0$ is rationally strict by $a,b\ge1$. If $r>2$, then $b\ge2$ and $Z_0=0$ in the entire global group. In particular extra classes in $S_f/M$ cannot contribute an invisible component. If $r=2$, (S4) gives $a+b=2$, so $a=b=1$, and $S_f=M$. Thus in either case $Z_0$ lies in the actual strict Mordell–Weil line over $F$. The argument uses the global order $b$ before applying any height pairing.

## The coefficient on the strict line

Put $u_P=\log_E P,\ u_Q=\log_E Q$, so $u_P,u_Q\in\mathbf Q_p^\times$, and set $e=u_QP-u_PQ$. Finite local cohomology is identified with $F$ by the formal logarithm $\ell$. For $s\in F$ put $I_\delta(s)=(s-\bar s)/(2\delta)$. We specify signs without choosing a complex period. Use the homotopy fiber differential
$$
 d(c,l,b)=(dc,dl,{\rm res}(c)-i(l)-db)
$$
for the minus signed condition, identify $t/t^2$ with $F$ by $t\mapsto1$, and let $h_s$ be its coefficient Bockstein followed by Poitou–Tate, using the $\mathbf Q_p$-Weil form. Write $(v_0,y_p)_{\rm or}$ for the local pairing normalized by the map $\xi\mapsto(0,0,\xi)$ into the cone in degree two. Equivalently it is the global duality pairing of this boundary with any finite global lift of $y_p$. It depends only on $y_p$ by local duality. Define
$$
 \lambda_v=-(v_0,\ell^{-1}\delta)_{\rm or}
                 +\delta(v_0,\ell^{-1}1)_{\rm or},\qquad
 h_0=h_s(\delta e,P)/u_P .                                    \tag{4}
$$
The functional in (4) is nonzero because $v_0$ complements the finite line and its Weil dual is that line. Rosati makes the two scalar actions adjoint under conjugation. Expanding $u=r+s\delta$ gives
$$
 (c v_0,\ell^{-1}u)_{\rm or}=I_\delta(c\lambda_v\bar u)
                       \quad(c,u\in F).
$$
The strict comparison (S3) identifies $h_0$ with the mixed geometric height $h^\kappa_{\rm geo}(\delta P,Q)$ in the normalization with local character $a\mapsto{\rm inv}_v(\kappa_v\cup{\rm Kum}(a))$ and matching compact trace. More generally (4) fixes the scalar for either choice of reciprocity. The mixed height theorem gives $h_0\ne0$. Indeed on strict first entries the signed height is a fixed nonzero rational $p$-adic multiple of the CM geometric pairing, whose pure rational and pure $\delta$-rational blocks are zero and whose mixed block is alternating in $P,Q$. It follows directly on $P,Q,\delta P,\delta Q$ that
$$
        h_s(c e,y)=h_0 I_\delta(c\,\overline{\ell({\rm loc}_p y)})
                 \quad(y\in M,\ c\in F).                       \tag{5}
$$

In the global cochain complex $Z_0$ has a closed lift $Z\bmod t^2$. In the signed complex its obstruction comes from ${\rm loc}_p Z=(\mathcal L/t)v$. At level zero use a local primitive $b$ of the strict restriction. Lift that primitive and subtract its differential from the restriction of $Z$; the result is divisible by $t$ and its coefficient, modulo the finite local line, is $[t^2]\mathcal L\ v_0$. This follows also by identifying the local Iwasawa complex with its free degree-one cohomology. The other local complexes are acyclic at this localization. The displayed cone differential therefore gives
$$
      h_s(Z_0,y)=([t^2]\mathcal L\ v_0,{\rm loc}_p y)_{\rm or}.
$$
The localization of $M$ fills the finite line. Applying (5) and the nondegeneracy of the two-variable form $I_\delta(c\bar u)$ yields
$$
                 Z_0=(\lambda_v/h_0)[t^2]\mathcal L\ e.        \tag{6}
$$
This equality is in full global cohomology on both branches of (2). If $r>2$ the coefficient and the entire vector are both zero by (1) and (2), independently of any degeneracy on the extra Selmer classes. Scaling $v$ multiplies $\lambda_v$ by the same constant that divides $[t^2]\mathcal L$. The pure toric square with the nonzero rank-zero $E_{400}$ factor and the normalization of (S4) give $Z_0\ne0$ exactly when the original $A_p\ne0$. In particular $[t^2]\mathcal L$ here belongs to the $E_{225}$ factor; its relation to the first toric moment uses the square and all the reference units.

## The integral cyclic derivative and the two Robert products

Choose once an integral smoothing ideal $\mathfrak a$ prime to $6\mathfrak f$ of norm greater than one, where $\mathfrak f$ is the conductor of the CM character $\psi$ of $E$, and omit its prime divisors from the study primes. Use the Tate character $\psi_p$ on $T$ and the twist
$$
               \chi=\omega_{\rm cyc}^{-1}\psi_p=\bar\psi_p^{-1}.
$$
Choose an $\mathcal O$-basis $w$ of ${\rm Hom}_{\mathbf Z_p}(\mathbf Z_p(1),T)$, on which the character is $\chi$. This identifies $\mathbf Z_p(1)\otimes_{\mathbf Z_p}\mathcal O(\chi)$ with $T$. For $n\ge1$ let
$$
        L_n=K(\mathfrak f p^{n+1}),\quad G_n={\rm Gal}(L_n/K),
        \qquad u_n={}_{\mathfrak a}\theta_{\mathcal E}(\alpha)^{-1}
                    \in\mathcal O_{L_n}^\times .                  \tag{7}
$$
Here $(\mathcal E,\alpha)$ is the canonical CM pair of this exact modulus. The modulus has at least two prime divisors. These are the reciprocal standard units in [Kato, §§15.3–15.6, especially (15.4.4)](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=138). Their norm through consecutive $p$-layers has no Euler multiplier. The ray contains $D_n$ by the anticyclotomic quotient of the local principal units (modulo $1+p^{n+1}$), and contains $E[p^n]$ by the CM reciprocity law at conductor $\mathfrak f p^n$. Thus $\mu_{p^n}$ and the coefficient $\chi\bmod p^n$ both become trivial over $L_n$.

Use the smoothing $z=z_{\mathfrak a}$ and the basis $w$ throughout (1)–(6). Kato's smoothing identity is $(N\mathfrak b-\tau_{\mathfrak b})u_{\mathfrak a}=(N\mathfrak a-\tau_{\mathfrak a})u_{\mathfrak b}$ in additive module notation, where $\tau$ is his Artin element acting on the untwisted units. After the tensor twist its multiplier is $N\mathfrak a-\chi(\tau_{\mathfrak a})^{-1}[\tau_{\mathfrak a}]_\Gamma$: the action of $\tau_{\mathfrak a}$ on the coefficient basis must be removed when moving its action on the unit to the full tensor. At augmentation the multiplier is $N\mathfrak a-\bar\psi(\mathfrak a)$ in the arithmetic Frobenius convention. It is nonzero since the two absolute values are $N\mathfrak a$ and $\sqrt{N\mathfrak a}$, and is a unit for all but finitely many $p$. Thus this single smoothing generates the elliptic unit module locally at the augmentation for all these $p$; in fact its smoothing multiplier is a unit of $\Lambda$. No smoothing varies with $n$.

Write $z_n,Z_n$ for the projections to $D_n$, $\gamma_n$ for $\gamma|_{D_n}$, and $\mathfrak D_n=\sum_{i=0}^{p^n-1}i\gamma_n^i$. The group-ring identity $(\gamma_n-1)\mathfrak D_n=p^n-\sum_i\gamma_n^i$ and norm compatibility of $Z$ give the integral identity
$$
             -\mathfrak D_n z_n={\rm res}_{D_n/K} Z_0-p^n Z_n. \tag{8}
$$
By the twist construction of Agboola–Howard II §3, the reduction of $z_n$ modulo $p^n$ is the corestriction from $L_n$ to $D_n$ of ${\rm Kum}(u_n)\otimes w_n$, $w_n=w\bmod p^n$. Indeed one may start at any higher full ray layer, tensor its Kummer class there with $w_n$ which is already fixed over $L_n$, and use Kato's norm law to descend to exactly (7). The same ray-to-anticyclotomic map for the original CM elliptic unit appears in [Burungale–Kobayashi–Ota, §4.2.3](https://www.cambridge.org/core/journals/journal-of-the-institute-of-mathematics-of-jussieu/article/padic-lfunctions-and-rational-points-on-cm-elliptic-curves-at-inert-primes/7F847A218FE1F6DBB390CC0279089C34).

For every $g\in G_n$ let $j(g)\in[0,p^n-1]$ be determined by $g|_{D_n}=\gamma_n^{j(g)}$, and choose integer lifts $a_g,b_g$ of the two coordinates $\chi(g)\equiv a_g+\delta b_g\bmod p^n$. Define two elements of the actual ray field by
$$
   U_{0,n}=\prod_{g\in G_n}(g u_n)^{-j(g)a_g},\qquad
   U_{1,n}=\prod_{g\in G_n}(g u_n)^{-j(g)b_g}.                  \tag{9}
$$
Changing lifts changes these elements by $p^n$-th powers. Restrict (8) to $L_n$ and expand restriction of corestriction as the sum over ${\rm Gal}(L_n/D_n)$. The additional factor on $g w_n$ is exactly $\chi(g)$; $g{\rm Kum}(u_n)={\rm Kum}(g u_n)$ already includes the action on the roots of unity. Thus under the basis $w_n,\delta w_n$, the restriction of $Z_0\bmod p^n$ is the pair $({\rm Kum}(U_{0,n}),{\rm Kum}(U_{1,n}))$. There is no division by the order of either finite group.

This restriction is injective on $H^1(K,E[p^n])$. The inflation kernel is $H^1(G_n,E[p^n])$, which vanishes: the group is abelian and contains a central element acting with $\psi_p(g)-1$ a unit, by the full residual Lubin–Tate image. Such a central element kills the cohomology by its action minus one (Sah's lemma). The same argument works for ${\rm Gal}(L_n/D_n)$, since the bottom residual torsion field has prime-to-$p$ degree. Also $H^1(K,T)/p^n$ injects into $H^1(K,E[p^n])$ by the coefficient exact sequence. It follows that (9) are both $p^n$-th powers in $L_n$ exactly when the integral $Z_0$ is divisible by $p^n$.

## The two-point division field and Frobenius evaluation

Set $m=\min(v_p(u_P),v_p(u_Q))$, $e^*=p^{-m}e$, and $d=p^m(\lambda_v/h_0)[t^2]\mathcal L$, so $Z_0=d e^*$. The vector $e^*$ is primitive in the Mordell–Weil $\mathcal O$-lattice at the primes under consideration. This lattice is saturated in integral cohomology on its rational span: if an integral class belongs rationally to the Mordell–Weil space, some $p$-power multiple is a Kummer class. Its reduction obstruction is zero since $E(K)/p^kE(K)$ injects into $H^1(K,E[p^k])$. Equivalently the compact Kummer sequence in the finite Selmer lattice has quotient $T_p\Sha$, which is $p$-torsion-free by its inverse limit definition; away from the fixed local torsion primes the finite local conditions are saturated. Consequently $d\in\mathcal O$. Put $c_P=d p^{-m}u_Q$ and $c_Q=-d p^{-m}u_P$, and choose arbitrary lifts $\tilde c_P,\tilde c_Q\in\mathcal O_K$ of these coefficients modulo $p^n$. In a common algebraic closure we have the equality
$$
 L_n\bigl(\sqrt[p^n]{U_{0,n}},\sqrt[p^n]{U_{1,n}}\bigr)
   = L_n\bigl([p^n]^{-1}([\tilde c_P]P+[\tilde c_Q]Q)\bigr).    \tag{10}
$$
On the right one division point suffices since $E[p^n]\subset E(L_n)$. On the left the choices of roots do not affect the field since it contains $\mu_{p^n}$. Both fields fix the kernel of the same homomorphism $G_{L_n}\to E[p^n]$ in (8)–(9).

For completeness the joint Kummer map for the two original points over $L_n$ surjects onto $(\mathcal O/p^n)^2$ in any $\mathcal O/p^n$-basis of $E[p^n]$. Its image is an additive subgroup stable under multiplication by $\psi_p(G_n)$ on both components by the cocycle identity. The $\mathbf Z/p^n$-algebra generated by that image of $\psi_p$ is $\mathcal O/p^n$, as its residue spans $\mathbf F_{p^2}$, followed by Nakayama. If the joint image modulo $p$ were proper, a nonzero $\mathbf F_{p^2}$-linear combination of the reductions of the two cocycles would vanish on $G_{L_n}$. By the same central-element inflation argument the combination would vanish in $H^1(K,E[p])$. This contradicts the Kummer injection for the two independent classes in $E(K)/pE(K)$. A second application of Nakayama proves the claim. Thus (10) has degree
$$
                  p^{\,2\max\{n-v_p(d),\,0\}}                    \tag{11}
$$
with degree one for $d=0$. When the exponent is positive, each of the two Kummer coordinate characters has image of order $p^{n-v_p(d)}$ and their images are independent. Indeed the common image inside $E[p^n]$ is the ideal $p^{v_p(d)}(\mathcal O/p^n)$, multiplying the surjective primitive combination associated with $e^*$. The primitive combination itself always gives degree $p^{2n}$; it must be distinguished from (10).

At the prime above $p$ the strict localization of $Z_0$ vanishes already integrally since $H^1(K_p,T)$ has no $p$-torsion. Thus each prime of $L_n$ above $p$ splits completely in (10). The same is true for the unscaled $e^*$. At a place of good reduction prime to $p$ the division torsor of a local integral section extends finite étale, and the Kummer extension over $L_n$ is unramified. At the fixed bad places $v\nmid p$, $E(K_v)/p^n=0$ once the primes dividing the finite reduction and component factors are excluded: multiplication by $p$ is invertible on the open pro-residue-characteristic subgroup. Every local division of the displayed $K$-point can therefore be chosen over $K_v$; adjoining the already rational torsion adds nothing over $(L_n)_w$. This proves the everywhere unramified statement for (10) and for the primitive division field of $e^*$ at each level.

One can read (10) at an actual horizontal prime without computing a class group. Choose a degree-one good prime $\lambda$ of $K$ splitting completely in $L_n$, with residue cardinality $q$, and a prime above it to mark all reductions. Let $\pi_\lambda=\psi(\lambda)$ act as arithmetic Frobenius on the reduced curve, so $\pi_\lambda\equiv1\bmod p^n$. Apply the basis isomorphism
$$
  \mu_{p^n}^2\longrightarrow E[p^n],\qquad
  (\zeta_0,\zeta_1)\longmapsto w_n(\zeta_0)+[\delta]w_n(\zeta_1).
$$
Then the two residues $U_{i,n}^{(q-1)/p^n}\bmod\lambda$ map to the point
$$
 \left[(\pi_\lambda-1)/p^n\right]
           \bigl([\tilde c_P]\bar P+[\tilde c_Q]\bar Q\bigr).     \tag{12}
$$
Indeed each multiplicative Kummer cocycle on Frobenius is its displayed power residue; the elliptic Kummer cocycle is Frobenius minus one on a division point. All markings in (12) are transported together. By surjectivity of the joint Kummer map and Chebotarev one can prescribe the two Frobenius translations over $L_n$, with an actual prime above $\lambda$ selecting the desired conjugate. In particular the saturated combination $e^*$ can have any preassigned primitive translation, independent of $d$. On such primes (12) reads the reduction of $d$ itself after this choice of basis. This construction prescribes the two-point translations; deciding that the specified Robert residues are nontrivial for infinitely many study primes remains the independent arithmetic question.
