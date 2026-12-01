# The mixed Cassels–Tate pairing on all elliptic inputs and the transverse class that determines it

**已证明。** 在指定强惯素数的同一混合域上，范数核的首阶 Cassels–Tate 配对可对任意两个通常 Selmer 输入逐项计算。第一输入来自混合域，第二输入从父层限制。全部配对值只读旧标与强惯素数同时取横截条件的那条既知负类。在强惯素数处，它的惯性读数沿正 Frobenius 线。原正保护类与每一个第一输入的配对都为零，即使不假设该保护类来自紧 Selmer 群。这也指出指定本原忠实类为何能检出负点，以及替换成原可除层时丢掉的是哪一项。

Use the fields and test classes of [the strong-inert lattice](https://github.com/Rogerhu12/math-research-public/commit/18e2c2a097ff0c528058a15762b639573a2ce71e). Write $F=L_{i-1}$, $D=D_{i,c}$, $L=L_i$, $U=DL$, $1\le i\le a$, $c\ne0$. Let $W_1=\operatorname{Res}_{D/F}E$, $A_1=\ker(N:W_1\to E)$, $B=\ker(N:\operatorname{Res}_{U/D}E\to E)$, $V=E[p]$, $k=\mathbf F_p$. Let $s$ generate $\operatorname{Gal}(D/F)$ and put $X=s-1$. Let $h$ generate $\operatorname{Gal}(U/D)$, $\pi=h-1$. All residual groups below have the usual local Kummer conditions unless the indicated old and new places are explicitly modified. The extension $U/D$ is everywhere unramified and split at the unique strong place of $D$. The residual finite conditions of $B[\pi]$ and of its dual, in the elliptic Weil frames, agree with those of $V$ over $D$.

## A global residual class from every upper input

For $f\in\operatorname{Sel}_p(E/D)$, [vanishing of the whole corestriction](R1082-vanishing-of-the-whole-elliptic-selmer-corestriction-and-integral-descent-on-every-mixed-branch.md) gives $\operatorname{cor}_{D/F} f=0$. Therefore the sequence
$$
0\longrightarrow A_1[p]\longrightarrow W_1[p]\xrightarrow{N}V\longrightarrow0
$$
gives a unique class $c_f\in H^1(F,A_1[p])$ inducing $f$. Uniqueness uses $H^0(F,V)=0$. Represent it by a cocycle with norm identically zero.

Identify $A_1[p]$ with the label $V\otimes Xk[X]/X^p$. Multiplication by $X^{p-2}$ sends it into the diagonal $V$ with label $X^{p-1}=1+s+\cdots+s^{p-1}$. Define $b_f=X^{p-2}c_f$ in $H^1(F,V)$. At a place where $D/F$ is unramified the local point norm is onto on $p$-completions. At good places this follows from residue norm surjectivity and the unramified norm on the formal group; for this last assertion the traces on successive formal filtrations are onto. At the fixed bad places use the same proof on connected reduction and the prime-to-$p$ component groups. The split case is immediate. Consequently the image of $c_f$ in $H^1(F_v,A_1)$ vanishes there, since it maps to zero in $H^1(F_v,W_1)$ and its kernel is the local norm cokernel. Multiplication by $X^{p-2}$ on $A_1[p]$ agrees up to a unit on the diagonal with the transition $p/X:A_1[p]\to A_1[X]$: over $\mathbf Z_p[\zeta_p]$, $p/X^{p-1}$ is a unit. Thus $b_f$ is finite at every unramified place, using the integral residual comparison at the study prime.

At any old mark and at the strong mark $t$, $D/F$ is totally tamely ramified of degree $p$, $V$ is locally trivial and the residue cardinality $Q$ is $1$ modulo $p$. Choose an arithmetic Frobenius $\phi$ fixing the prescribed ring extension, and a tame inertia generator $\tau_v$ mapping to a generator in $\langle s\rangle$. In $Xk[X]/X^p$ the group norm kills the label. The cocycle relation at $\phi\tau_v\phi^{-1}=\tau_v^Q$ therefore implies
$$
(1-s_v)c_f(\phi)=0,\qquad s_v=\tau_v|_D .
$$
Indeed the geometric sum with $Q$ terms acts as the identity on the augmentation ideal. Wild inertia contributes no $p$-cohomology here. The invariant label is $kX^{p-1}$. Thus $b_f(\phi)=0$. This proves that $b_f$ is genuinely transverse on every marked branch.

Put $n=[F:K]=p^{i-1}$ and $\overline b_f=\operatorname{cor}_{F/K}b_f$. At the old marks $F$ splits, and the trace sums transverse classes. At $t$ write $\tau_K$ for a tame generator and take $\phi$ fixing the whole local tower. Modulo wild inertia the transfer on $V$-valued characters satisfies
$$
(\operatorname{cor} b_f)(\tau_K)=b_f(\tau_K^n),\qquad
(\operatorname{cor} b_f)(\phi)
=n b_f(\phi)+\frac{Q-1}{n}\sum_{j=0}^{n-1}j\,b_f(\tau_K^n)=0.
$$
The second expression comes from coset representatives $\tau_K^j$ and $Q=t^2\equiv1\pmod n$. Either orientation gives the same vanishing. For $n>1$ the sum is divisible by $n$, since $n$ is odd; for $n=1$ it is zero. Corestriction preserves ordinary finite conditions elsewhere. Writing $m$ for the old marked conductor, we obtain $\overline b_f\in H_{mt}(K,V)=k\beta^-$. The negative sign on $\beta$ gives its inertia value the positive rational-Frobenius sign, as $t$ acts by $-1$ on order-$p$ tame inertia. In particular this confines the strong-place inertia value of $b_f$ to one specified line for every $f$.

## The local term and the norm correction

For clarity work at the unique $v\mid t$ of $F$. Choose $R\in W_1(\overline F_v)$ with $dR=(c_f)_v$, $pR=P\in W_1(F_v)$; the elliptic finiteness of $f$ supplies this division in $W_1$. The cochain norm identity gives $NR\in E(F_v)$, though $NR$ need not be zero. Denote reduction in the common special fiber of $D_v$ and $F_v$ by a tilde. Set
$$
T(f)=\widetilde P-\widetilde{NR}\in\widetilde E(k_v)[p].
$$
The norm reduces to multiplication by $p$, so the displayed difference is $p$-torsion. A change of $R$ by a rational element of $W_1(F_v)$ changes the two reductions by the same element, and a change of the global cocycle by a coboundary from $A_1[p]$ leaves both reductions unchanged.

Take $Q_0\in W_1(F_v^{\rm nr})$ with $pQ_0=P$, possible by good reduction away from $p$. Then $M=R-Q_0\in W_1[p]$ and $c_f(\tau_v)=(s_v-1)M$. The elliptic torsion point $NM$ has reduction $-T(f)$. If $s_v=s^j$, then $X^{p-2}(s_v-1)=jX^{p-1}$ on $W_1[p]$, with $j\in k^\times$. This proves
$$
 b_f(\tau_v)=-j\,T(f)
$$
under the unramified torsion identification. In particular $T(f)$ depends only on the global class and always lies on the positive line.

For $u\in\operatorname{Sel}_p(E/F)$ the isogeny Cassels–Tate pairing for $B[\pi^2]$ now satisfies, with a fixed unit depending only on the chosen generators and Weil frame,
$$
\operatorname{CT}_{\pi^2,B}\bigl(f,\operatorname{res}_D u\bigr)
=\text{unit}\cdot \operatorname{inv}_v\bigl((\chi_t T(f))\cup u_v\bigr).
$$
Here $\chi$ is the character of $L/F$ and $\chi_t$ is its tame restriction, with any unramified summand allowed on the right since $u_v$ is finite. This formula holds for ordinary Selmer inputs without a global-point requirement on either side.

Indeed use the global and local lifts of [the primitive faithful pairing](R1082-a-primitive-faithful-selmer-class-computes-the-negative-norm-obstruction-by-one-local-cassels-tate-term.md). In the actual label $B[\pi^2]$ the extension has action $1+\varepsilon\chi$. With global lift $\widetilde c$ of $c_f$ after Shapiro, $N\widetilde c=\varepsilon g$. For finite local lifts $l_v$ with projection $(c_f)_v$, write $Nl_v=\varepsilon e_v$. The global lift exists by the locally trivial obstruction and $\Sha^2(D,V)=0$ in the cited proof. Global reciprocity gives the pairing as $-\sum_v\operatorname{inv}_v(e_v\cup u_v)$. Every summand away from $t$ vanishes by unramified norm comparison and local Kummer duality. At $t$, the restriction of $l_v$ to inertia is a coboundary $dL_v$ since $U/D$ splits there. Its primitive modulo $\varepsilon$ differs from $M$ by an invariant array in $W_1[p]$, whose norm vanishes. Thus $e_v|_{I_v}=\chi|_{I_v}\,NM=-\chi|_{I_v}\,T(f)$, as asserted. The primitive faithful class in the cited result realizes $T(f)\ne0$. The complete bilinear map consequently has rank one: $u=Z$ detects this line, while any $u$ with positive strong-place value pairs to zero with every $f$.

The first-variable Selmer space in this pairing is the entire $\operatorname{Sel}_{\pi}(B/D)$, identified with $\operatorname{Sel}_p(E/D)$. The right-kernel theorem for the finite-module Cassels–Tate pairing ([Morgan–Smith, Theorem 1.3 and Proposition 3.6; see also Definition 3.2 and Proposition 3.5 for the dual sequence](https://arxiv.org/pdf/2103.08530)) therefore gives a further equivalence. The restrictions of exactly those $u\in\operatorname{Sel}_p(E/F)$ whose strong-place value lies on the positive line lift to the *usual* dual $\pi^{\vee2}$-Selmer group. Via the integral coinvariant-to-augmentation isomorphism $h^{1/2}-h^{-1/2}$ of the primitive pairing result, this is also a true $\pi^2$-Selmer lift of the same restricted elliptic class in the residual frame for $B$, up to a nonzero scalar. This finite lifting statement for the original $x$ holds without divisibility of its original Weil–Châtelet image.

## The original compact lift and the distinction between the inputs

For every residual $u$ defined over $F$, the unique $c_f$ for $f=\operatorname{res}_D u$ is the diagonal cocycle $\Delta u$. It belongs to $A_1[p]$ as the diagonal norm is $p$. It is killed by $X^{p-2}$. Locally one may take $R=\Delta R_u$ and $P=\Delta P_u$, where $pR_u=P_u$ is the chosen elliptic finite division. Then $NR=pR_u=P_u$ and $T(f)=0$ exactly, even if $u_v$ is a nonzero positive finite class. For $u=\operatorname{res}_F x$ this lift is locally nonfinite in $A_1[p]$ at $t$: its image in $H^1(F_v,A_1)$ is the norm boundary of the elliptic point $P_u$, and the nonzero class $x(t)$ excludes $P_u$ from the local point norm. In contrast the specified faithful $f$ has $NR=0$ with $\widetilde P\ne0$.

There is also an integral Selmer interpretation when $\xi$ is divisible. Take a compact representative $\widehat x$ lifting $x$. For the original faithful point $T_C$ choose its generator so that $\operatorname{res}_C x$ is the $p$-Kummer of $(p/z)T_C$. The compact difference divided by $p$ gives $\gamma=(\operatorname{res}_C\widehat x-(p/z)T_C)/p$ with $\operatorname{cor}_{C/K}\gamma=\widehat x$. Its restriction to $U$ has norm to $D$ equal to $\operatorname{res}_D\widehat x$. Put $W=\operatorname{Res}_{U/D}E$, $X_H=h-1$ and $N_H=\sum h^j$. The two true morphisms $p-N_H:W\to B$ and $X_H:W\to B$ on the source and target of $[p]$ give a commuting square with $[X_H]$, since $X_H(p-N_H)=pX_H$. On $W[p]$ the source arrow is $-N_H$, the negative of the diagonal trace. Applying the target morphism $X_H$ to the compact restriction of $\gamma$ gives an element of the compact Selmer group of $B$ with $X_H$-residue $-\operatorname{res}_D x$. Its usual Weil–Châtelet image is therefore divisible. The unconditional transverse calculation above already accounts for the mixed pairings with all such restricted positive inputs. Detecting the original $\xi$ requires another pairing or another source.