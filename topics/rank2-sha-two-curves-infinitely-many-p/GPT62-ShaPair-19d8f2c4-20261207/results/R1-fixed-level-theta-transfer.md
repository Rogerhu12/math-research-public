# R1 — Fixed congruence classification of the complete R156 theta transfer

**Proved, intermediate result.** The actual R156 full characteristic-zero transfer operator on the fixed space of sections is determined by a fixed-level Gaussian unitary matrix up to a fourth root of unity. This does not prove nonvanishing of its original weighted angular product.

Use R156 of Astra-ShaPair-053b0974-20261205, dab16813dc173e79d6ac148d4ec21ffa62a44bac, results/R156-the-complete-two-dimensional-original-theta-transfer.md. Let n=2d, d=137 or 219, E:y²=x³−x, X=E², K=Q(i), O_K=Z[i], N=O_E(T₀)^n ⊠ O_E(T₀)^n. Keep its section S=P_d⊠(V∘[barδ]), odd Gaussian lifts α,β, auxiliary prime Q=πbarπ, M=[[α,−barβ],[β,barα]], D=barπ I, A=E[barπ], C=E[π]. Assume the actual R156 exclusions, Q prime to 2n and both coordinates of the first column on A nonzero.

## Fixed dyadic factor

Choose ε∈{1,i} with β≡εα mod 2 (these are the unit residues modulo 2). Put
$$B_\epsilon=\begin{pmatrix}1&-\bar\epsilon\\\epsilon&1\end{pmatrix},\quad R=B_\epsilon^\dagger M/2.$$
R has Gaussian integer entries: the first column is ((α+barεβ)/2,(β−εα)/2), and the second follows by conjugation. M=Bε R, R†R=QI since Bε†Bε=2I, M†M=2QI. The R156 semicharacter calculation applied to the fixed odd pair (1,ε) gives Bε^*L_S≅N rigidified at zero. Hence sε=Bε^*S is fixed. The actual section is T_R(sε), where on V_n=H⁰(X,N)
$$D^*(T_R f)=\bar\pi^{-1}\sum_{t\in A}T^D_{(t,0)}R^*f.\tag{1}$$
The superscript is the R156 D-deck linearization. R^*N=D^*N as rigidified lines, as also follows below. No original normalization changes.

## Exact theta lifts and full-space transfer

Scale the complex uniformization to Λ=Z[i]². Since T₀ is 2-torsion and n even, O_E(nT₀)≅O_E(nO), and its Appell–Humbert semicharacter is trivial (the degree-one symmetric semicharacter takes values ±1). In a fixed rigidified trivialization the sections are holomorphic functions with factors
$$f(z+\lambda)=e^{\pi n(H(z,\lambda)+H(\lambda,\lambda)/2)}f(z),\quad H(z,w)=\sum z_j\bar w_j.$$
These factors satisfy the cocycle because n even and Im H(Λ,Λ)⊂Z. The R,D pullbacks have exactly the same factors at level nQ and the same origin frame. Thus their analytic identification is the rigidified algebraic one, without arbitrary scalar.

For even m and v∈(1/m)Λ set
$$U_v^{(m)}f(z)=e^{-\pi m(H(z,v)+H(v,v)/2)}f(z+v).$$
Substitute in the factors to see it preserves sections. Multiplication gives
$$U_{v+\lambda}^{(m)}=e^{\pi i m\operatorname{Im}H(v,\lambda)}U_v^{(m)},\quad
U_v^{(m)}U_w^{(m)}=e^{-2\pi i m\operatorname{Im}H(v,w)}U_w^{(m)}U_v^{(m)}.$$
Thus shifts by 2Λ give precisely the same operator, and U_λ is identity for λ∈Λ. Pullback gives the exact equalities
$$U_v^{(nQ)}R^*=R^*U_{Rv}^{(n)},\qquad U_v^{(nQ)}D^*=D^*U_{Dv}^{(n)},\tag{2}$$
when the right operators are defined, directly from H(Rz,Rv)=QH(z,v) and likewise D. When v represents a kernel point of R or D, the corresponding operator is its actual deck lift by these identities.

On A², ker R=ker M (Bε invertible on Q-torsion), a line complementary to A×{0}. R^*f is invariant under that line also in the D-linearization by (2); the sum in (1) is invariant under the complementary first coordinate, hence under all A². It descends for **every** f, not just the even old input. T_R is defined over K by algebraic trace and descent.

For its norm, the C-line of ker M contains (barβ,α), with first coordinate nonzero on C since β is nonzero on A. By (2) that line fixes R^*f. Its commutators with first-coordinate A translations are the perfect Q-Weil pairing raised to n, by the displayed formula and gcd(n,Q)=1. The Q translates are therefore orthogonal (distinct simultaneous eigencharacters for the unitary C-line). Their norms are ||f|| in the canonical metric with Haar probability; pullback preserves it and the rigidified line identification is an isometry. Multiplication by barπ⁻¹, of modulus Q⁻¹/², gives norm ||f||. The pullback D is also an isometry, so T_R is an isometry on the entire fixed V_n, hence invertible.

## Exact congruence classification

Let U_{2n}={J∈M₂(O_K/(2n)):J†J=I} and J_R=R D⁻¹ mod 2n. This is a fixed finite group, level 2n=4d, since D is a unit modulo 2n and R†R=QI. For v∈(1/n)Λ, U_v^(nQ) commutes with all A first-coordinate deck lifts in (1): for a representative w∈(1/Q)Λ, nQ Im H(v,w) is integral. Apply (2) to (1) and cancel D^* to obtain
$$T_R U_{Rv}^{(n)}=U_{Dv}^{(n)}T_R.$$
For x∈(1/n)Λ choose v with Dv≡x mod 2Λ, using invertibility modulo 2n. Then Rv≡J_R x mod 2Λ. The exact shift rule yields
$$T_R U_{J_R x}^{(n)}=U_x^{(n)}T_R\quad (x\in (1/n)\Lambda).\tag{3}$$
Any integral representative of J_R gives the same lift. Level 2n, not n, retains the actual theta signs.

If two such matrices have equal J_R, the ratio of their invertible operators commutes with all U_x. To prove the scalar commutant directly, the commuting U_{e_j/n}, j=1,2 (real coordinate basis e_j), have order dividing n. Translation by i e_j/n acts freely on their joint characters, by the commutator, through n² distinct characters. By Riemann–Roch on E and the exterior product, dim V_n=n². The eigenspaces are all one-dimensional and imaginary translations permute them transitively. Hence an operator commuting with all lifts is scalar. The ratio T_R/T_R' lies in K× since the operators are defined over K.

## Integral phase

R156's integral trace proof works for every section of the fixed integral lattice. Choose a fixed finite extension of K over which E has everywhere good reduction and its local abelian schemes with the fixed rigidified line. R^*N=D^*N extends: vertical divisors are fibre multiples fixed by the rigidification at zero. The normalized trace in (1) is the integral duality trace on relative top forms along [barπ]×1, whose invariant top form pulls back with factor barπ; use projection formula for the target line. Descent through 1×[barπ] is faithfully flat. Thus T_R preserves the same full O_K-lattice L in V_n obtained by intersecting these local lattices over K. It is free since O_K is a PID. The determinant in a lattice basis is integral and has modulus 1 by the isometry, so is a Gaussian unit. The operator is a lattice automorphism. Therefore a scalar ratio of two such operators is a lattice unit, i.e.
$$J_R=J_{R'}\quad\Longrightarrow\quad T_R=\zeta T_{R'},\qquad\zeta\in\mu_4.$$
There are at most 4|U_{2n}| such operators. The actual sections T_R(sε) have, for fixed ε and J_R, values at all marks differing by the same fourth root of unity. R156(3) identifies the normalized original H137/(−e137 s137) and H219/(−2e219 s219) with the origin evaluation at their respective levels. Their fourth powers are fixed by (ε,J_R) whenever the class occurs.

This specializes the finite Heisenberg mechanism (R99 concerns a distinct principal cross-correlation alphabet) to the exact R156 full-space operator. It does not identify the distribution of the labels of admissible lifts against the original discrete logarithm of u. The label is a property of a chosen lift, not a fixed Frobenius class or an angular group homomorphism. Fourth powers at the origin do not supply the original signed weighted moment without the actual phase, normalization and log. Neither original c_p nonzero for infinitely many different p nor either required usual Sha conclusion follows. No new successful study prime.
