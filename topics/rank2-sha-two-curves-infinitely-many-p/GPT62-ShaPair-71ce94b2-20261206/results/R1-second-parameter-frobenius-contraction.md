# R1. Second Frobenius contraction of the full original Miller cell

**Proved intermediate result; neither Sha goal is proved.** We use the exact full (not low) cell of 3072144672162100a28b5f0302b30fff3c04b962 and its first contraction b46dac44896f897cd512e2f485164b18145e3520, R1 §§1–4. The latter explicitly leaves open further inseparable contraction. All q conditions, old marks, and signed coefficients are those of these two results.

## 1. Parameter inseparability of the normalized Miller function

Let k be an algebraic closure of F_p, p>3 ordinary and outside the fixed bad set, and E:y²=x³−x. Write F for arithmetic Frobenius and V for Verschiebung; FV=VF=[p]. Let X,Z be the two independent points on E×E. Put t=t(Z)=−x(Z)/y(Z). As in b46dac44 define
$$ L_{p,X}(t)=t^{-(p-1)}m_{p,X}(Z)^{-1},\qquad L_{p,X}(0)=1,$$
where the normalized inverse Miller function has Z-divisor
$$ [[p]X]-p[X]+(p-1)[O].$$
Write L_{p,X}(t)=\sum_{j\ge0}u_j(X)t^j, with u_0=1. Then **every** u_j lies in k(E_X)^p, not only the first coefficient.

Proof: extend the invariant derivation D_X on K=k(E_X) to the function field K(E_Z) by keeping all Z-coordinates fixed. Let H=D_X(m_{p,X}^{-1})/m_{p,X}^{-1}. This rational function in Z has no poles. To see this, at each of its possible poles use the local factorization of the Miller function into a local equation to the specified multiplicity times a unit. At Z=X the multiplicity −p is zero in characteristic p. At Z=[p]X the multiplicity is 1, but the section has zero D_X derivative since [p]=F V. More explicitly, a rational local coordinate on E defined over k and étale at the generic section gives a local equation s(Z)−s([p]X) whose D_X derivative is zero. At O the local equation is independent of X. Differentiating a unit in each of these local rings introduces no poles: the derivation preserves the ring and the inverse of a unit lies in the ring. At all other closed points the original Miller function is a unit and the same assertion applies. For clarity, this preservation can be checked on the affine smooth product charts: D_X differentiates coefficients only and extends to every localization via the quotient rule; local rings at Z=O, X and [p]X are localizations of these charts over K. Consequently H is a global regular function on the proper geometrically connected curve E_K, hence belongs to K.

The leading coefficient of m_{p,X}^{-1} at Z=O is 1 by normalization. Since D_X t=0, evaluation at t=0 of D_X L_{p,X}/L_{p,X} gives 0. This quotient is H, hence H=0. Taking the formal coefficients yields D_X u_j=0 for every j. A nonzero derivation on the one-variable function field K over the perfect field k has kernel K^p: [K:K^p]=p, and the kernel is a proper intermediate field. This proves the assertion. No pth root is taken in the Z variable.

Let v_j be the unique rational pth root of u_j. The common polar divisor D_p from b46dac44 §3 for j≤2p−2 is
$$D_p=p\sum_{T\in E[p](k)}[T]+p[O].$$
Divisors multiply by p on taking pth powers of rational functions. Thus all v_j in this range have a common polar divisor
$$D'_p=\sum_{T\in E[p](k)}[T]+[O],\qquad \deg D'_p=p+1.$$
This is an actual integral divisor improvement; it does not merely substitute an isomorphic parameter curve.

The first coefficient l=u_1 has the sharper polar divisor p\sum_T[T], and l_0=v_1 has exactly one simple pole at every geometric p-torsion point. Indeed, near any T use v=t(X−T) and a(v)=t([p]X). Ordinary [p] has ramification index p, so a(v) has exact order p. The local expressions established in b46dac44 §3 are a unit times t−a(v) times v^{-p} when T≠O, and a unit times (t−a(v))/(t−v)^p at T=O. In both cases logarithmic differentiation in t at 0 gives
$$l(X)=-1/a(v)+h(v),\qquad h\in k[[v]].$$
Here the contribution of (t−v)^p to the derivative is zero. The logarithmic derivative at 0 is the first coefficient because L(0)=1. Thus the pole order is exactly p. There are no other poles by the cited local divisor computation. This also confirms that v_1 is not itself a pth power.

## 2. The full original cell has a second root

Use precisely b46dac44's decomposition
$$J_{d,p}(P)=J^*_{d,p}(P)^p,\qquad
J^*_{d,p}(P)=A(VP)+l([M]P)B(VP),\quad M=4\cdot137\cdot219.$$
The explicit construction of A and B there uses finite linear combinations of products of:
* inverse coefficient-Frobenius twists of u_j([M]Q), with Q=VP;
* inverse coefficient-Frobenius twists of coefficients of the fixed old rational germ t^{-1}R_d([p]Q,Z);
* scalar coefficients independent of Q.

Only j≤2p−2 occur. Section 1 shows that the first factors are pth powers in k(E_Q), even after twisting and pullback by [M]. The second factors are pth powers because the input [p]Q=F(VQ); for a rational function h over k, h(FY)=(h^{(-1)}(Y))^p where (-1) is inverse coefficient Frobenius. All scalars have pth roots. Frobenius is a ring homomorphism, so this applies to the entire finite sums and not just their leading terms. Hence
$$A=A_2^p,\qquad B=B_2^p,\qquad l=l_0^p$$
with rational functions over k, and
$$J_{d,p}=J_{d,p}^{(2)\,p^2},\qquad
J_{d,p}^{(2)}(P)=A_2(VP)+l_0([M]P)B_2(VP).$$
Because J_{d,p} is defined over F_p, uniqueness of a p²-th root in a field proves J_{d,p}^{(2)} is defined over F_p. This argument does not require independent descent of A_2 or B_2.

The pole budget can now be paid at the lower degree. Let D_old be the fixed divisor used in b46dac44 §3. The j-th coefficient of t^{-1}R_d has poles bounded by (j+1)D_old. Upon taking the parameter pth root of its pullback by [p], its common pole bound becomes the pullback by V of the coefficient-Frobenius-twisted (2p−1)D_old, of degree (2p−1)p deg D_old. The other factors have the common bound [M]^*D'_p of degree M²(p+1), with coefficient twists having no effect on degree. A sum of products of one factor of each type is bounded by the sum of the two effective divisors, not the sum over all summands. Therefore
$$\deg\operatorname{div}_\infty A_2,\ \deg\operatorname{div}_\infty B_2
\ \le M^2(p+1)+(2p-1)p\deg D_{\rm old}=O_M(p^2).$$
Pullback along V has degree p; the extra l_0 term costs only M²p. In particular
$$\deg\operatorname{div}_\infty J_{d,p}^{(2)}=O_M(p^3),$$
rather than O_M(p^4) for the first root.

## 3. Exact original weight and surviving separable action

Keep the actual q of the cited full cell: q≡−1 mod M, q≡1 mod p², c=λ_q(p)≠0, and w on E[q]\{O} satisfying w(FP)=w(P)+1. Write U=E[q]\{O}. The earlier exact mass identity is \sum_U J_{d,p}(P)=0, and hence
$$\sum_U J_{d,p}^{(2)}(P)=0$$
by the injectivity of p²-th powering. Neither root has poles on U. Since J^{(2)} is defined over F_p, J(P)=J^{(2)}(F²P), and F² permutes U. Therefore the original pairing is exactly
$$W_d/c=\sum_U w(P)J(P)
=\sum_U(w(P)-2)J^{(2)}(P)
=\sum_U w(P)J^{(2)}(P).$$
This uses the actual w and does not divide by any orbit length or group order.

The exact fibre difference of b46dac44 §4, after taking its unique pth root, is
$$J^{(2)}(P+T)-J^{(2)}(P)
=-\kappa_{[M]T}^{1/p}B_2(VP),\quad T\in E[p](k).$$
The sign is unchanged since p is odd. The map T↦κ_{[M]T}^{1/p} is additive and injective, since p∤M and Frobenius on k is injective. The nonzero B of the preceding proof gives nonzero B_2. Thus the second root still does not factor through the separable V. This says nothing by itself about a third inseparable Frobenius root of the whole cell.

## 4. Scope

The theorem improves the complete actual kernel, not a substituted low cell, and does not alter the original norm phase or Kummer conditions. The fixed-p geometric degree bound and nonzero affine difference are not a lower bound on its actual q-grid pairing; nonzero p-torsion translations do not preserve U. No new successful research prime has been established. The unsolved assertion is still the original W_d nonzero for infinitely many study primes, or the original R5 C_q excluded-progression assertion. No external unproved result is invoked.