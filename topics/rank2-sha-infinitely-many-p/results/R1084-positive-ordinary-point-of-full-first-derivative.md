# R1084：原整塔一阶商的正号ordinary点及真实首位

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

**原一阶商的整ordinary局部点与首位关系已证明；主目标未完成。** 局部商格通过Kummer饱和整证明，Z₀为正号并降至真实E(Q_p)的p完备点。各层决定它的各位，原W是第一位；尚未证明任何一位对无穷p非零。

Let K=Q(sqrt(-p)), p>5 on the 389 ray, E=389a1 good ordinary, and H=a_p(E) not congruent to 1 or -1 mod p. Keep the entire p-prime traced, 389-oriented Heegner source, its ordinary stabilization Y in H^1_Iw(K_infty/K,T_p E), the generator gamma, and its unique first quotient Z with (gamma-1)Z=Y in [the full wild-tower result](R1084-full-wild-anticyclotomic-tower-and-simple-zero.md). The existence of this first quotient is unconditional on this ray: the bottom full Heegner point is torsion by Gross-Zagier. Write Z_s for its actual level s class, Z_0 for its bottom. Let L_s be the completion of the ring-class p-subextension at p; it is totally ramified of degree 2p^s over Q_p and has residue F_p.

1. Integral ordinary condition, including all levels.
Use the ordinary exact sequence 0 -> T^+ -> T=T_p E -> T^- -> 0 at p; T^- is unramified of rank one, with unit root Frobenius. In particular H^0(K_v,T^-)=0 and (V^-/T^-)^(G_Ls)=0 since the unramified character differs from 1 modulo p and the residue field stays F_p. On the connected ordinary p-torsion line inertia acts by the cyclotomic character. E[p](L_s)=0: the quotient has no fixed vector, and Q_p(mu_p) cannot lie in a field of ramification degree 2p^s for p>5. The same holds at K_v and at Q_p.

Over each L_s the integral identity is
  ker(H^1(L_s,T) -> H^1(L_s,T^-)) = E(L_s)^wedge_p
under the Kummer injection. Here is a direct check, including the lattice. All p-completed points can be represented in the formal subgroup, the reduction E(F_p) having p-prime order. They lift compatibly under division in the connected formal p-divisible group over the algebraic closure and hence their Kummer classes come from H^1(L_s,T^+). The latter group's rational dimension is [L_s:Q_p], by local Euler characteristic: neither V^+ nor its Tate dual (the nontrivial unramified unit-root character) has invariants. H^0(L_s,T^-)=0 makes the integral map on H^1 from T^+ injective. E(L_s)^wedge_p has the same rank [L_s:Q_p], and it is saturated in H^1(L_s,T): the actual Kummer exact sequence has quotient T_p H^1(L_s,E), which is torsion free. These facts prove the equality, without identifying two rational local conditions and ignoring an index.

Every Y_s is an actual p-completed point, so its localization has zero image in the inverse limit with coefficients T^-. The same Shapiro augmentation exact sequence as in the global proof, now over K_v with coefficients T^-, implies H^1_Iw(L_infty/K_v,T^-)[gamma-1]=0 since H^0(K_v,T^-)=0. Consequently the image of loc Z itself in that inverse limit is zero. Each loc Z_s is thus the Kummer class of a unique p-completed point of E(L_s).

The original 389 ideal and the fixed compatible ray of CM points give the relation cY=-gY, where g is their fixed inverse-orientation Artin shift in Gamma. To see compatibility, the CM conjugation formula on every ring class packet is w_389 followed by its level's Artin translate. These ideal shifts are compatible under restriction along the chosen path (one may take the standard lattice O_(p^s) at every level, and translate a compatible path afterwards). The action of w_389 after the cusp correction on E is minus. The same relation holds on the stabilized sequence since its two terms are taken at compatible consecutive levels. With I=gamma-1, cIc^{-1}=gamma^{-1}-1=-gamma^{-1}I. Cancellation in the I-torsion-free global Iwasawa H^1 gives cZ=gamma g Z, and hence cZ_0=Z_0. Locally the unique finite Kummer point of loc Z_0 belongs to E(Q_p)^wedge: for the quadratic extension K_v/Q_p of degree two use (1+c)/2 and trace, or Kummer descent with no p-torsion. Call this point Q_p^der. Its Neron logarithm belongs to p Z_p because the residue group has p-prime order. This symbol denotes one specific local point of the global first quotient; it is not a choice of a rational Mordell-Weil point.

2. All digits and the specific W residue.
The global finite-layer identity in H^1 gives the following equality of actual completed local points:
  res Q_p^der = p^b loc Z_b - D_b Y_b.
The map E(Q_p)^wedge/p^b -> E(L_b)^wedge/p^b is injective. Indeed if the restriction of a rational finite Kummer class is zero, inflation-restriction applies since E[p^b](L_b)=0; alternatively any p^b-division point in L_b is unique and therefore fixed by the global local decomposition group. Thus -D_bY_b at the genuine level b determines one unique rational point modulo p^b, and the determinations are compatible. This works at every b without supposing its b=1 residue nonzero.

At the first layer, the earlier AS/LT test was written for P=m gamma^j X_1, cP=-P, N P=0, with m prime to p clearing the bottom torsion and formal reduction. In the p-completion X_0=0, so D_1Y_1=alpha^-1 D_1X_1. Since its residue is rational, gamma^j has no effect on that residue. We have
  D_1 P = -m alpha res Q_p^der mod p E(L_1)^wedge .
In the coordinates of the local logarithmic test, J=gamma^t(gamma-1), t=(p-1)/2, Jy=log_E P and Tr_(L_1/K_v)y=0. Thus D_1 log_E P / p = gamma^t y. The class of y in the logarithmic lattice quotient equals that of -m alpha log_E Q_p^der/p. Subtract the latter rational scalar after applying gamma^(-t). The resulting difference belongs to log_E E_1(L_1) and is fixed by the reflection c, hence belongs to log_E E_1(L_1^+) by log injectivity and descent. This lattice in O_(L_1^+) has, modulo z^2, the line spanned by (HA,1), with coordinates (constant,z). The linear functional B(u_0+u_1 z)=u_0-HA u_1 kills precisely that lattice. It is the identity on rational integral scalars modulo p; by the earlier proof B(y)=W(P). Therefore, with this very generator, reflection, sign of D and original Neron differential,
  m log_E(Q_p^der)/p = -alpha^-1 W(P) mod p.
In particular this ordinary local image can be nonzero even if the first residue W(P) vanishes. The arguments prove no nonzero digit; they give the exact ordinary scalar to which all the geometric digits belong.

## Original local functional and completion conventions

The logarithmic lattice and its functional \(B\) are [the complete integral wild local test](R1084-research-prime-wild-full-logarithmic-test.md); its physical field, group generator, and CM-kernel coordinate are [the AS/LT construction](R1084-research-prime-wild-physical-as-lt-coordinate.md). Thus the final congruence uses the same \(W(P)\), rather than a new normalized functional.

The local completion \(E(L_s)^\wedge_p\) is a free \(\mathbf Z_p\)-module here: the reduction group has order prime to \(p\), and the argument above excludes local \(p\)-torsion. Its formal logarithm is injective. The saturation step is essential to the integral equality of local conditions; an equality of their rational dimensions alone would not prove it.

The point \(Q_p^{\rm der}\) is defined by this particular global Iwasawa class and the original compatible Heegner path. It is not obtained by choosing a favorable local point. Showing \(\log_E Q_p^{\rm der}\ne0\) for infinitely many study primes would supply the nonzero image required by the full-tower theorem.
