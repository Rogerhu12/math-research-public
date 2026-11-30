# R1082：真实tame标记返回、第一旧线与完整局部核

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

**所有tame局部型的真实标记核已证明；主目标未完成。** 使用同一曲线上的原Weil分量、整有限型自扭及真正第一旧线。惯性素上的全部质量是Tw/(ℓ+1)乘完整Tℓ，split素仍有逐邻方向的二次权。末节det=389r专指未另加Uq的图。

Keep the full double-leg arithmetic compact insertion, its two original $q$-frames (or both complementary additive projectors), and the first $389a1$ form of weight $p+1$. The small diagonal has the same physical $d$-level marking on the two theta legs. Their maps at $q$ mark points $P,Q$ on the same elliptic curve; the physical $q$-isogeny occurs only on the first leg. Their two $389$ maps may differ. All local calculations below are on the complete finite markings of an actual geometric return, before summing over the return endomorphisms, closed points or Frobenius labels. The remaining first-leg value includes all $p$-markings, the first $q$ quotient and its determinant contraction.

## A component twist at the true tame new markings

At every $\ell\mid d$, pass simultaneously on the three legs to the conjugated level by $g=\operatorname{diag}(\ell,1)$. All other local arrows commute with this transport. On one theta leg the finite group $G=\operatorname{GL}_2(\mathbf F_\ell)$ acts on its primitive depth-zero type $\rho$. This is the cuspidal representation of the two conjugate nontrivial characters at an inert prime, and the principal series of the distinct nontrivial characters $A,AL$ at a split prime; $L$ denotes the quadratic character of $\mathbf F_\ell^\times$. The second leg has the matched contragredient type. Both kinds satisfy
$$
 \rho\otimes(L\circ\det)\simeq\rho.
 \tag{1}
$$
At a split prime the two inducing characters are exchanged. At an inert prime the corresponding character of $\mathbf F_{\ell^2}^\times$ is sent to its Frobenius conjugate because their quotient is the quadratic character $L\circ N$. Choose an invertible intertwiner $S$ on $\rho$, so $S\rho(t)=L(\det t)\rho(t)S$, and fix a splitting coefficient field whose normalization puts $S^2=1$. All the operators may be chosen on a prime-to-$p$ integral lattice: in the finite Kirillov model $S$ is diagonal up to a common scalar on the nonzero additive weights, and in the split principal series it permutes the remaining two character lines up to reciprocal units. Alternatively the multiplicity-one intertwiner in the prime-to-$p$ finite group algebra is free on the splitting integer lattice after choosing its primitive generator; its reduction is invertible by residual irreducibility and the same characteristic table. Its square is a unit and can be normalized after an unramified coefficient extension.

On the full tame marking multiply a component by its quadratic Weil-determinant character. Under change of marking $t$ this scalar changes by $L(\det t)$. This is the actual quadratic twist of the Galois coefficient: the cyclotomic action on the Weil value is by the residue of the cyclotomic character at $\ell$. On the $\rho$-isotypic module the multiplication has the form $S\otimes A$ on $\rho\otimes M_\rho$, being an intertwiner for this finite-group action. Composing with $S^{-1}$ on the type preserves the original newvector marking and gives the invertible quadratic map on the multiplicity module. Such a finite type matrix really is a finite linear combination of marking automorphisms: the splitting matrix algebra of $\rho$ is the corresponding component of $k[G]$, with the integral matrix-unit denominators dividing $|G|$. The same construction at $43$ uses $\rho=\operatorname{Ind}(1,\chi_{-43})$ on $\operatorname{GL}_2(\mathbf F_{43})$. No global determinant component is discarded when the one $q$-Weil component is chosen.

On a true localized CM head the $43$ map is the original $J_K$ up to the choice of its orientation sign: it is an invertible $\chi_K$ intertwiner preserving both good Hecke data and the genuine $q$ root, and its square can be normalized to one. The centralizer is the cyclic ring, as in the full two-root comparison. At $d$ the component twist maps the faithful eigensystems to their actual reciprocal parents, with the primitive conductor and true opposite root; on the whole integral roots its comparison has only the previously proved ray unit and unsigned carry. The same finite tame marking and phase are used for both additive tests at $q$. Thus this convenient choice of implementation does not substitute a new ray eigenclass or divide by a $p$-index. Unlike applying independent rational Fourier translations on the two curves, it computes the marked return on their common transported curve. The first old test has also been transported: it is $\pi(g)f$, not the unshifted spherical vector.

The group $\widetilde K=gK_1(\ell^2)g^{-1}$ is contained in $K_D=\operatorname{red}^{-1}D$, $D=\{\operatorname{diag}(a,1)\}$. The index is exactly $\ell$: modulo $\ell^2$, $\widetilde K$ imposes the further requirement that the lower right entry is $1$, while both off-diagonal entries already vanish modulo $\ell$. The quotient records that lower right entry in $(1+\ell\mathbf Z_\ell)/(1+\ell^2\mathbf Z_\ell)$. The type has a unique $D$-fixed line. The common transport of the first spherical vector is fixed by $gKg^{-1}\cap K$, reducing to the **lower** Borel. Thus the first old value depends on the line $L_0=\langle e_2\rangle$ of the transported elliptic curve and is the actual isogenous first test. Passing from $\widetilde K$ to $K_D$ loses no mass: the projected geometric kernel on the finer fibre is pullback times pushforward divided by $\ell$. The first test is constant on these $\ell$ lifts, so their complete sum cancels this factor exactly. This is the elementary matrix of the projector onto functions pulled back along a degree-$\ell$ fibre. The original tame pushforwards or regularizers at other primes are retained.

## The kernel in the permutation marking

Write $B=\operatorname{Stab}(L_0)$, $d_\rho=\dim\rho$, and $e_D$ for the rank-one $D$-fixed projector inside $\rho$. For a return $\alpha\in G$ denote by $F(hL_0)$ the first old value, with its original isogeny action on the coefficient system. For $hD\in G/D$, the kernel of the indicated projected twist gives the weight
$$
 \frac{d_\rho}{[G:D]}\,
 L(\det h)\operatorname{Tr}\big(e_D S\rho(h^{-1}\alpha h)\big).
 \tag{2}
$$
Here a common nonzero choice of the Weil value and the normalization of $S$ is used. Reversing the original correspondence replaces $\alpha$ by its actual inverse with the specified Tate factor. For (2), in $\operatorname{Ind}_D^G 1$ the $\rho$-summand has multiplicity one. The embedding by its $D$-fixed line and the dual embedding yield the matrix coefficient with constant $d_\rho/[G:D]$, as follows either from finite Schur orthogonality or by taking the trace of the identity projector (its rank is $d_\rho$). Insert the component multiplier and the actual intertwining matrix. The factor $L(\det h)$ then cancels precisely the factor moving $S$ through $\rho(h)$; what remains inside the trace is the conjugate of $e_D$ evaluated against $S\rho(\alpha)$. This also proves the formula over the residue field, since all denominators are units. Fixed level objects with additional automorphisms can equivalently be treated using a common fine tame marking and its normalized transfer, or with the same stabilizer weights in both sides of (2).

Put $\mathrm{Tw}(\alpha)=\operatorname{Tr}(S\rho(\alpha))$. For an inert factor $\rho|_B$ is irreducible: its restriction to the unipotent radical has the $\ell-1$ distinct nontrivial characters, permuted transitively by $D$. Consequently the $B$-average of $e_D$ is $1/(\ell-1)$ times the identity. Summing (2) over the complete $G/D$ gives the exact factor
$$
 \frac{\mathrm{Tw}(\alpha)}{\ell+1}
       \sum_{L\in\mathbf P^1(\mathbf F_\ell)} F(L).
 \tag{3}
$$
The sum is the true first-leg Hecke operator: the $\ell+1$ possible subgroups yield the full single spherical double coset $K\operatorname{diag}(\ell,1)K$, with each right coset once. In the determinant-normalized first-isogeny convention for coefficient degree $2h=p-1$ this is $\ell^{-h}T_\ell$ on the indicated first newform, since the pullback of degree $\ell$ is multiplied by $\ell^{-h}$; equivalently this is the same normalized spherical eigenvalue as $q^{-h}a_q(f)$ in the tripod formula. With an unnormalized pullback one uses $T_\ell$ on both sides instead. The sum therefore equals $\ell^{-h}a_\ell(f_{p+1})$ times the first test without its $\ell$ old line. This commutes with its $q$-kernel and $389$ maps by coprimality. Since $a_\ell(f_{p+1})\equiv a_\ell(E)\bmod p$, at the mandatory $\ell=7$ the scalar in (3), including the number of lines, is $-5/8$. Indeed $a_7(E)=-5$ as in the original exact point-count table, and $7^{-h}=(7/p)=1$ for $p\equiv3\bmod4$, $p\equiv5\bmod7$.

For a split factor, $\rho|_B$ is its $(\ell-1)$-dimensional nontrivial-unipotent part plus its two unipotent-invariant characters. The $D$-characters on the latter are $A$ and $AL$, neither trivial, so the $D$-fixed new line lies wholly in the former. For $U_L$ the unipotent of the Borel fixing $L$ put $e_{U_L}=\ell^{-1}\sum_{u\in U_L}\rho(u)$. The same calculation, now with $d_\rho=\ell+1$, gives the full first-leg expression
$$
 \frac{1}{\ell-1}\sum_L F(L)
 \left(\mathrm{Tw}(\alpha)-\ell^{-1}\sum_{u\in U_L}\mathrm{Tw}(\alpha u)\right).
 \tag{4}
$$
Thus at these primes the first old direction must still be summed with a quadratic weight. At the separate $43$ marking the first leg is already spherical without a $g$ transfer. Averaging over all full markings, with the one primitive $K_1(43)$ type line, instead gives its full $\mathrm{Tw}_{43}(\alpha)$ directly by averaging over $G$. The complete signed operator has the twisted $43$ marker as well as the tame $d$ comparison; the bare $43$ term is treated by its global arithmetic trace calculation.

## Which actual returns survive

If $\mathrm{Tw}(\alpha)\ne0$ the centralizer of $\alpha$ has square determinants only. This follows at once by conjugating the trace by any centralizing matrix. The centralizer of a nonscalar split semisimple element contains the full split torus, that of a nonsplit semisimple element contains the full nonsplit torus (with surjective norm determinant), and scalar elements have the entire group as centralizer. Hence only nontrivial Jordan elements with a repeated nonzero eigenvalue can contribute. This assertion applies also to each individual $\alpha u$ in (4).

The surviving value can be kept explicitly. Fix a determinant form $[\ ,\ ]$, a nontrivial additive character $\Psi$ and the normalization for which $S$ acts by $c\,L(x)$ on the nonzero additive weight $x$, with $c$ a unit. This last assertion follows from the transitive diagonal action and its quadratic covariance. In the principal-series case the two unipotent-invariant lines are interchanged by $S$ and have zero trace in this computation. For $G_L=\sum_{x\ne0}L(x)\Psi(x)$ and central character $\omega_\rho$, one has
$$
 \mathrm{Tw}\left(a\begin{pmatrix}1&b\\0&1\end{pmatrix}\right)
   =c\,\omega_\rho(a)L(b)G_L\quad(b\ne0),\qquad
 G_L^2=L(-1)\ell .
$$
The trace under a change of basis acquires its determinant quadratic character. In particular the nontrivial Jordan classes genuinely have nonzero twisted character.

If $\det\alpha=a^2$ and $L=\langle v\rangle$ is not stable under $\alpha$, write $u_v(x)w=w+x[v,w]v$. The trace of $\alpha u_v(x)$ runs through the field as $x$ varies. Exactly two values give trace $\pm2a$. Each matrix is nonscalar, since it sends $v$ to $\alpha v$, and its quadratic Jordan orientation is $L_\ell(-[v,\alpha v]/(\pm a))$, where $L_\ell$ is the quadratic residue character. This follows by evaluating $[w,Mw]$ on a vector outside the kernel of $M\mp a$ in its Jordan form. For the split type $\omega_\rho(-1)=L_\ell(-1)$. The two contributions have the same sign and
$$
 \sum_{u\in U_L}\mathrm{Tw}(\alpha u)=
 2c\,\omega_\rho(a)G_{L_\ell}\,L_\ell\big(-[v,\alpha v]/a\big).
 \tag{5}
$$
For a stable $L$ this sum is zero: if the fixed trace is not a repeated-root trace there is no term, and otherwise the entire Jordan parameter is swept out, whose quadratic weights sum to zero including the zero contribution at the scalar. Thus one may use the convention $L_\ell(0)=0$ in (5). If $\det\alpha$ is nonsquare all terms in (3) and (4) vanish, even with the physically variable first test.

The determinant square class at a mixed pair of $389$ arrows is $389r$: the theta legs differ by the $389$-isogeny and arithmetic Frobenius, while their $q$-maps mark generators and perform no $q$-isogeny. Tame $d$ transport was simultaneous before any finite type operation, so it inserts no additional local norm into the return. Square central rescalings or the inverse return give the same determinant square class. At equal $389$ arrows the class is $r$, which the twisted $43$ test kills because $r$ is inert in $K$. At the mixed arrows every $\ell\mid d$ requires $(389r/\ell)=1$. Thus in the original $m=473$, $p\equiv3\bmod389$, $r\equiv1\bmod d$ branch, $(d/389)=-1$ makes the full mixed return vanish at some actual tame prime already in (3) or (4). This is independent of the other flags. 

In the separately fixed positive-root-number background add $c\equiv11\bmod7$ to the choice of the fixed prime $c$. One still has $(d/389)=+1$. Select $r\equiv389^{-1}\bmod d$, with the original inertness in $K$, $r\equiv-1\bmod p$ and $r\equiv1\bmod q$. Thus $\chi_d(r)=+1$ and $r$ is split in the real $F_+$ marking required for the full genus averaging. All the mixed determinants at $d$ are then squares. The true two geometric theta labels need no individual replacement. Frobenius squared acts on them by the two reciprocal scalars from $\kappa((r))$ and $\kappa((r))^{-1}$ (or their duals), since the original powers of $r$ are $1$ in $k$ and the ordered wild ray labels on $(r)$ are trivial. The whole product is invariant. Its unique arithmetic compact degree-two lift is exactly what is pulled back along the genuine two-leg frame graph; the group-algebra covariance proof of the two-frame formula or both additive sums is valid on these entire product tensors by uniqueness. The same statement holds after any of the quadratic genus twists, and the original signed and unsigned sums still run over the complete two physical ray heads. This repairs the determinant obstruction explicitly. It does not show that the remaining Jordan-weighted arithmetic returns have nonzero total.


## Comparison with the original arithmetic test

The finite type operations are made on [the actual compact two-leg graph](R1082-fixed-inert-seven-type-and-compact-frobenius-graph.md). Their full localized comparison, including the opposite ray root and every \(N_C\) carry, is supplied by [the primitive two-root argument](R1082-genus-average-and-primitive-ray-roots.md). Thus the local finite-group matrices do not replace the original Gysin class.

The mass in (3) follows from
\[
 [G:D]=\ell(\ell-1)(\ell+1),\qquad [B:D]=\ell(\ell-1),
\]
and the irreducible \((\ell-1)\)-dimensional Borel restriction. The earlier intermediate factor \(1/(\ell-1)\) is the Borel **average** of the rank-one projector; it is not the coefficient after summing the full physical fibre. At split factors the two unipotent-invariant lines have no \(D\)-fixed vector, giving precisely the subtraction in (4). Neither identity uses invariance of the first value under changing its old direction.

The determinant repair \(r\equiv389^{-1}\pmod d\) in the final paragraph pertains to the zero-\(U_q\) mixed graph. Inserting a forward \(U_q\) changes the actual degree by \(q\), so the corresponding local square conditions must be checked again before a nonzero interpretation.
