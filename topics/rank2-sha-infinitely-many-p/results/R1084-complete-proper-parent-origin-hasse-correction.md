# R1084：完整proper类群的真实父点起点与Hasse修正

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

本条保留每个父点的真实Artin起点，以同一proper理想在全部父点上的同源给出其相对变化，最后才用完整第一矩消去唯一共同常数。得到的是原整体必要等式，不是假定任何个别父点为零。

Let E=389a1, and let p>=11 be a sufficiently large supersingular prime of full mod-p^2 image, outside the fixed exceptional primes in the mixed ring-class proof. Let O be any imaginary quadratic order of conductor c prime to p*389, with units +/-1, p and 389 split in its field K and prime to its discriminant. Suppose h=|Pic(O)| is prime to p. Let q be inert in K, prime to c*389*p, with rho_E(Frob_q) conjugate to diag(1+p,-1-p) modulo p^2. Choose either of the actual horizontal 389 ideals and keep that flag. The following formulas use the previously established Hasse counterterm H_I and h_I for the genuine indexed q-derivative. We show how all the nonconstant CM origin terms in the second reading can be computed from prime-to-p isogenies on a complete proper class group. No choice of a favorable Artin origin separately at the different parents is made.

The complete integral mixed source, including every prime-to-p face and every old ideal class, is proved in [the preceding source theorem](R1084-complete-proper-mixed-source-all-ss-p.md). Its vanishing under bad usual Sha is the only arithmetic premise here.

## Eliminating the parent-dependent origins without omitting them

At a chosen split p-adic place all baseline centers lie in the unramified ordinary CM setting. Let C=Pic(O). For y in C let Y_y denote the marked ordinary canonical center after the original etale p^2 quotient, including the q frame identifying the nonsplit torus and the actual 389 direction. The p^2 etale quotient acts as a fixed horizontal ideal on Pic(O); it permutes the full group and respects all prime-to-p flags. For each y choose an arbitrary allowed etale basis x_y of its ordinary p-divisible group. The q-derivative is the single-disk differential of the actual full group map Phi_I at that marking. Denote its tame readings by F_y=h_I(Y_y), H_y=H_I(Y_y). The q-Artin starting label is the one transported by the trace over B_n. Changing within the q-prime-to-p complement does not alter the norm in the definition of Y_n. Translation by any q Cartan element changes the full integral indexed differential by p times a wrap-around sum and a multiple of a_q f_*, hence does not affect its integral linear operations h,J,H mod p. The full q complement, the two independent local p and q indices, and the chosen 389 line are retained.

Choose the physical p^2 initial exponent a_y in the single disk as in the original local proof. Only its principal index j(a_y) is relevant. Prime-to-p ambiguity in the p component is Teich and changes no such index. Define
  xi_y=j(a_y)+2L(Y_y,x_y).
The two summands change by opposite amounts under x_y -> b x_y. The complete formal-log computation, now applied to all y and then added in the common unramified coefficient ring, gives under bad
  sum_y F_y=0,       sum_y (H_y+xi_y F_y)=0.
In fact the same A_p with v(A_p)=(p-1)/p multiplies the first entire unramified sum, and the second has factor -p. Thus the first sum vanishes mod p before canceling its contribution mod p m_L. This proof makes no assertion of vanishing at any individual y.

For each s in C choose one proper integral invertible O-ideal coprime to p,q,389,c representing s, used at every parent. Write psi_s:Y_y->Y_(s y) for the resulting prime-to-p isogeny, with the transported markings. Its degree n_s is independent of y. A full q frame need only agree up to the relevant nonsplit Cartan translation; its action on F_y,H_y as above is trivial mod p. The level-one Hasse correction is unaffected by all tame frame translations. Write
  K_s(y)=L(Y_(s y),psi_s x_y)-L(Y_y,x_y).
This is basis-independent and is computed entirely from the ordinary tame edge by
  K_s(y)=[ n_s^(-w) psi_s^* E_w - E_w ]/(pw A) at Y_y.
The expression is also valid for composite-degree ideals, by composition of isogenies and the same exact factor n_s. Put bar K_s=(1/h)sum_y K_s(y).

We verify the crucial effect on the true p-Artin exponent. The prime-to-p ideal induces at all conductors the same Artin translation (or throughout its inverse if using the opposite reciprocity). In the p-coordinate C_p of G_(p^2 q) its exponent is fixed, independent of y, because the extension is abelian. An element of B_n lifting the same old class s exists by surjectivity. Compared to this lift, the raw ideal's p-index is a single constant for s; the sign of the resulting correction depends only on the common initial Artin convention. Any choice among B_n lifts of an old class differs in its local p^2 part only by a tame Teich element, and in its q part by the complement already included in I. Thus these choices introduce no further y-dependent correction. For the transported p^2 origin on the single-disk deformation, the homomorphism criterion gives Q_target=Q_source^(n_s) in etale bases x_y and psi_s x_y. Consequently the exponent j(a_y) changes under raw transport by j(n_s), and conversion to the actual B_n-translated initial origin adds the SAME constant u_s for every y. We may compute xi_(sy) in the basis psi_s x_y since it is basis-independent. This proves
  xi_(s y)-xi_y=2 K_s(y)+j(n_s)+u_s.
Only the existence of this common u_s was used; we do not assign its value by an unproved sign rule. Summing over the full class group and dividing by its p-unit order yields the exact identity
  j(n_s)+u_s=-2 bar K_s.
Thus, including its actual Artin correction, xi_(s y)-xi_y=2(K_s(y)-bar K_s).

We can now remove all nongeometric parent origins from the complete necessary condition. Put
  V_y=(1/h)sum_(s in C) (K_s(s^(-1)y)-bar K_s).
Averaging the last difference identity with the target fixed gives 2V_y=xi_y-(1/h)sum_z xi_z. The native first moment kills just the one common term. Under bad the complete second constraint is therefore precisely
  sum_y H_y + (2/h)sum_(s,z in C) K_s(z) F_(s z) = 0.              (*)
In the second formula the mean bar K_s vanished because sum_z F_(sz)=0 for every s. Replacing any ideal by another representative of s changes K_s(z) only by a constant (by the identity with xi, or directly by principal CM endomorphism and the p-basis change); the paired sum is unchanged. This is an identity of full proper class sums, including the true q weights. Neither K_s nor F_y has been assumed individually constant or zero.



The definitions of L, K, the integral operators h and J, and the full indexed q complement are those of [the actual Hasse edge proof](R1084-tame-hasse-counterterm-actual-edges.md); the original formal-log comparison is [the mixed p²q proof](R1084-mixed-p-squared-fermat-moment.md). All displayed identities in this result are reduced modulo p after these integral operations. The denominator h is allowed only because the full proper class number is prime to p. No averaging by the order-p q coordinate or the order-p ramified p² coordinate occurs.
