# R1082：固定惰7型消边界与完整Frobenius图的紧支撑代表

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

**固定惰7型的整边界消失与实际compact图已证明；主目标未完成。** 真K₁(49)新线与全7类型通过实际移格匹配；所有边界项在该型消失，ordinary图遂有唯一紧支撑代表。本条也适用先固定正号c并另加c≡11 mod7的背景；最终全图非零仍缺。

Use the moving conductor with $m=473$, $n=(473p+1)/4$ and $11n=ds^2$, $d$ squarefree. In the version allowing tame inert factors one can impose additionally
$$
 p\equiv5\bmod7,\qquad 473p+1\not\equiv0\bmod49.
 \tag{1}
$$
Indeed $473\equiv4\bmod7$, so that the first condition is precisely divisibility of $473p+1$ by $7$. Exactly one of the seven lifts modulo $49$ is excluded by the second. The fixed Frobenius-at-three coefficient fields and fixed original congruences used here are unramified at $7$. They are disjoint from $\mathbf Q(\mu_{49})$, since all its nontrivial subextensions ramify at the unique totally ramified prime $7$. Thus this is again a positive-density fixed compatible Chebotarev set. The density-zero exceptional set in the two class-number bounds can be deleted from it. Here $7\parallel n$, $7\mid d$ and $7$ is inert in $\mathbf Q(\sqrt{-43})$ since $-43\equiv-1\bmod7$. This first instance uses the original fixed $11$ background; its extra congruence does not change its genus root numbers.

Independently one may fix a prime $c$ from [the positive-genus-sign construction](R1082-fixed-pell-backgrounds-positive-genus-signs.md) with the additional condition $c\equiv11\bmod7$. This unit residue is compatible with the two previous congruences, since $7$ is coprime to $688\cdot389$, so Dirichlet's theorem still supplies such a single fixed $c$. Put $m=43c$, $n=(mp+1)/4$ and $cn=ds^2$. Then $m\equiv4\bmod7$, and the same conditions $p\equiv5\bmod7$ and $49\nmid mp+1$ give $7\parallel n$ and $7\mid d$. The fixed Frobenius-at-three fields, and $\mathbf Q(\mu_c)$ if imposed, remain unramified at $7$. Thus this is again a positive-density ray, and the entire local and compact-support argument below is unchanged. These are separate backgrounds with their own actual $d$.

## The physical conductor-two vector

The primitive character at $7$ used in this background has residue exponent $-4$ on $\mathbf F_{49}^\times$, up to the choice of its generating character. Its Frobenius conjugate is distinct, with quotient the nontrivial quadratic character of $\mathbf F_{49}^\times$. Both remain distinct in characteristic $p$. The corresponding finite cuspidal representation $\rho$ of $G=\operatorname{GL}_2(\mathbf F_7)$ is the depth-zero type of the local supercuspidal parent. Use the corresponding type of the second physical parent on the second leg. Work over a splitting field for these prime-to-$p$ finite group actions. The idempotent for $\rho$ (or its dual on the dual module) is integral at $p$ since $p> 253$ and $|G|=(7^2-1)(7^2-7)$. All connected Weil components are included.

Here are explicit checks on the transfers between the full $7$-marking and the original new line. For the mirabolic unipotent $U$ of upper translations, $\rho^U=0$ by cuspidality. Its restriction to $U$ contains every nontrivial additive character with multiplicity one: the diagonal subgroup $D=\{\operatorname{diag}(a,1)\}$ permutes these six characters freely and transitively, and $\dim\rho=6$. Picking one nonzero vector in one weight space and transporting it by $D$ gives the regular representation of $D$. In particular $\dim\rho^D=1$ and averaging over $D$ pays only the index $6$. Write $g=\operatorname{diag}(7,1)$. Then
$$
 g K_1(7^2)g^{-1}\subseteq\operatorname{GL}_2(\mathbf Z_7),
 \qquad (g K_1(7^2)g^{-1}\bmod7)=D .
$$
Indeed the upper-right entry is multiplied by $7$, the lower-left entry divided by $7$, and the lower-right entry stays $1$ modulo $49$. Thus the $\rho^D$ line in the true principal-level-$7$ type is transported by $\pi(g^{-1})$ to the actual $K_1(49)$ new line; conductor and uniqueness of the new line give equality. Both directions preserve integral lattices on this line: use the group action and the idempotent for $D$, or the two finite level maps divided by their prime-to-$p$ degrees on a common compact open subgroup. Those indices have no prime factors outside the orders of $7$-power groups and $\operatorname{GL}_2(\mathbf F_7)$. These operations commute with the independent $q$- and $389$-markings. For the local model and conductor see Ralf Schmidt, *Some remarks on local newforms for GL(2)*, §§2.3–2.4, https://sites.math.unt.edu/~schmidt/papers/gl2.pdf .

## Integral removal of the cusps on this entire geometric component

On a level with the full $7$-marking, group the cusps into the orbits of $G$. The stabilizer for each orbit contains a conjugate of the upper unipotent group $U$. This can be seen on a cusp with the generator of its multiplicative $7$-line put first; changing a lift of the transverse generator by the multiplicative generator fixes the cuspidal label. With any additional prime-to-$7$ marking the same assertion follows from the upper translation congruent to zero at the other levels and taking any assigned value modulo $7$. For the good-prime reductions under consideration this is also the Tate-curve cusp description.

The two boundary spaces of the lisse coefficient sheaf at a cusp are the invariant and coinvariant spaces of the local inertia generator, with the usual Tate twist on the latter. On the two-dimensional $p$-adic local system a suitable cusp generator is a unipotent translation $T^w$ where $w$ is the cusp width. All tame levels, including the $q$ marking, are prime to $p$, so $p\nmid w$. A lifted upper translation fixing the cusp acts by $T^b$; it lies in the $\mathbf Z_p$-closure of the cyclic group generated by $T^w$. It therefore acts as the identity on both invariants and coinvariants of this generator, also after taking the original symmetric power or its dual. On the tame punctured cusp parameter it acts by a root-of-unity rotation, which induces the identity on its geometric inertia cohomology. Upper translations have determinant one, so they fix the Weil component and its Tate labels. Thus both boundary modules are sums of inductions from stabilizer representations on which this $U$ is trivial. Frobenius reciprocity and $\rho^U=0$ show their entire $\rho$-components vanish. The same proof applies to duals and to the second physical type. It works directly in $k$ using exactness of the finite prime-to-$p$ type projections.

Ordinary $H^2$ of each geometric affine curve vanishes and $H_c^0=0$. The type has neither $H^0$ nor $H_c^2$: a global flat section maps to the cusp inertia invariants, injectively on each connected curve, and duality handles compactly supported degree two. The compactification boundary sequence now gives
$$
 H_c^1(\overline Y,\mathscr L)_\rho
   \ \xrightarrow{\ \sim\ }\ H^1(\overline Y,\mathscr L)_\rho .
 \tag{2}
$$
This is the map forgetting supports on the whole indicated component. Tensoring the two resulting one-degree complexes over $k$ and using finite-field Hochschild–Serre, one obtains on the product an isomorphism from arithmetic compactly supported degree two to arithmetic ordinary degree two in the corresponding types. In particular the type-projected cohomological class of a genuine Frobenius graph, and any specified composition with the normalized tame twisting and diamond correspondences, has a unique compactly supported representative. Its pullback by the physical proper two-leg frame graph and its cup with the first-leg test are consequently covered by the preceding whole-tensor Hochschild–Serre formula. In choosing arithmetic rather than geometric Frobenius one uses the dual or transpose correspondence with its prescribed Tate normalization; the Frobenius isogeny has degree invertible at $p$. No arbitrary coevaluation through the Eisenstein boundary is involved. The resulting arithmetic trace still has to be evaluated with its original $q$-sum and actual geometric correspondence.

For the ambient affine Hochschild–Serre and the cohomology actions see Marannino, *Diagonal cycles and anticyclotomic twists of modular forms at inert primes*, §3.2, Remark 3.17, https://link.springer.com/article/10.1007/s40687-026-00651-w .

## Fixed ray and the whole product

The fixed fields used in the original Frobenius-at-three ray are specified after (U11) in [the moving-\(p\) unit construction](../notes/2026-11-29-prime-twist-moving-p-units.md): the weight-two forms have level supported only at \(2,389\), and the additional quadratic/cyclotomic fields there ramify only at \(2,43,389\). They are therefore unramified at \(7\). This verifies the additional congruence compatibility without adding any condition from a different \(21\)-genus construction.

The unique product lift is [the whole two-leg Hochschild–Serre construction](R1082-full-two-leg-compact-lift-and-common-frobenius.md). In the positive fixed-\(c\) family one may subsequently choose \(r\equiv389^{-1}\pmod d\), subject to the other true Frobenius conditions. The two primitive legs then carry their actual reciprocal Frobenius-on-label scalars. Their cancellation belongs to the whole tensor; neither individual leg is silently made invariant. The construction here establishes existence and uniqueness of the compact representative of the genuine type-projected graph. It supplies no nonzero value for its arithmetic trace.
