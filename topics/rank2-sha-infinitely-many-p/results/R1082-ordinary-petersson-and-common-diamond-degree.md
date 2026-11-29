# R1082：普通Petersson与共同diamond真实度数

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-29。

**本条结论已核清，主目标未完成。** 在完整旧空间作Poincaré/Petersson伴随，真实拉回度(q−1)(q+1)与Marannino的q−1相消；有理BK等式读未归一q-edge迹，不用Gram逆。此式不支付CM或BK的primitive整格。

[真实两q迹及有符号箭头](R1082-faithful-quaternion-arrows-and-split-toric-element.md)。

Fix a tame lower level $M\ge5$ prime to $pq$ carrying the genuine lower old first test. Use primitive ordered $q$-ray CM inputs $G,H$ with opposite rational $q$-diamond, and use a split $q=1\bmod p$. All the fixed lower degeneracies, including the two $389$ choices, are retained. This calculation concerns the scalar between rational logarithms. It does not determine the integral local Bloch–Kato period of a chosen Hecke quotient.

Write $Y=Y_1(Mq)$, $Y'=Y_1(M)\cap Y_0(q)$ in modular level notation, and $Y_0=Y_1(M)$. Let $\lambda:Y\to Y'$ forget the generator of the cyclic subgroup, and $d_i:Y'\to Y_0$ be either of the two $q$-old degeneracies. Their degrees are $q-1$ and $q+1$ on the noncuspidal generic fibre, since $M\ge5$ kills the stabilizers. The second degeneracy forgets the subgroup after passage to its quotient. Write $P_i=d_i\lambda$. Use determinant-normalized slash on the weight-$k$ lower first slot and its adjoint on the upper slot. On cohomology this normalization differs from the raw $q$-isogeny on $\operatorname{Sym}^{k-2}$ by $q^{-(k-2)/2}$, a literal $p$-unit for even $k$. It makes the duality similitude of the normalized coefficient pullback one. The changes between the slash-normalized degeneracy and the plain $V_q$ on holomorphic expansions are powers of $q$, also units. The covering contribution below is independent of either of these choices.

Use the canonical Poincaré duality between a coefficient and its dual, and unnormalized traces on cohomology and on holomorphic forms. Denote by $F$ the fixed lower *holomorphic test in the duality identification*, that is $f^{w_M}$ in the notation of Marannino (5.2). On the full $f$-old space the ordinary de Rham class is characterized by the functional
$$
       H\longmapsto (H,F)_{Y_0}/(F,F)_{Y_0}.
$$
The eigenvalue-$\alpha_f$ Frobenius subspace maps isomorphically to the dual of the full holomorphic old space, by Marannino (5.1)–(5.2), or BSV §3.1.3. Let $P$ be the pullback on the paired holomorphic side of the chosen first-leg map. Its trace adjoint is $P_*$. The action of the pulled-back lower de Rham functional on every upper old vector $H$ is
$$
 \frac{(P_*H,F)_{Y_0}}{(F,F)_{Y_0}}
   =\frac{(H,P F)_Y}{(F,F)_{Y_0}}
   =(q-1)(q+1)\frac{(H,PF)_Y}{(PF,PF)_Y}.
\tag{1}
$$
Here we used $(PF,PF)_Y=(q-1)(q+1)(F,F)_{Y_0}$ for normalized pullback. The calculation uses all old vectors $H$, so the equality of the corresponding de Rham classes follows by uniqueness of the unit-root lift. It involves no inverse matrix of overlaps between the two old vectors. The same computation applies after the ordinary $p$-stabilization, since all the maps at $q$ commute with the $p$-correspondences.

For clarity about the Fricke convention, BSV use a self-duality given by the ordinary Poincaré pairing with $w$ on its second argument (§3.1.2, (11)–(12)). If the coefficient of the cycle is pushed by $d_i$, its transpose in that *self-dual* model is $w_{Mq}^{-1}P_i^*w_M$. For determinant-normalized matrices $W_M=\bigl(\begin{smallmatrix}0&-1\\M&0\end{smallmatrix}\bigr)$, $V=\mathrm{diag}(q,1)$, one has $W_M V=W_{Mq}$ and $V W_{Mq}=q W_M$. Thus this is the opposite old pullback in that model, with the original $q$-diamond (trivial on the first slot) and the fixed lower marking transported. By BSV §3.1.3 the normed *holomorphic* vector appearing in its Petersson ratio is the Fricke transform of the first old form, so one must pass the same Fricke through the adjunction. Equivalently, start with the upper first form given by the physical old lift of $f$; its $w_{Mq}$ transform is the opposite old lift of $f^{w_M}$. Formula (1) uses this actual paired holomorphic arrow. In the dual representation convention one can label it directly by the adjoint trace. Either labeling gives the two endpoint formulas, with $\pi_1,\pi_2$ exchanged on conjugating all three pairings by the Fricke. This is a paired assertion for the two endpoints, not license to exchange one factor alone. In the mixed quaternion application both computed endpoint traces agree in the faithful ring modulo $p$.

Apply BSV Theorem A at the upper level. Its first form may be any nonzero old form which is an eigenvector for $T_\ell$ away from $Mq$ (BSV, p. 317, lines introducing the three forms). It need not be a $U_q$-eigenvector. Denote the explicit BSV scalar at level $Mq$ by $C_{\rm BSV}$. The normalized upper right side is the ordinary Petersson functional on $\Xi=e_{\rm ord}((d^{-1}G^{[p]})H)$ evaluated against $PF$. In the weights $k=p+1$, $l=m=(p+3)/2$, the factorial is $1$ and $C_{\rm BSV}$ is a $p$-unit: $p\nmid Mq$, the ordinary nonunit root of $f$ has valuation $p$, and each CM root has valuation $(p+1)/4$. The terms in all four denominator factors have positive valuation $(p-1)/2$. The numerator factors are units as well. The prime-to-$p$ lower old dilations of the two CM forms go into $G,H$ before forming this expression.

Now evaluate the genuine *modified* first-leg pushforward in Marannino (3.6), Remark 3.18 and the definition of $\kappa^{(2)}$. At the two faithful character lines the product $G\boxtimes H$ is invariant under the common $q$-diamond and is an actual dual test on the coinvariant tensor. Pulling this test back returns precisely the original tensor. In characteristic zero this assertion is simply the universal definition of the dual of coinvariants, so no division occurs in evaluating the invariant on an individual tensor. Remark 3.18 puts a factor $q-1$ on the modified class when replacing it by the raw diagonal. Consequently
$$
 (q-1)\,\log_{\rm BK}(\kappa^{(2)}_\rho)
          (\eta_{f,\mathrm{low}}^\alpha\otimes\omega_G\otimes\omega_H)
 =
 (q-1)(q+1)C_{\rm BSV}\frac{(\Xi,PF)_Y}{(PF,PF)_Y}.
\tag{2}
$$
Take the same Tate and determinant-normalized coefficient maps on both sides; if using plain old $V$ rather than slash, undo the indicated powers of $q$ on both sides. Away from the known fixed maps, the only index with nonzero $p$-valuation in (2) is the common factor $q-1$. The total diamond of $\Xi$ at $q$ is trivial, so it descends as a holomorphic ordinary form $\Xi'$ to $Y'$. If $f$ is $p$-stabilized all these curves carry the same extra $p$-marking. Petersson adjunction gives
$$
 \log_{\rm BK}(\kappa^{(2)}_\rho)
          (\eta_{f,\mathrm{low}}^\alpha\otimes\omega_G\otimes\omega_H)
 = C_{\rm BSV}\frac{((d_*)_{\rm paired}\Xi',F)_{Y_0}}{(F,F)_{Y_0}} .
\tag{3}
$$
Indeed the norm on $Y$ differs from that on $Y'$ by $q-1$, and the remaining denominator $q+1$ is precisely canceled by the $q+1$ of (1). The right side is the **unnormalized** one of the two $q$-edge traces. This argument accounts for the common diamond in the rational equality even when $p\mid q-1$. It does not divide the mod-$p$ modular-form identity by $p$.

In the high-weight endpoint, the second induced CM summand does not pair with the displayed differential: Marannino Lemma 5.6 and Corollary 5.7 give the filtered-space calculation, and the two faithful ray twists are finite-order unramified at $p$, hence do not change the Hodge bounds in that proof. The first Hecke character at the actual local field $K_p$ has finite twist $\rho/\rho^c$ trivial there, since $(p)$ is an unramified rational principal ideal in the ring class group. Nevertheless identifying the primitive integral lattice in that labeled one-dimensional logarithm, with the de Rham vectors supplied by the integral ray-head isomorphisms, still requires an integral local comparison. Formula (3) does not identify a specified residual Kolyvagin coefficient with a modular-form coefficient. In particular it neither transfers the good-prime $p\varpi$ valuation to this $p$-adic place nor establishes nonvanishing of a first or second derivative.

[BSV, Theorem A, pp. 318–320 and §3.1.2–3.1.3, pp. 326–327](https://www.uni-muenster.de/FB10/mjm/vol_13/mjm_vol_13_09.pdf). [Marannino, Remark 3.18, (5.1)–(5.2), Theorem 5.2, Lemma 5.6 and Corollary 5.7](https://link.springer.com/article/10.1007/s40687-026-00651-w).
