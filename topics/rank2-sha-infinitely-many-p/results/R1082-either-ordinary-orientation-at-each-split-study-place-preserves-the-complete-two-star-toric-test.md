# Either ordinary orientation at each split study place preserves the complete two-star toric test

**已证明。** 研究素数 $p$ 在 $H=\mathbf Q(i,\sqrt{-7})$ 完全分裂，且 $(137/p)=-1$。保留原全局有向相邻格、全部 $137$ 标和两个 $32$ 旗时，在 $F=\mathbf Q(\sqrt7)$ 的两个研究素点各自选任一 Borel 方向的普通提升，完整群环周期均由原球周期乘一个显式单位得到。同一最高权在第二个研究素点反转 Borel 仍可无损恢复原二次角。两种二元平面的角分别适用。

## The torus and the two marked stars

Use $K=\mathbf Q(\sqrt{-7})$, $I=\mathbf Q(i)$, $H=FI=FK$, and the original double-inert $q$ with $m=p^a\parallel q+1$. Use all $q+1$ neighbors at each of the two places of $F$ over $q$, the actual signed fixed-place Gaussian kernels at $2,7,137$, and the fixed weight $\kappa=(p^2-1)p^{N-1}$, $N\ge a$. Write $d=\kappa-1$ and $u$ for the $p$-ordinary Frobenius root of $E_1$. The condition on $p$ implies $\bar u\ne0,1,-1$ in the residue field, as proved in the [split ordinary full-point calculation](R1082-a-split-ordinary-study-prime-and-the-complete-heegner-derivative-at-a-double-inert-ring-prime.md).

The upper quaternionic representation is $\Pi=\operatorname{JL}_{D_F}(\operatorname{AI}_{H/F}\lambda)$, with $\lambda=(\nu\Lambda)_K$ and $\nu^2=\gamma_{137}$; subscripts mean norm pullback. For the original angle write
$$
 \Omega_z=\Psi_I^d(\nu\eta_z)_K,\qquad z^m=1.
$$
Here $\Psi$ is the unitary character of the weight-two Gaussian curve, and the finite Artin convention on units is the one of the physical neighbor stars. For the swapped angle instead use $(\Psi^d\eta_{I,z})_I\nu_K$. Both characters agree with the central character on $\mathbf A_F^\times$. At the two places over $p$ that central character is trivial. The results apply to either fixed choice of angle.

Let $B$ be the original fixed marked quaternionic theta integral, spherical at both $p$-places. For the given angle write $\mathcal H(Z)$ for its *full unnormalized* double-neighbor character sum in the original algebraic scale. At a character $z$ its value is $(q+1)^2$ times the toric period of the seed translate, with probability Haar and $\Omega_z^{-1}$ as integrand character. Indeed the wide class number of $H$ is one, so the product of all compact unit groups and archimedean phases surjects onto $H^\times\mathbf A_F^\times\backslash\mathbf A_H^\times$. Integration at every fixed place cancels the actual unit character of $B$, including the $137$ marking and the Gaussian harmonic. At each of the two places above $q$ the unramified nonsplit torus acts transitively on its $q+1$ neighbors; the Haar pushforward has mass $1/(q+1)$ at each. Their two image/kernel digits give the specified difference of digits, or the specified sum with its origin shift for the swapped angle. The globally shared units preserve the product integrand. This proof also holds at the trivial character and commutes with each of the original fixed legitimate translates, since their local unit actions were computed in the torus construction. [Global group, unit action and Haar normalization](R1082-the-hilbert-base-change-representation-and-the-torus-of-the-complete-inert-angular-shell.md) [Both complete stars and their traces](R1082-the-complete-two-star-trace-at-a-ring-prime-inert-in-both-cm-fields.md)

## The two oppositely oriented ordinary vectors at one $p$-place

Fix one place $v\mid p$ of $F$. In an integral basis diagonalizing $H_v=\mathbf Q_p\times\mathbf Q_p$, put $t=\operatorname{diag}(p,1)$ and let $w$ be a compact determinant-one matrix interchanging the axes. The matrix units for this split algebra preserve the original maximal $p$-lattice since the order has discriminant prime to $p$. The spherical line of $\Pi_v$ thus stays the original line. In unitary normalization the two unramified parameters are
$$
 \alpha_v=p^{-\kappa/2}U_v,\qquad
 \beta_v=p^{\kappa/2}U_v^{-1}.
$$
Here $U_v$ is the ordinary unit of the weight-$\kappa+1$ upper theta series. Indeed its two ideal parameters are conjugate, with product $p^\kappa$ and unit root equal to $\nu(\mathfrak p_K^{\,*})$ times a $\kappa$th power of a $p$-adic unit from $K$. Thus $\bar U_v$ is one of $\pm i$ since $\nu(\mathfrak p_K^{\,*})^2=\chi_{137}(p)=-1$. The same conclusion holds if the global integral is written in the conjugate realization. These are parameters of the upper form, whereas $u$ above belongs to the Gaussian curve.

Let $v_0$ be the local spherical vector and $v_1=\Pi(t)v_0$. Choose the directed compact edge operator $\mathcal U$ which satisfies
$$
 \mathcal U v_0=\sqrt p(\alpha_v+\beta_v)v_0-v_1,\qquad
 \mathcal U v_1=pv_0.
$$
Explicitly take the $p$ isometries of the oriented edge whose initial vertex runs through all neighbors of its original initial vertex other than the terminal one, and whose terminal vertex is the original initial vertex, modulo its stabilizer. The first expression is the full spherical neighbor sum minus the one excluded vertex; the second counts that endpoint $p$ times. Central scalars act trivially. Consequently
$$
 v_{v,+}=v_0-\frac{\beta_v}{\sqrt p}\,\Pi(t)v_0
$$
has eigenvalue $\sqrt p\,\alpha_v$. Multiplying the geometric edge operator by $p^{(\kappa-1)/2}$ gives the classical unit $U_v$. The opposite directed operator is its conjugate by the Weyl matrix, with the edge orientation based on the opposite neighbor, and its corresponding vector is
$$
 v_{v,-}=\Pi(w)v_{v,+}
        =v_0-\frac{\beta_v}{\sqrt p}\,\Pi(t^{-1})v_0.
$$
Indeed $w$ fixes the spherical vertex and exchanges $t$ with $p\,t^{-1}$. These are ordinary vectors with respect to their own two conjugate Borels. Selecting the nonunit classical eigenvalue in the first Borel would give a different operation.

## The global equality in the group ring

Write $\mathcal H_{\sigma_1,\sigma_2}(Z)$ for the same full toric sum after replacing $v_0$ by $v_{v,\sigma_v}$ at each $v\mid p$, $\sigma_v\in\{+1,-1\}$. For any global marked section the change of variables on the torus gives
$$
 P_{\Omega_z}\big(\Pi(t_v)B\big)=\Omega_{z,v}(t_v)P_{\Omega_z}(B).
$$
In this formula $t_v$ is the idele of the diagonal torus, equal to the identity away from $v$. The right-translate can be moved through the $q$-seed, whose $v$-component is the identity. At $v$ the new edge vector is still invariant under the integral diagonal units, so the compact unit reduction and all the original masses remain valid. For both replacements one therefore gets the exact identity
$$
 \mathcal H_{\sigma_1,\sigma_2}(Z)
  =\prod_{v\mid p}
       \left(1-p^{(\kappa-1)/2}U_v^{-1}
                         \Omega_{Z,v}(t_v)^{\sigma_v}\right)\mathcal H(Z).    \tag{1}
$$
The character on the right is in the group algebra, with its true root-of-unity and the group element specified by ring-class reciprocity. For example the $K$-digit is the signed value $d_K(\mathfrak p)=1$ from the original choice. If unnormalized complex periods are used, (1) is written after exactly the same algebraic-period and Petersson changes on both sides. No division by these constants enters the relative formula. The equality holds first in characteristic zero at every character, including $z=1$, and hence exactly in the characteristic-zero group algebra. The following computation proves that all four multipliers are integral and invertible, so the equality reduces on the actual integral scale of the original sum without Fourier denominators.

At $v$ write $x_v=\Omega_{Z,v}(t_v)$. One of $x_v,x_v^{-1}$ has the form
$$
             s_v(u/\sqrt p)^{\kappa-1},
 \qquad s_v=\nu(\mathfrak p_K^{\,*})^{\pm1}Z^{e_v}.
$$
This follows from the unitary Gaussian parameter $u/\sqrt p$ and its inverse at the two primes of $I$. The finite power $e_v$ is the original $K$ or Gaussian Artin coordinate with the chosen local orientation. Under augmentation this group element becomes one. The other orientation after multiplying by $p^{(\kappa-1)/2}$ is $s_v^{-1}(p/u)^{\kappa-1}$. Thus the two Euler factors in either order are
$$
 1-U_v^{-1}s_v u^{\kappa-1},\qquad
 1-U_v^{-1}s_v^{-1}(p/u)^{\kappa-1}.
$$
The first has augmented residue $1\pm\bar u^{-1}$, because $\bar U_v$ and $\bar s_v(1)$ lie in $\{i,-i\}$. The second is congruent to one modulo $p$. All four choices in (1) therefore give units in the integral group ring completed at $p$, including at arbitrary depth $a$. This argument uses the original group elements rather than substituting one character and then dividing by $p^a$.

The two spherical Satake sums at the places over $q$ vanish, since the upper parameters are $(1,-1)$. Hence $\mathcal H(1)=0$ and its first coefficient at $Z=1+X$ vanishes modulo $m$. In $(\mathcal O/m)[X]/X^3$, (1) now reads
$$
 [X^2]\mathcal H_{\sigma_1,\sigma_2}(1+X)
   =\prod_{v\mid p}
       \big(1-p^{(\kappa-1)/2}U_v^{-1}\Omega_{1,v}(t_v)^{\sigma_v}\big)
             [X^2]\mathcal H(1+X).
$$
In particular the mixed choice of ordinary directions recovers exactly the same nonvanishing test. The full primitive Euler products of either toric functional retain the two characters $\lambda\Omega_z^{-1},\lambda^c\Omega_z^{-1}$; their change of vectors has been accounted for by (1). Changing the Gaussian/Kummer angular variable exchanges the complete second coefficient by the previously proved sign. An identification of distinct Katz measures across their infinity types does not follow from this comparison. The nonvanishing needed for the original elliptic curve is still the full arithmetic coefficient on the right. 
