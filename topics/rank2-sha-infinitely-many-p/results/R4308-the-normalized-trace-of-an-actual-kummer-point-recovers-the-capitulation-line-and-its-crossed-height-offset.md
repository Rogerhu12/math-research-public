# R4308 — The normalized trace of an actual Kummer point recovers the capitulation line and its crossed height offset

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-normalized-trace-of-an-actual-kummer-point-recovers-the-capitulation-line-and-its-crossed-height-offset.md)。以下保留全部证明正文。

# The normalized trace of an actual Kummer point recovers the capitulation line and its crossed height offset

Fix a split nonanomalous prime and an imaginary Heegner field $M$ as in [the first point-norm dichotomy](../notes/2026-12-14-a-one-factor-bound-for-actual-anticyclotomic-point-norms-and-the-exact-dichotomy-for-capitulation-of-the-original-usual-primary.md). The same dichotomy holds for the $389\mathrm a1$ centers of [the two Heegner directions](../notes/2026-12-14-exactly-two-heegner-directions-carry-point-norms-and-the-common-mixed-height-radical-is-the-original-usual-tate-module.md): its proof uses the split-level weight-two high-character Heegner theorem, ordinary control, rank one of the generic compact Selmer line, and the cyclic Herbrand quotient. These hypotheses hold for a prime level split in $M$ and large ordinary $p$ with no residual exceptional invariants. Write $F_n$ for the reflection field, $N=p^n$, $W=E(\mathbf Q)\otimes\mathbf Z_p$, and $\mathcal T_n=\operatorname{Tr}_{F_n/\mathbf Q}(E(F_n)\otimes\mathbf Z_p)$. Remove the finitely many old prime exceptions, in particular rational $p$-torsion and the rational primary of the rank-one companion $A=E^{\epsilon_M}$.

There is a canonical marked trace
$$
 t_n(u)=\frac{\operatorname{Tr}_{F_n/\mathbf Q} V_n}{N}\pmod{\mathcal T_n}\in W/\mathcal T_n,\qquad
        \operatorname{res}_{F_n}u=\kappa_N(V_n),                         \tag{1}
$$
for any $u\in\operatorname{Sel}_{N}(E/\mathbf Q)$ whose usual torsor image dies over $F_n$. The division in (1) takes place in the actual point lattice. The trace on a Kummer point $\kappa_N(P)$ returns $P$ modulo the actual norm image. If $u$ admits an ordinary first-order lift as in [the affine torsor construction](../notes/2026-12-14-the-original-pure-second-height-is-the-full-precision-cassels-tate-pairing-of-two-affine-torsors-on-the-actual-heegner-tower.md), then
$$
                       D\phi_* Z_n(u)=2\delta_{n,E}(t_n(u)).            \tag{2}
$$

In case II, let $s_0$ generate over $\mathbf Q_p$ the bottom line of norm-compatible ordinary Selmer classes. Its projection to the original $V_p\Sha(E/\mathbf Q)$ is nonzero. After a fixed integral scaling,
$$
           t_n(s_0\bmod N)=0,\qquad Z_n(s_0)=0
                       \quad\text{for every }n .                        \tag{3}
$$
More intrinsically, within the inverse image in the original rational Selmer group of that one-dimensional Tate–Shafarevich line, $s_0$ spans the unique complementary line on which (1) vanishes at all levels after fixed scaling.

Suppose also that this $M$ is a center with $\lambda_M\ne0$ in an admissible $389\mathrm a1$ pair. Choose its second height $\lambda_H$ independent on $W_{\mathbf Q_p}$. Take a primitive $P^0\in\ker(\lambda_M|W)$ and let $u_0$ denote the unique lift of the usual image of $s_0$ to the common radical of both heights. There is an exact comparison at all levels:
$$
 \begin{split}
 c&=\lambda_H(s_0)/\lambda_H(P^0),\qquad u_0=s_0-cP^0,\\
 Z_n(u_0)&=-2c\,Z_n^{\,\mathrm{inv}}(P^0).
 \end{split}                                                            \tag{4}
$$
The last equality is on actual usual torsors after one fixed scaling of the input and scalar to clear denominators; $Z_n^{\,\mathrm{inv}}$ is the uniquely marked invariant class of [the full dihedral-invariant primary](../notes/2026-12-14-the-full-dihedral-invariant-usual-primary-of-the-rank-one-companion-is-exactly-the-actual-point-trace-quotient-killed-by-one-height.md). If $c\ne0$, the reduced orders of the affine torsors in (4) are $p^{n-O(1)}$. If $c=0$, every one of them is zero. The known nonzero denominator in (4) arises from the height of the actual point $P^0$. The numerator evaluates that same second height on the genuine primitive Selmer line.

## Computing the trace before taking a torsor quotient

Choose $V_n$ modulo $N$ using the ordinary Kummer sequence over $F_n$. Trace of its Kummer class is $Nu=0$, so $\operatorname{Tr}V_n$ is divisible by $N$ in the bottom lattice. Changing $V_n$ by $N$ times a point changes (1) only by an actual norm. To identify its image, let $R=\operatorname{Res}_{F_n/\mathbf Q}E$, $J=\ker(\operatorname{Tr}:R\to E)$ and $\operatorname{diag}:E[N]\to J[N]$. This diagonal lands in $J$ because $[F_n:\mathbf Q]=N$. Send a cocycle for $u$ diagonally into $R[N]$. Under Shapiro its Kummer point is $V_n$. Choose a geometric point $V'$ of $R$ whose coboundary is the diagonal cocycle; its $N$-multiple can be taken to represent the given $V_n$. Adding a rational point of $R$ changes this multiple by an $N$-multiple. Since the trace of the cocycle is zero, $\operatorname{Tr}V'$ is rational. Its multiple by $N$ is $\operatorname{Tr}V_n$. In $H^1(\mathbf Q,J)$ the diagonal class therefore equals $\delta_{n,E}(t_n(u))$. The same calculation applies to completed points by taking their residues at exponent $N$. Applying $D\phi$ to the finite affine table $a_1-ja$ gives the constant tuple $2u$, proving (2). Local surjectivity of the point trace makes these torsors ordinary locally trivial.

## The actual representatives on the escaping Selmer line

Use the construction in the proof of the point-norm dichotomy. Trace-compatible integral Selmer classes $s_n$ may be chosen whose images $a_n$ in $T_p\Sha(E/M_n)$ are invariant under the full cyclic group and have $a_0\ne0$. In fact all the $T_p\Sha(E/M_n)$ are killed, as modules for cyclic translation, by the same $\omega_b=\gamma^{p^b}-1$ for fixed $b$. Multiplying a suitable norm-compatible Selmer generator by the old norm $1+\gamma+\cdots+\gamma^{p^b-1}$ selects its trivial rational constituent without killing its bottom image. Reflection averaging preserves $a_0$ since the complementary original twist has finite usual primary. Thus we may choose all $s_n$ reflection-invariant, by the same choice of compatible reflections fixing the $F_n$. By quadratic descent they give classes over $F_n$ whose trace to $\mathbf Q$ is $s_0$.

In the compact Selmer group at level $n$ we have
$$
 V_n=\operatorname{res}s_0-Ns_n
           =\left(\sum_{\sigma\in\operatorname{Gal}(M_n/M)}\sigma-N\right)s_n
                  \in E(F_n)\otimes\mathbf Z_p .                         \tag{5}
$$
Indeed $\operatorname{res}a_0=Na_n$ by cyclic invariance. Hence the difference is an actual point Kummer class by the exact compact Kummer sequence, and the reflection fixes it. The trace of (5) is exactly zero. Modulo $N$ this same point represents $\operatorname{res}s_0$, proving the first identity of (3). Norm-compatible Selmer classes lift to the first-order ordinary complex: equivalently use the usual identification of Iwasawa cochains with corestriction limits, then factor the group ring by the first-order character. The trace-compatible system is already part of the compact ordinary Selmer module in the cited dichotomy. Alternatively at each exponent use Shapiro and the quotient of the cyclic group ring sending its generator to $1+X$ modulo $(N,X^2)$. Its augmentation is $s_0\bmod N$. As $\phi_*$ is injective on the actual companion primary, (2) implies $Z_n(s_0)=0$.

Two rational lifts of the same vector of $V_p\Sha(E/\mathbf Q)$ differ by an actual rational point vector $P$. After fixed scaling the trace (1) of their difference is $P\bmod\mathcal T_n$. In case II these images can vanish for every $n$ only for $P=0$, because $\mathcal T_n\subset p^{n-C}W$ independently of $n$. This proves the claimed uniqueness. Finally $s_0$ lies in the kernel of its own first height, since it lifts through the whole ordinary tower. Its correction to lie in the second height kernel is therefore the displayed multiple of $P^0$, whose second height is nonzero. Additivity, (3), and the exact point normalization $Z_n(\kappa P^0)=2Z_n^{\,\mathrm{inv}}(P^0)$ prove (4).

## Comparing two actual point representatives of one capitulating class

There is a further compatibility when the same original usual Tate–Shafarevich line is in case II for both fields of such a pair. Scale its two bottom primitive lifts $s_0^{(i)}$ to project to the same nonzero integral Tate–Shafarevich class, and choose their norm-compatible systems as in (5). Write $J_n=M_nH_n$ and identify all restrictions there. Then
$$
 R_n=\operatorname{res}s_n^{(1)}-\operatorname{res}s_n^{(2)}
                          \in E(J_n)\otimes\mathbf Z_p .                 \tag{6}
$$
To check this claim, multiply the difference of its two Tate–Shafarevich images by $N$. The products agree because both equal the restriction of the original common bottom image. The Tate module on $J_n$ has no $\mathbf Z_p$-torsion. Thus (6) is a true point. Let $D_n$ be any cyclic mixed degree-$N$ subfield over $L$ such that the fixing subgroup in $C_N^2$ projects bijectively to each coordinate. Then
$$
         \operatorname{Tr}_{J_n/D_n}R_n=s_0^{(1)}-s_0^{(2)}
                                \ \in E(\mathbf Q)\otimes\mathbf Z_p.     \tag{7}
$$
On each pure summand the trace runs once over its own complete axis, proving the formula. The right side is a rational point vector by the chosen common usual image. This is a norm from the full rectangle **to** each such mixed field, while the point-norm upper bound for noncoordinate heights measures norms **from** the mixed field to the biquadratic bottom. Applying both traces introduces the actual degree $N$. Thus (7) does not force the two primitive lifts to coincide. An independent estimate on the former relative norms or a nonzero evaluation of the numerator in (4) would provide additional information on the original line.
