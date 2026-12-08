# Independent algebraic logarithmic forms at successive ordinary division levels

Continue with the physical split CM prime, both local places, the normalized original section \(s_1\) and its measure from [the curvature cover and its first-layer residues](2026-12-08-the-ordinary-curvature-cover-and-its-actual-first-layer-residues.md). For every sufficiently large such \(p=\pi V\) and every \(k\ge1\), let \(Q=Q_{k,c}\) run over the **primitive** points of \(E[V^k]\), corresponding to \(c\in(\mathbf Z/p^k)^\times\) as in the [complete additive Fourier identity](2026-12-08-the-exact-fourier-duality-of-the-two-old-theta-sections-on-the-opposite-cm-division-towers.md). The masses of these actual unit cosets are \(b_{k,Q}=V^{-k}s_{\rm rig}(Q)f(Q)\). They are units at the physical place: here the support of the section divisor consists of the fixed old kernels, and the primitive étale point and origin or any old nonzero pole have disjoint reductions. These masses sum to zero for each \(k\).

Define the algebraic number
\[
       B_{k,Q}=-\frac{p^k}{d}\sum_\gamma \gamma\,a([\gamma]Q),
       \qquad {\cal B}_{p,k}=\sum_{Q\ {\rm primitive}} b_{k,Q}\log_\pi B_{k,Q}.
 \tag{1}
\]
The six \(\gamma\)'s are precisely twice the six CM arguments in the old section's sigma product; they do not vary with the level or prime. Reduced zeta at each of these torsion points is algebraic. Equivalently the logarithmic derivative in (1) is that of the genuine reduced Weyl translate of \(s_1\). In particular \(B_{1,Q}\) is exactly \(B_Q\) of the preceding note.

For all \(k\), there is a double-precision estimate
\[
       v_\pi\big(\log_p(1+p)H'_1(0)-{\cal B}_{p,k}\big)\ \ge\ 2k.
 \tag{2}
\]
Moreover for the fixed physical embedding the entire family
\[
                    {\cal B}_{p,1},{\cal B}_{p,2},\ldots
 \tag{3}
\]
is linearly independent over the embedded algebraic numbers. Hence if the original derivative vanishes, it is approximated at all those precisions by nonzero, linearly independent logarithmic forms evaluated at the very same physical prime. In particular no exact identity under taking norms or summing children can make these finite forms stabilize in a finite-dimensional algebraic-linear space. This statement does not forbid their convergence to zero.

## Exact first moments and the accuracy

The full Amice transform at \(c+p^k\mathbf Z_p\), divided by its nonzero mass, is the normalized Weyl translate at \(Q\), with invariant variable \(\epsilon_k\log(1+T)\), \(\epsilon_k=\Omega_*(\pi/V)^k\). Its logarithmic derivative at zero therefore gives the exact conditional first moment
\[
 t_{k,Q}:=\frac{\int_{c+p^k\mathbf Z_p}x\,d\mu(x)}{b_{k,Q}}
           =\epsilon_k\sum_\gamma\gamma a([\gamma]Q)
           =-d\Omega_* B_{k,Q}/V^{2k}.
 \tag{4}
\]
To verify that the factor in the middle is the appropriate reduced derivative, each sigma factor contributes \(\gamma\zeta(\gamma q)\) at a complex lift \(q\), and the Weyl translation contributes \(-d\bar q/A_\Lambda\). Their sum is the displayed reduced expression because \(\sum N\gamma=d\). This computation is of the finite Taylor germ in the Fourier identity. On the opposite, connected side it equals \(D\log s_{1,V}(Q)\), where \(s_{1,V}\) is the actual integral translated theta series in that formal disk. The latter equality also follows by differentiating the torsion rigidification identity of that theorem; a scalar choice in its value cannot change this derivative.

Since the measure is bounded and \(b_{k,Q}\) a unit, \(t_{k,Q}\in c+p^k\mathcal O\). In particular \(B_{k,Q}\) is a physical unit. On the original coset expand \(\log_p x\) about \(t_{k,Q}\). The linear term has integral exactly zero by the definition of the mean, and each term of degree \(j\ge2\) has valuation at least \(jk-v_p(j)\ge2k\) for \(p>3\). The sum converges uniformly. The common factor \(-d\Omega_*/V^{2k}\) in the logarithm of the mean contributes zero after summing the masses. This proves (2). The refinement identity for the means themselves is exact:
\(
    b_{k,Q}t_{k,Q}=\sum_{Q'\rightarrow Q}b_{k+1,Q'}t_{k+1,Q'}.
\)
The parents are obtained by the actual physical labels (on the opposite curve \([V]Q'=[\pi]Q\)). Applying a logarithm to the means before summing is the source of the nonconstant forms in (3).

## A nonzero component of exact conductor at every layer

Let \(e=p-1,\ e_k=ep^{k-1}\). The one-sided division field \(F_k=K(E[V^k])\) has Galois group \((\mathbf Z/p^k)^\times\) and is totally ramified of degree \(e_k\) at \(V\): the local height-one Lubin–Tate action already gives the whole possible scalar group. Fix a primitive \(q\) at level \(k\), take the integral \(\mu_e\)-eigenparameter \(w\) at \(V\) constructed in the preceding note, and write \(w_q=w(q)\), of valuation \(1/e_k\). Let \(\tau\) generate the last wild subgroup for \(k\ge2\), acting by \(1+p^{k-1}\). Then
\[
  D_q:=w(\tau q)-w(q),\qquad v_V(D_q)=1/e.
 \tag{5}
\]
Indeed \(\tau q=q+R\) with \(R\) primitive first-layer connected torsion. In an integral formal group parameter \(F(X,Y)-X=Y\) times a unit at such \(X,Y\). Both \(w_q\) and \(D_q\) are multiplied by the same \(\lambda\) under \(q\mapsto[\lambda]q\), \(\lambda\in\mu_e\). In this assertion one uses the actual \(\mathbf Z_p^\times\)-Teichmüller lifts at level \(p^k\), not arbitrary integer representatives of their reductions modulo \(p\).

The two opposite-place series which govern the first-layer proof are integral near the origin:
\[
 s_{1,V}(w)=c_6 w^6(1+c w^6+\cdots),\qquad
 T(w)=wD\log s_{1,V}(w)/6=1+c w^6+O(w^7).
 \tag{6}
\]
The coefficients of the remainders are integral, and \(c_6,c\) are units for all sufficiently large study primes, from the actual order six and nonzero twelfth coefficient in the preceding note. At \(q\) one has \(b_{k,q}=s_{1,V}(q)/V^k\) and \(B_{k,q}w_q/(-6p^k/d)=T(w_q)\). The logs of \(w([\lambda]q)\) in the second expression are constant as \(\lambda\) varies, and thus vanish under the nontrivial character \(\lambda^{-6}\).

If \(k=1\), the faithful tame projection is nonzero for both rows by (13) of the preceding note. For \(k\ge2\), first apply \(\tau-1\), then sum against \(\lambda^{-6}\). The first row has leading term \(6e c_6 w_q^5D_q/V^k\). Indeed \(v_V(D_q)>v_V(w_q)\), so the linear Taylor term from \(w^6\) has strictly lower valuation than every nonlinear term and every term from the higher integral coefficients. For the logarithmic row do **not** approximate \(\log T(w_q)\) itself by its linear term on deep torsion. Instead
\[
       \log T\big(w(\tau q)\big)-\log T(w_q)
           =\log\!\left(T(w_q+D_q)/T(w_q)\right).
\]
The argument minus 1 is \(6c w_q^5D_q\) to strictly higher valuation. This has valuation \(5/e_k+1/e>1/e\), so the logarithm preserves that leading term, uniformly for each \(k\). Afterwards the \(\lambda^{-6}\)-sum multiplies the leading term by \(e\) and gives a nonzero number. This argument uses only the one opposite-place logarithm to certify a nonzero Fourier component in the abstract multiplicative group. The value in (1) is always the physical logarithm.

For clarity, pass to the cyclic group \(C_k=(\mathbf Z/p^k)^\times/\mu_6\). The classes \([B_{k,Q}]\) modulo torsion and the actual \(b_{k,Q}\) both factor through this quotient as functions of their label. The indicated tame character is faithful on the tame quotient of order \(e/6\); applying \(\tau-1\) requires the wild part to have full order \(p^{k-1}\). Hence the opposite-place tests prove that some algebraic Fourier scalar of the \(b\)-row at a character of exact order \(e_k/6\) is nonzero, and that the abstract cyclic rational module generated by \([B_{k,q}]\) has a faithful rational cyclotomic component. After extending scalars this latter cyclic vector has nonzero projection to each character of that order, including the inverse character needed for the \(b\)-scalar. It follows that the tensor \(\sum_Q b_{k,Q}\otimes[B_{k,Q}]\) has nonzero projection to exact conductor \(p^k\) on its multiplicative factor.

For any finite set of layers, work in \(F_m\) at the largest layer in a putative dependence, acting only on the multiplicative factor of each tensor. The exact-conductor component of the top tensor just proved is nonzero; the lower tensors are all killed by that projector. This proves their linear independence over \(\overline{\mathbf Q}\). All of the arguments of the logarithms are physical units. The physical logarithm is \(\mathbf Q\)-linearly injective on their abstract multiplicative span modulo torsion, by the finite-local-field unit kernel. Baker–Brumer therefore preserves that independence after extension of scalars to algebraic numbers. This proves (3).

The precision in (2) is a lower bound on a **difference**, valid at the original \(p\). When \(H'_1(0)=0\) it implies \(v_\pi({\cal B}_{p,k})\ge2k\) on this whole sequence. The nonzero exact-conductor components prove neither a physical upper bound for any of these valuations nor a lower bound on the limit.