# R1272 — E24 的完整三位 Brauer 判据落在固定六次数域

**已证明。** 固定秩至少二的曲线 $E_{24}$。对每个充分大的、在 $\mathbf Q(\sqrt{-3})$ 中惰的素数 $p$，完整两槽和实际 Weil 根给一个普通类 $H_p\in\operatorname{Br}(\mathbf Q((2/3)^{1/6}))[p^3]$。取正实六次根。此类的阶与指定原局部符号完全相同。上层 $m\ge3$ 只差一个符号；找到无穷多个不同 $p$ 使 $H_p\ne0$ 即给整个通常主部有限。这一无穷非零仍待证明。固定单位比较给同一条支持线上的另一个类，实际原比例尚未知。

会话 Astra-rank2-Sha-405cb21f-20261207。根代理逐段独立审核了两槽、先解扭再余限制、全部惰素的六处支持、整体范数递降、外迹的两坐标以及固定单位比较。以下保留完整证明。

Let $K=\mathbf Q(\omega)$, $\delta=\sqrt{-3}$, $\omega=(-1+\delta)/2$ and $\zeta_6=(1+\delta)/2$. Use the fixed rational curve $E_{24}:y^2=x^3+24$ of rank at least two and the rationally $3$-isogenous curve $E':y^2=x^3-648$. The function $U\in\mathbf Q(E')^\times$ is the complete original unit of [complete all-inert R1258 calculation](../notes/2026-12-07-the-complete-rational-e24-coupling-on-all-inert-primes.md). It includes all the primitive $72$-marks, satisfies $U(O)=1$, $U(-P)=U(P)^{-1}$ and $N_{[2]}U=1$. Use $W=y^2/x^3$ and $h=(9-8W)(1-W)/W$, the fixed rational function of [R1268](../results/R1268-complete-e24-pairings-a-fixed-cubic-flex-and-one-global-k2-class.md). Its divisor is supported on $E'[2]+E'[\delta]$ and $N_{[2]}h=1$. Let $R$ be the cubic flex of that result, so $h(-R)=h(R)=1$. Put
$$
 t=3x_R/y_R,\qquad t^6=2/3,\qquad D=K(t),\qquad F=\mathbf Q(t).
$$
Choose the archimedean embedding with positive real $t$. The scaling $(x,y)\mapsto(t^2x,t^3y)$ sends $R$ to $(12,36)$ on $y^2=x^3-432$. Thus $R$ is real and $K(R)=D$. The valuation of $2/3$ at $(2)$ in $K$ is one. It follows that $G=\operatorname{Gal}(D/K)$ is cyclic of order six with $\chi(g)=g(t)/t$, and that $gR=[\chi(g)]R$. Choose $\tau$ with $\chi(\tau)=\zeta_6$ and write $c$ for complex conjugation at the chosen embedding. We have $c\tau c=\tau^{-1}$ and $F=D^{\langle c\rangle}$. Its signature is $(2,2)$.

For every sufficiently large prime $p$ inert in $K$, we construct an ordinary class
$$
                       H_p\in\operatorname{Br}(F)[p^3].
$$
At the marked ray in R1268 its additive order is exactly that of the complete original symbol there at $m=k=3$. On all these inert primes, $H_p\ne0$ implies that the entire usual $\Sha(E_{24}/\mathbf Q)[p^\infty]$ is finite. Infinitude of primes with $H_p\ne0$ remains open.

## Two elliptic entries and the global support

Set $q=p^2$, $M=q-1$, $\mathcal O=\mathcal O_{K,p}$. Fix compatible primitive $P_m\in E'[p^m]$ with $[p]P_{m+1}=P_m$, put $S=P_1$ and $\zeta_m=e_{p^m}(P_m,\omega P_m)$. The two arguments form a basis over $\mathbf Z/p^m$ since $p$ is inert, so $\zeta_m$ is primitive and $\zeta_{m-1}=\zeta_m^p$. Let $J_m=D K(E'[p^m])$ and $B_m=D(\mu_{p^m})$. Write $\widetilde\gamma$ for the Teichmüller lift of $\gamma\in\mathbf F_q^\times$. Before taking local invariants use the actual symbol
$$
 \mathcal B_{m,k}(R)=\frac1M\sum_{\gamma\in\mathbf F_q^\times}
   \widetilde\gamma^{-1}\operatorname{Cor}_{J_m/B_m}
      \{h(P_m-R),U([\gamma]S)\}
 \quad\text{in }(K_2^M(B_m)/p^k)\otimes\mathcal O,\quad 1\le k\le m.
$$
This is the direct side of the final formula of R1268. In its closed-point expression the factor $2592$ on the direct side cancels the $1/2592$ outside. We take the entire $U$ in the second entry at every prime.

Every Frobenius in $D/\mathbf Q$ at such an inert prime is a reflection $\tau^j c$. Its square is one, so the unique $K$-prime over $p$ splits into six places in $D$, with completions $K_p$. The CM group at the inert prime is Lubin–Tate, with inertia surjecting onto $(\mathcal O_K/p^m)^\times$ on $E'[p^m]$. Thus $K(E'[p^m])$ and $D$ are disjoint over $K$. In the original ray the marked Frobenius is $c$ because it fixes $R,t$ and is nontrivial on $K$.

Both entries in each direct term are global units for all sufficiently large such $p$. At residue characteristic different from $p$, the nonzero $p$-parts of $P_m$ and $[\gamma]S$ survive reduction and avoid the prime-to-$p$ divisors of $h(P-R)$ and $U(P)$, respectively. At $2,3$ work after a finite extension of good reduction, which exists since $j=0$. The generic vertical valuations of $h$ and $U$ on the good fibre are zero: under $[2]$ the constant vertical valuation is multiplied by four, while both norms are one. The shifted argument still has nonzero $p$-part. At $p$ the $p$-power torsion reduces to $O$ and the two values reduce to $h(-R)=U(O)=1$. At any finite place away from $p$ the prime-to-residue-characteristic Hilbert symbol of two units is trivial. The local norm-residue isomorphism and $\mu_{p^k}\subset B_m$ give vanishing of every such localization; complex places contribute zero.

For $\lambda\in\mu_6$ one has $h(P_m-[\lambda]R)=h([\lambda^{-1}]P_m-R)$. The automorphism taking $P_m$ to $[\lambda^{-1}]P_m$ fixes $B_m$ because its norm is one. Transfer and relabeling in the full sum give $\mathcal B_{m,k}([\lambda]R)=\lambda\mathcal B_{m,k}(R)$. This is also the $G$-action since $G$ may act trivially on the division field.

Finally R1258 gives, on every sufficiently large inert prime, $s\le\min(v_p y,1+v_p\beta)$ for the complete usual $s=\dim_{\mathbf F_p}\mathrm{Sel}_p(E_{24}/\mathbf Q)$ and the two native integral coordinates $\beta=(x-(1+p)y)/p^2,y$. If the usual primary group is infinite, the rank, its parity and the alternating pairing imply $s\ge4$. The complete $e_\omega U(S)$ is consequently a $p^3$ multiple in the local unit lattice. In applying this implication the two integral coordinates are related to those of the original smoothed global unit by one common unit as in R1258. The $p$-power roots of unity in the first tame field have the norm character, distinct from $\omega$, so logarithm loses no torsion in this component. Every local first entry, including the chosen $h(P_m-R)$, then pairs trivially modulo $p^3$ with the full second projection. Thus a nonzero designated Hilbert value gives the usual finiteness assertion throughout this inert set. The original EDS comparison involving the rational six-torsion endpoint is used only in its specified ray.

## Untwist before corestriction and descend the division depth

Use $\zeta_k=\zeta_m^{p^{m-k}}$ to send $\zeta_k$ to $1$ by a homomorphism $\zeta_k^\vee:\mu_{p^k}\to\mathbf Z/p^k$ over $B_m$. Define $b_{m,k}$ by applying to $\mathcal B_{m,k}$ the composite
$$
 K_2^M(B_m)/p^k \xrightarrow{\sim}H^2(B_m,\mu_{p^k}^{\otimes2})
 \xrightarrow{1\otimes\zeta_k^\vee}H^2(B_m,\mu_{p^k})
 =\operatorname{Br}(B_m)[p^k]\xrightarrow{\operatorname{Cor}_{B_m/D}}
 \operatorname{Br}(D)[p^k],
$$
retaining the external $\mathcal O$. At $v\mid p$ in $D$ there is one place $w$ of $B_m$ above $v$. Indeed the cyclotomic extension is totally ramified over the unramified quadratic field $D_v$. The invariant under local corestriction satisfies $\operatorname{inv}_v(\operatorname{Cor}\alpha)=\operatorname{inv}_w\alpha$. This keeps the whole exponent in the chosen basis even if $p^k\mid[B_m:D]$. The other invariants vanish. The six invariants are unit multiples under $G$, which fixes the chosen roots when extended trivially to the cyclotomic field. Brauer–Hasse–Noether therefore gives
$$
 b_{m,k}\ne0\quad\Longleftrightarrow\quad \mathcal B_{m,k}\ne0
 \quad\Longleftrightarrow\quad
 \operatorname{loc}_{v_0}\mathcal B_{m,k}\ne0
$$
at any chosen $p$-place (using the unique lift). This equivalence also applies to each multiple of the elements, hence preserves their order. In fact the supported $\chi$-part of $(\operatorname{Br}(D)[p^k])\otimes\mathcal O$ is one free $\mathcal O/p^k$ line. The invariant description is the sum-zero submodule of the regular six-place permutation module, $6$ is a unit, and $\chi$ is nontrivial. Normalize a basis $e_{p,k}$ by the invariant at $v_0$ after identifying $a/p^k$ with $a\bmod p^k$. Write $b_{m,k}=z_{m,k}e_{p,k}$.

Fix $m>k$. The second entry is already in $J_{m-1}$. Over this field the $p^2$ conjugates of $P_m$ are precisely $P_m+A$ with $A\in E'[p]$, by full CM inertia. Corestriction and the projection formula replace $h(P_m-R)$ by a constant times $h(P_{m-1}-[p]R)$. Indeed $[p]_*\operatorname{div} h=\operatorname{div} h$: on the indicated order-six group $p\equiv-1\bmod6$ and $h$ is even. The constant is defined over the base of $h$ by the norm identity on the whole curve. Its contribution vanishes in the next corestriction, since the norm-one subgroup over $B_{m-1}$ contains $[-1]$ and $U([\gamma]S)U(-[\gamma]S)=1$. Because $[p]R=-R$, the scaling rule at $\lambda=-1$ gives
$$
 \operatorname{Cor}_{B_m/B_{m-1}}\mathcal B_{m,k}(R)
     =-\mathcal B_{m-1,k}(R),\qquad
 b_{m,k}=(-1)^{m-k}b_{k,k}.
$$
Here the same $\zeta_k$ is already in $B_{m-1}$, so untwisting commutes with this transfer. At fixed $m$ the Hilbert exponent at $k$ reduces to that at $k-1$, via the compatible roots and Teichmüller scalars. There is a single $z_p\in\mathcal O$ with $z_p\bmod p^k=(-1)^k z_{k,k}$. At $k=3$ all the admissible $m$ give precisely the same zero test as $m=3$.

## Descent to ordinary coefficients in the sextic field

Changing $P_m$ to $[a]P_m$ for a unit $a\bmod p^m$ gives $g_a\mathcal B_{m,k}$ with root $g_a\zeta_m$, for the corresponding $g_a\in\operatorname{Gal}(J_m/D)$. Untwisting commutes with this simultaneous change and final corestriction to $D$ is invariant. Thus the resulting $b_{m,k}$ is independent of the primitive generator. Choose compatible primitive $P_m\in E'(\mathbf R)[p^m]$. They exist in the real identity circle and generate as $\mathcal O_K/p^m$-module since $p$ is inert. Now $cP_m=P_m$, $cR=R$, and
$$
 c\zeta_m=e_{p^m}(P_m,\bar\omega P_m)=\zeta_m^{-1}.
$$
Write $\sigma$ for conjugation on external coefficients only. The rationality of $h,U$ and the substitution $\gamma\mapsto\gamma^p$ in the full sum give $c\mathcal B_{m,k}=\sigma\mathcal B_{m,k}$. The change of Weil root in the untwist therefore gives $c b_{m,k}=-\sigma b_{m,k}$.

Take $\ell(x)=\tfrac12\operatorname{Tr}_{K_p/\mathbf Q_p}(x/\delta)$. It is integral and $\ell\sigma=-\ell$. Hence $d_{m,k}=\ell(b_{m,k})$ is an ordinary $c$-invariant class in $\operatorname{Br}(D)[p^k]$. Put
$$
 H_{m,k}=\operatorname{Cor}_{D/F}d_{m,k},\qquad H_p=H_{3,3}.
$$
Its restriction to $D$ is $2d_{m,k}$. Starting with exponent $z$ at a selected place, the six exponents of $d_{m,k}$ are $\ell(\zeta_6^{-a}z)$ for $0\le a<6$. If $z=A+B\delta$, the first two are $B$ and $(B-A)/2$. They separate $\mathcal O/p^k$, since $2,3$ are units. Consequently $H_{m,k}$ has exactly the same order as $b_{m,k}$, including every digit of the original symbol.

One can also read it at a single labeled place. For Frobenius $\tau^j c$ fixing that place put $\lambda=\zeta_6^j$. Its physical action on $b_{m,k}$ is $-\bar\lambda\,\sigma b_{m,k}$. Local invariants are invariant under the local field automorphism, so $\sigma z=-\lambda z$. The two conjugacy classes of reflections have representatives $j=0,1$. The exponent then lies in $\delta\mathbf Z_p\bmod p^k$ or $\zeta_6^{-2}\mathbf Z_p\bmod p^k$ respectively; $\ell$ is a unit coordinate on each. On passing to $F$ the sum of the one or two equal $d$-invariants over the place changes the chosen exponent by a unit. Both $F$ and the coefficient group $\mathbf Z/p^3$ now have the stated uniform choices.

## A fixed unit and an integral comparison in the same six-place line

Put
$$
 u=\frac{1-t}{1+t},\qquad v=u^3\frac{1+t^3}{1-t^3}.
$$
Outside $3$, the two integral elements $1-t,1+t$ divide the unit $1-t^6=1/3$. At $3$ their valuations agree because $t$ has negative valuation. Thus $u$ is an everywhere finite unit. From $N_{\langle\tau^2\rangle}u=(1-t^3)/(1+t^3)$ we get $\tau^3v=v^{-1}$ and $N_{\langle\tau^2\rangle}v=1$. It is a unit and $0<v<1$ in the real embedding, since $0<u<(1-t^3)/(1+t^3)<1$. Its rational unit tensor consequently lies entirely in the two primitive characters $\chi,\chi^{-1}$ and is nonzero.

Let $e_\chi=6^{-1}\sum_{g\in G}\chi(g)^{-1}g$, using additive notation on tensors of units. At a place with reflection $c$, physical conjugation and its action on $\tau$ give $(1+c)e_\chi v=v$. Take the cyclic degree $p^k$ subfield of $\mathbf Q(\mu_{p^{k+1}})$, extended to $D$. It remains of that degree by ramification at $p$. Use the wild cyclotomic generator $1+p$ to normalize the cyclic character. The cyclic algebra evaluated on $e_\chi v$, defined by external linearity, has no invariants away from $p$ since that extension is unramified there and the entries are units. At the selected place local reciprocity and the preceding local norm identity give its exponent
$$
                  \pm F_p(v),\qquad F_p(v)=\frac{\log_p(v)}{\log_p(1+p)}.
$$
The sign is fixed by the Artin orientation. This number is nonzero in $\mathbf Z_p$ since $v\in\mathbf Q_p^\times$ at this place and $v$ is not torsion. Its reduction at a specified finite depth may vanish.

This calculation gives the full lattice contributed by global units to this cyclotomic comparison. By Dirichlet's unit theorem the real logarithmic representation is the sum-zero hyperplane on six complex places, regularly permuted by $G$. Its primitive rational component has dimension two. The unit tensors of $v,\tau v$ span it over $\mathbf Q$, because $v\ne0$ in this component and $\tau$ has irreducible minimal polynomial $X^2-X+1$. They therefore generate a lattice of fixed finite index in the primitive unit lattice. After excluding primes dividing that index, $6$, and the torsion order, the full $\chi$-projected lattice is $\mathcal O e_\chi v$. The image of its cyclic algebras in the supported Brauer line is exactly $(F_p(v))e_{p,k}$.

There is also a comparison before untwisting, in precisely the field of $\mathcal B_{m,k}$. Form $\{\zeta_m,e_\chi v\}$ with external linearity. A $p^k$-th root of $\zeta_m$ is $\zeta_{m+k}$, giving $B_m(\zeta_{m+k})/B_m$. For a conjugate unit $w$ occurring in $e_\chi v$, put $a=N_{D_{v_0}/\mathbf Q_p}w$. The local norm to $\mathbf Q_p$ from $B_m$ is $a^e$, where $e=(p-1)p^{m-1}$. It lies in $1+p^m\mathbf Z_p$. Cyclotomic reciprocity gives exponent $\pm(a^e-1)/p^m\bmod p^k$ in the root $\zeta_k$. The inverse reciprocity orientation changes just the sign, since $2m\ge m+k$. Exponentiating $e\log_p a$ gives
$$
 \frac{a^e-1}{p^m}\equiv\frac{p-1}{p}\log_p a\pmod {p^k};
$$
the terms of order $n\ge2$ have valuation at least $nm-v_p(n!)\ge2m$. After applying the same unit projector and local norm, the exact exponent is therefore $\pm(p-1)\log_p(v)/p$. Its other invariants obey the six-place support and character rule. The ratio to the previous cyclic-algebra normalization is the unit $(p-1)\log_p(1+p)/p$. This is a symbol with a different first and second entry on the same full output line.

For another reflection at the selected $p$-place, choose a fixed unit $w$ as follows. For $\tau^{2a}c$ use $w=\tau^a v$ and for $\tau^{2a+1}c$ use $w=\tau^a(v\,\tau v)$. Each is fixed by that reflection; $1+\tau$ is invertible on the primitive rational component, so these are all nontorsion. Moreover $1+\zeta_6$ has norm three, hence all choices give the same full projected unit lattice for $p>3$. In either case $(1+\operatorname{Frob}_{v_0})e_\chi w=w$. All preceding comparison exponents hold with $w$ at that place. There are only finitely many fixed choices. The [prescribed-prime bounded-depth theorem R1239](../results/R1239-bounded-depth-of-fixed-algebraic-logarithms-on-prescribed-primes.md) applies simultaneously to their embeddings. For every $\varepsilon>0$ it gives a finite depth bound outside an exceptional set of upper density at most $\varepsilon$, with the bound allowed to depend on the fixed inputs and $\varepsilon$. It thus also applies on positive-density subsets of the allowed inert primes and of the original Frobenius class. It supplies no prescribed depth three and no equality of the actual elliptic symbol with a cyclic algebra of these fixed units. The remaining sufficient statement on the fixed curve is the infinitude of $p$ with the actual $H_p\ne0$, equivalently $v_p(z_p)<3$.
