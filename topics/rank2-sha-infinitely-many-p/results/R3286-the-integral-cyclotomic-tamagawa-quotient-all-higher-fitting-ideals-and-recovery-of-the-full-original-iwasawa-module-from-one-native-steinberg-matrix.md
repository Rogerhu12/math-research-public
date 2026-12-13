# R3286 — The integral cyclotomic Tamagawa quotient, all higher Fitting ideals and recovery of the full original Iwasawa module from one native Steinberg matrix

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-integral-cyclotomic-tamagawa-quotient-all-higher-fitting-ideals-and-recovery-of-the-full-original-iwasawa-module-from-one-native-steinberg-matrix.md)。以下保留全部证明正文。

# The integral cyclotomic Tamagawa quotient, all higher Fitting ideals and recovery of the full original Iwasawa module from one native Steinberg matrix

Let $E:y^2=x^3+225$, let $p$ be a sufficiently large ordinary prime split in the CM field, and let $g$ be one of the genuine ordinary weight-two forms having coefficient ring $\mathbf Z_p$ at the chosen place in the [simultaneous signed construction](../notes/2026-12-13-simultaneous-rank-one-modular-visibility-over-the-rationals-of-the-entire-original-usual-sha-at-any-finite-depth.md). The full lattices are identified modulo $p^a$, including the ordinary line. Each new prime $v$ is inert in the CM field, has $v_p(v+1)=a$, and has Steinberg monodromy of exact depth $a$. Put $Q_+=\{v:U_v(g)=+1\}$ and $k=|Q_+|$. Take $a>\mu_E$, where $\mu_E$ is the primitive ordinary cyclotomic invariant of $E$ on the trivial Teichmüller component. In particular every $a\ge2$ is allowed by the [integral transfer theorem](../notes/2026-12-13-deep-congruences-transfer-the-integral-cyclotomic-main-conjecture-from-the-original-cm-curve-to-every-simultaneously-raised-ordinary-form.md).

Write $\Lambda=\mathbf Z_p[[\gamma-1]]$ for the algebra of the cyclotomic $\mathbf Z_p$-extension, where $\gamma$ corresponds to $1+p$. Define
$$
 P=p^{a-1},\qquad W=\gamma^P-1,\qquad I=(p^a,W),\qquad R=\Lambda/(p^a).
$$
Write $X_g,X_E$ for the primitive ordinary dual Selmer modules over the infinite layer and $\mathcal L_g,\mathcal L_E$ for their canonical-period analytic generators. All Selmer groups at the base of the tower use the usual conditions; at $p$ these agree with the ordinary condition here. Residual irreducibility, nonanomalous good ordinary reduction and prime-to-$p$ old Tamagawa factors hold in this setup. For nonanomalous reduction, $E$ has a rational point of order three and a split ordinary prime $p$ is $1\bmod3$, so $a_p\not=1$ and for large $p$ Hasse excludes any other $a_p\equiv1\bmod p$.

There is a $\Lambda$-surjection
$$
             \operatorname{Ext}^1_\Lambda(X_g,\Lambda)
                    \longrightarrow (\Lambda/I)^k.                         \tag{1}
$$
In (1) a group-action involution can be applied to both sides according to the convention for the Pontryagin dual; $I$ is unchanged by it. In particular for $0\le j<k$ one has the actual ideal inclusions
$$
           \operatorname{Fitt}_{\Lambda,j}(X_g)\subset I^{k-j},
                         \qquad \mathcal L_g\in I^k.                          \tag{2}
$$
These hold independently of the usual rank or Selmer group of $g$. They hold in the full integral power-series ring, also at the finitely many characters where a central interpolation value might vanish.

When $\operatorname{Sel}(\mathbf Q,A_g)=0$, with $A_g=V_g/T_g$, the following stronger descriptions hold. There is a minimal square presentation of $X_g$ of size $k$, in which the matrix is
$$
              M=p^a{\bf 1}_k+W B,\qquad B\in M_k(\Lambda).
                                                                            \tag{3}
$$
For this same matrix one has
$$
               \operatorname{coker}_R(\bar B)\simeq X_E/p^aX_E.             \tag{4}
$$
Thus its divided matrix presents the entire original primitive Iwasawa module at this precision. In particular $\det\bar B$ generates the original analytic ideal modulo $p^a$. The same description recovers every higher Fitting ideal of the old truncated module using just the minors of $\bar B$. Neither multiplication by $W$ nor passage to the determinant is implicit in (4).

Put $s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$. One can take $k=s$ positive markers whose evaluations give a basis of the dual of this residual group and obtain $\operatorname{Sel}(\mathbf Q,A_g)=0$. On any such minimal native branch $B$ has all entries in $(p,\gamma-1)$. For every finite extension of $\mathbf Q_p$ and $x$ in its ring of integers with $v_p(x-1)>0$, the following is one consequence:
$$
 v_p(x^P-1)+\min(1,v_p(x-1))>a
       \quad\Longrightarrow\quad v_p\bigl(\mathcal L_g(\gamma=x)\bigr)=ak. \tag{5}
$$
Valuations are normalized by $v_p(p)=1$, with the usual convention at zero. This includes the entire disc $v_p(x-1)>1/2$ for $p\ge5$, and every $x=\zeta(1+p)^u$ with $\zeta^P=1$, $u\in\mathbf Z_p$. Moreover on each translated integral group ring $\gamma\mapsto(1+p)^u\sigma$ with $\sigma$ generating the cyclic group of order $P$, the image of $\mathcal L_g$ is $p^{ak}$ times a unit. The last claim is a statement about coefficients in a nonsemisimple integral group ring. These conclusions address the raised form; $s$ may still depend on $p$.

## The completely split layer and the finite local group

Let $F$ have degree $P$ in the cyclotomic tower and write $S=\mathbf Z_p[\operatorname{Gal}(F/\mathbf Q)]=\Lambda/(W)$. Each new prime splits completely in $F$, since its principal unit part is $-v\equiv1\bmod p^a$. In the infinite tower above any one of these primes the local extension is the unramified $\mathbf Z_p$-extension. Its residue absolute Galois group has pro-order prime to $p$.

Temporarily twist $A_g$ by a continuous scalar character $\eta:\Gamma\to1+p\mathbf Z_p$. It is unramified at $v$ and $\eta(v)\equiv1\bmod p^a$. At $v$ put $\epsilon=U_v(g)$ and use a Steinberg lattice in which a generator of tame pro-$p$ inertia has increment a unit times $p^a$ from the quotient line to the subline. Frobenius before twisting acts on the subline by $\epsilon v$ and on the quotient by $\epsilon$. The inertia invariants in $A=A_g(\eta)$ are an extension of a cyclic group of order $p^a$ by the divisible subline. On the finite quotient Frobenius acts by $\epsilon\eta(v)$. If the subline eigenvalue $\epsilon v\eta(v)$ differs from $1$, $F_v-1$ maps the divisible subline onto itself. Consequently
$$
             H^1_{\rm ur}(\mathbf Q_v,A)
                   \simeq(\mathbf Z/p^a)/(\epsilon\eta(v)-1).
$$
The singular quotient injects in $H^1(I_v,A)^{F_v}$, where the rank-one divisible coinvariant has Frobenius eigenvalue $\epsilon\eta(v)/v$. This rank-one calculation follows by taking $A/(\tau-1)A$ and including the inverse cyclotomic action on tame inertia. For $\epsilon=+1$ this eigenvalue is $-1\bmod p$, so the singular term is zero. Thus $H^1(\mathbf Q_v,A)=\mathbf Z/p^a$ at every positive marker. These unramified classes vanish on restriction to the infinite unramified local tower. The usual finite rational-vector-space condition has zero image in $H^1(\mathbf Q_v,A)$, since here $\epsilon v\eta(v)\ne1$. For $\eta=1$ that inequality always holds. For $\epsilon=-1$ the unramified group is zero. Singular restrictions then have no kernel in passage to the infinite tower, since the inertia group stays the same.

It follows that the sum of all positive local targets over $F$ is $(S/p^a)^k$ as an actual permutation module. Each prime of $F$ lies over a completely split prime, so the action on its local factor has trivial stabilizer in $\operatorname{Gal}(F/\mathbf Q)$. The argument at positive places uses the entire local group, a point needed for a global quotient below.

## Global surjectivity on the local factors

Write $\mathcal S_\infty(A)$ for the infinite ordinary Selmer group. First choose $\eta$ so that the $\Gamma^P$-invariants of both $\mathcal S_\infty(A_g(\eta))$ and $\mathcal S_\infty(A_g^*(1)(\eta^{-1}))$ are finite. The untwisted modules are cotorsion (the representation is self-dual up to its Tate pairing), and Weierstrass preparation excludes only finitely many scalar twists for this one finite layer. Also avoid the finitely many exceptional local rational eigenvalues at the finite set of places used. Global residual invariants over the infinite tower are zero: the residual CM representation stays absolutely irreducible over this pro-$p$ cyclotomic field. Thus restriction identifies finite global cohomology with the invariants of infinite global cohomology in degree one, for the common finite ramification set.

At finite level use finite Bloch--Kato conditions away from $p$ and, at $p$, the ordinary condition given by passage to the unramified quotient line before twisting. Its orthogonal rational condition is the corresponding opposite ordinary condition by local duality and the self-duality of the ordinary filtration. One may equivalently use the images of $H^1(F_w,V^+)$ at $p$: the residual Frobenius on the quotient is not $1$, and its Cartier-dual counterpart has the same nonanomalous property. Thus the quotient-line invariants and the $H^2$ of the positive lattice vanish locally, also after these scalar twists, and propagation to the discrete module gives the ordinary kernel. Away from $p$ the finite rational conditions are orthogonal under local Tate duality. The compact dual Selmer group for these finite local conditions is zero. Indeed its lattice cohomology is torsion-free globally, by the vanishing of residual invariants. If it had positive rank, dividing a nonzero rational class by all powers of $p$ and passing to the dual discrete module would produce an infinite divisible subgroup of the finite-layer dual Selmer group. The latter injects into the selected finite group of infinite-layer invariants: all finite local conditions propagate into the infinite ordinary ones, and global restriction is injective. This proves the required compact vanishing.

Poitou--Tate with the discrete finite-level Selmer condition now makes the global-to-local map onto its local quotients surjective. In particular arbitrary classes in the positive groups computed above can be prescribed with zero quotient at all other places. The resulting global classes restrict into $\mathcal S_\infty(A)$, since the positive local classes vanish locally at infinity. Conversely localization on the entire $\mathcal S_\infty(A)^{\Gamma^P}$, via the finite global preimage, takes values in exactly those finite positive groups. Hence there is an $S$-linear surjection
$$
       \mathcal S_\infty(A_g(\eta))^{\Gamma^P}
                             \twoheadrightarrow (S/p^a)^k.                 \tag{6}
$$
This is stronger than a bound on the order of the finite group.

By [Skinner, Propositions 2.3.2--2.3.3 and Lemma 2.3.4](https://msp.org/pjm/2016/283-1/pjm-v283-n1-p10-p.pdf) the primitive dual has no nonzero finite submodule. Consequently it has projective dimension at most one over the regular local ring $\Lambda$, and a square free presentation because it is torsion. This statement is also preserved by scalar twisting. Give the twisted dual such a presentation with matrix $M_\eta$. Modulo $W$, its cokernel is finite by the choice of $\eta$, so the square matrix specializes to an isomorphism over $\mathbf Q_p\otimes S$. The Pontryagin dual of this finite cokernel is the cokernel of the transposed matrix over $S$, up to inversion of the group action: use the perfect integral pairing on $S$ extracting the coefficient of the identity in a product, and the exact sequence $S\to\mathbf Q_p\otimes S\to(\mathbf Q_p/\mathbf Z_p)\otimes S$. This identifies the source of (6) with the reduction modulo $W$ of the integral Iwasawa adjoint. Composing with the projection from the adjoint itself proves (1) after untwisting. Indeed $I$ is invariant under all these scalar twists, as $(1+pz)^P\equiv1\bmod p^a$; twisting its cyclic quotient or applying inversion gives an isomorphic $\Lambda$-module. Fitting ideals increase under surjections, the minors of a square matrix and its transpose agree, and $\operatorname{Fitt}_j((\Lambda/I)^k)=I^{k-j}$ for $j<k$. The transferred integral main conjecture gives (2) for the analytic generator.

## The matrix when the base Selmer group vanishes

Suppose now $\operatorname{Sel}(\mathbf Q,A_g)=0$ and take $\eta=1$. Then $\operatorname{Sel}(F,A_g)=0$. To check descent, any invariant finite Selmer class over $F$ comes by global restriction from $\mathbf Q$. At new primes there is no local change because they split completely. At good primes different from $p$ the unramified discrete cohomology vanishes, and restriction on singular classes is injective since the extension is unramified. At the old bad primes the component groups have trivial $p$-part, so the same unramified-kernel assertion holds (the old inertial type is fixed, finite of order prime to $p$ and without invariants for this curve). At $p$ the local extension is totally ramified, and the unramified quotient line has zero invariants even after extension, by nonanomalous reduction. Inflation--restriction on the quotient gives the required descent for the ordinary kernel. The invariant therefore lies in the zero base Selmer group. A nonzero discrete $p$-primary group acted on by a finite $p$-group has a nonzero invariant, proving the assertion.

The dual representation has the same vanishing. Thus the preceding finite-level Poitou--Tate surjectivity holds without any scalar twist. The kernel of (6) is now the finite-level usual group itself. At negative markers singular restriction is injective and the unramified group is zero. Away from the marked primes the same local argument as in descent applies to passage to infinity, using inertia at good places and the nonanomalous ordinary quotient at $p$. In particular the finite preimage of the infinite ordinary condition at $p$ is the finite ordinary condition. This also follows by first passing to the full local quotient group (its invariants at infinity vanish), then observing that an unramified class on that quotient is zero because Frobenius minus one is a unit there. Hence (6) is an isomorphism, without a preliminary assumption about the infinite Selmer group's invariants. Its dual gives
$$
                           X_g/WX_g\simeq (S/p^a)^k.                        \tag{7}
$$
By Nakayama $X_g$ needs exactly $k$ generators. Its minimal square matrix reduces over $S$ to a square minimal presentation of the module in (7). Over the local ring $S$, its image after a change of basis is $p^a S^k$: the induced surjection $S^k\to(S/p^a)^k$ is a basis modulo the maximal ideal and lifts to an invertible matrix over $S$. The generators of the image then differ from the standard $p^a$ basis by another invertible matrix, since $p$ is regular on $S$. The two basis changes lift to $\Lambda$. This proves (3).

## Comparison of the complete residual modules

At infinite level the residual local structure of $g$ modulo $p^a$ is precisely that of $E$ with the conditions relaxed at $Q_+$ only. The residue Galois group in the infinite local field at a new prime has $p$-cohomological dimension zero. The old $A_E^{I_v}$ is divisible, so the old finite-module condition is zero in the local $H^1$ there. For a positive marker the singular group of $A_g$ has no invariants, because the eigenvalue $\epsilon/v$ is $-1\bmod p$ on the surviving prime-to-$p$ part of residue Frobenius. Thus the finite-module condition for $g$ is the whole local $H^1$. For a negative marker the kernel on inertia when going from $T_g/p^a$ to $A_g$ comes from $A_g^{I_v}/p^aA_g^{I_v}$. Its only possible contribution is the finite component, on which the surviving residue action is $-1$. Its invariants vanish, so the residual finite-module condition is zero, as for $E$. At $p$ the congruent ordinary quotient is the same and has divisible inertia invariants. At good primes the inertia invariants are divisible, and at old bad primes the fixed prime-to-$p$ inertial type gives the same condition. Global $H^0$ vanishes. By the cohomology sequence of multiplication by $p^a$,
$$
                   Y:=X_g/p^aX_g\simeq X_E^{Q_+}/p^a X_E^{Q_+}.            \tag{8}
$$
The superscript on the right omits just those local conditions.

For the original ordinary Selmer structure, infinite global-to-local surjectivity gives an exact sequence
$$
      0\longrightarrow \bigoplus_{v\in Q_+}\Lambda/(h_v)
          \longrightarrow X_E^{Q_+}\longrightarrow X_E\longrightarrow0.   \tag{9}
$$
Indeed the original good CM Frobenius at $v$ has roots $\pm\sqrt{-v}$ over $\mathbf Z_p$, where $\sqrt{-v}\equiv1\bmod p^a$. On tame cohomology exactly one residue eigencharacter is trivial modulo $p$, obtained by dividing the negative root by $v$. The full corresponding divisible line survives over the local unramified $\mathbf Z_p$-extension, and its Pontryagin dual is a rank-one $\mathbf Z_p$-module at the decomposition subgroup $\Gamma_v=\Gamma^P$. Induce to $\Gamma$. Its cyclic relation $h_v$ is a generator of the decomposition subgroup minus the corresponding unit eigenvalue (or its inverse, according to convention). The eigenvalue is $1\bmod p^a$. A generator change inside $\Gamma^P$ is by a $\mathbf Z_p^\times$ power. Therefore $(\bar h_v)=(\bar W)$ in $R$. Surjectivity for (9) also follows from Skinner's Proposition 2.3.2 for the original torsion ordinary Selmer group.

The determinant comparison needed below can be obtained independently of (4). In the [earlier residual special-value comparison](../notes/2026-12-13-the-entire-residual-cyclotomic-special-value-congruence-on-both-double-steinberg-branches-and-an-integral-rank-zero-test.md) the two-prime depth-one calculation gives the change of primitive Euler factors. At the present depth the integral transfer theorem gives the common jointly depleted analytic series modulo $p^a$, up to a scalar unit of canonical periods. At each marked $v$ use $x_v=[\mathrm{Frob}_v]^{-1}$. The original Euler factor is $1+x_v^2/v$ while the native one is $1-\epsilon x_v/v$. Modulo $p^a$ one has $v=-1$, so after cancellation the quotient is $1-\epsilon x_v$. If $\epsilon=+1$, this is associated to $\bar W$ in $R$ since $x_v$ generates $\Gamma^P$. If $\epsilon=-1$, the quotient is a unit. Cancellation in $R$ is legitimate: $1-x_v$ is associated to a monic distinguished polynomial and $1+x_v$ is a unit. The old bad additive factors are trivial. Thus
$$
                  (\overline{\mathcal L_g})
                    =(\bar W^k\,\overline{\mathcal L_E})\quad\text{in }R.
$$
Using (3) and the integral characteristic ideal for $g$ gives
$$
                         (\det\bar B)=(\overline{\mathcal L_E}).           \tag{10}
$$
The generators differ by a unit and both are nonzero since $a>\mu_E$.

Reduction of (9) modulo $p^a$ gives an exact sequence of $R$-modules
$$
          X_E[p^a]\longrightarrow L:=(R/(\bar W))^k
                 \longrightarrow Y\longrightarrow X_E/p^aX_E\to0.         \tag{11}
$$
We identify the image of $L$ including the possible contribution of old $\mu$. By (3), $Y=R^k/\bar W\bar B R^k$. Regularity of $\bar W$ on $R^k$ gives
$$
                 Y[W]=\bar B R^k/\bar W\bar B R^k .
$$
Let $C=\ker(\bar B:R^k\to R^k)$. As a $\Lambda$-module it is killed by $p^a$ and has no nonzero finite submodule since it is in $R^k$ and $\gamma-1$ is regular there. At the height-one prime $(p)$ it has length $\mu_E$. In fact lift $\bar B$ to $B$ and localize at the DVR $\Lambda_{(p)}$. By (10) and $a>\mu_E$, the determinant of this lift has valuation exactly $\mu_E$. Its elementary exponents sum to $\mu_E<a$, so the kernel of reduction of the matrix over that DVR modulo $p^a$ has length $\mu_E$. Similarly $X_E[p^a]$ has no finite submodule and has length $\mu_E$ at $(p)$: the elementary exponents there again sum to $\mu_E$ by the original characteristic ideal. Both modules accordingly have characteristic ideal $(p^{\mu_E})$, and multiplication by $W$ on both is injective since its kernel would be finite. For either module $U$ one gets
$$
                       \operatorname{length}_{\mathbf Z_p}(U/WU)
                                  = P\mu_E .
$$
Indeed take a square presentation over $\Lambda$ using the absence of finite submodules, and reduce it over the free $\mathbf Z_p$-algebra $S$. The determinant over $\mathbf Z_p$ has valuation $P\mu_E$ because the determinant over $\Lambda$ is a unit times $p^{\mu_E}$. This computation also covers $\mu_E=0$.

Reduction modulo $W$ of $0\to C\to R^k\to\bar B R^k\to0$ stays exact on the left, because $\bar B R^k\subset R^k$ has no $W$-torsion. Thus $Y[W]$ has length $akP-\mu_EP$. The image of $L$ in (11) is contained in $Y[W]$ and has length at least $akP-\mu_EP$, since $X_E[p^a]\to L$ factors through reduction modulo $W$. It equals $Y[W]$, proving (4) by quotienting $Y$. In particular the connecting map in (11) induces an injection $X_E[p^a]/W X_E[p^a]\hookrightarrow L$ and accounts for the entire length $\mu_EP$ lost from the local regular representation. This is why the module argument also works at positive old $\mu$.

## The exact value on all near-central weights for a minimal switch

The original base control gives
$$
                  \dim_{\mathbf F_p}X_E/(p,\gamma-1)X_E=s.
$$
Indeed global invariants vanish, the good ordinary prime is nonanomalous and there is no $p$-Tamagawa factor at an old bad place, so that the preimage of each infinite local condition is the usual finite-level one for $E$. Equivalently this is the base calculation of (7) with no new primes and the finite Selmer group retained as kernel. Thus (4) says that the reduction of $B$ at the maximal ideal has rank $k-s$. In particular any zero-Selmer choice requires $k\ge s$. Conversely take $s$ positive switches whose mod-$p$ Frobenius evaluations are independent on the original residual Selmer. This is the residual basis choice in the [minimum theorem](../notes/2026-12-13-the-minimum-absolute-central-value-valuation-of-genuine-steinberg-lifts-is-the-entire-original-truncated-selmer-length.md): simultaneous relaxation has its singular part orthogonal to those $s$ evaluations by Poitou--Tate, hence zero, and switching the finite lines then kills all of the remaining original classes. The paired adjoint construction can impose that basis at any common depth $a$ independently of the adjoint evaluations, using the disjoint scalar weights for the adjoint and the point conditions. The original $s$ is even by ordinary parity and the alternating pairing of the reduced finite part. Thus the paired construction permits just these $s$ positive places. This also follows by taking the Frobenius evaluations in the [zero Selmer construction](../notes/2026-12-13-simultaneous-sharp-central-values-on-both-sides-of-the-original-cm-base-change-and-genuine-ordinary-lifts-of-zero-selmer-group-on-any-prescribed-multiquadratic-extension.md) on the rational field only.

For this choice all entries of $B$ lie in $(p,\gamma-1)$. At a specialization $\gamma=x$ they have valuation at least $\min(1,v_p(x-1))$. Under the strict inequality in (5), every entry of $p^{-a}(x^P-1)B(x)$ is in the valuation maximal ideal. The determinant of $I_k+p^{-a}(x^P-1)B(x)$ is a unit, establishing (5) because the analytic generator differs from $\det M$ by a $\Lambda$-unit. If $v_p(x-1)>1/2$ then $v_p(x^P-1)=a-1+v_p(x-1)$ whenever $x\ne1$, by the binomial formula for $p\ge5$. If $x=\zeta(1+p)^u$ with $\zeta^P=1$, then $x^P-1\in p^a\mathbf Z_p$, which suffices too. Over $S$ specialize instead at $\gamma=(1+p)^u\sigma$. The image of $W$ is an integral scalar multiple of $p^a$ and every entry of the image of $B$ lies in the maximal ideal $(p,\sigma-1)$ of $S$. The determinant is therefore $p^{ak}$ times a unit of $S$. In particular no cyclotomic character in that whole layer gives an extra factor in this translated interpolation. The behavior of the original excess Selmer corank across infinitely many different $p$ remains to be decided.
