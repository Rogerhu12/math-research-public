# R3171 — The second wild layer already detects every rational primary thickness in the opposite rank-one Sha tower

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-second-wild-layer-already-detects-every-rational-primary-thickness-in-the-opposite-rank-one-sha-tower.md)。以下保留全部证明正文。

# The second wild layer already detects every rational primary thickness in the opposite rank-one Sha tower

Use $A=E_{225}$, the tame inverse-weight point character $\Phi$, the sufficiently large strong-ray split prime $p\equiv1\bmod 360$, and $H_n=\Sha(\Phi/K_n)[p^\infty]$ in its chosen CM component. Write $\gamma=1+p$ and
$$
       f_j(U)=\gamma^{\varphi(p^j)}\Phi_{p^j}(U/\gamma).
$$
For every $2\le j\le n$ one has
$$
                   f_j(\tau)H_n=pH_n,\qquad H_n[f_j(\tau)]=H_n[p].     \tag{1}
$$
For any list of $m$ indices from $[2,n]$, allowing repetitions,
$$
 H_n\left[\prod_{i=1}^m f_{j_i}(\tau)\right]=H_n[p^m],\qquad
                  \left(\prod_{i=1}^m f_{j_i}(\tau)\right)H_n=p^mH_n. \tag{2}
$$
In particular a single operator $f_2(\tau)$ reads the entire $p$-power filtration at every $n\ge2$. If the first original pure wild orbit has nonzero central value the lower bound $2$ may be replaced everywhere by $1$.

The same improvement gives the full local-image formula already at $j=2$ and $n=2$. Namely, writing $d=\lambda(\mathcal K_A^-)$ and $l_\chi$ for the order of the active localization of the full rank-zero Selmer group for $\bar\psi_A\chi^{-1}$, for every $n\ge j\ge2$,
$$
                         |H_n[p]|=p^d/l_\chi^2 .                       \tag{3}
$$
Thus the dimensions of these opposite socles, and the local image sizes of the original twists, are constant throughout that entire range. The same first-orbit qualification applies.

## Which results for the original curve enter

For the original axis the [endpoint sieve at conductor $p^3$](../notes/2026-12-12-nonvanishing-at-conductor-p-cubed-on-the-original-pure-wild-orbit-by-sieving-the-critical-angular-shell.md) already proves nonvanishing for every label of order $p^2$, and the bound $\lambda_p\le(1/2+o(1))p(p-1)$ for the unary degree. The [original primitive norm-kernel theorem](../notes/2026-12-12-the-exact-usual-primary-growth-from-the-second-wild-layer-and-elementary-primitive-norm-kernels.md) already identifies the original usual anticyclotomic dual $X$ as $\mathbf Z_p$-free of rank $2\lambda_p$, with paired residual blocks; it gives the full elementary primary group of the primitive norm varieties at every $j\ge2$. Its integral calculation gives $\Phi_{p^j}(\tau)X=pX$ for all those $j$. If the first primitive orbit is nonzero, all these conclusions on evaluation start at $j=1$ and $\lambda_p<(p-1)$ by the [first wild shell bound](../notes/2026-12-12-packing-short-eisenstein-rotations-and-a-lossless-quarter-power-bound-for-the-first-wild-layer.md).

The [full convolution square and its weight scale](../notes/2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md) identifies the full Katz degree $d=2\lambda_p$. This is also the degree obtained from the even-sign CM main conjecture on this same single CM slot. These earlier inputs improve the threshold in the [deep opposite-socle formula](../notes/2026-12-13-every-sufficiently-deep-rank-zero-twist-has-the-same-full-elementary-primary-group-and-reads-the-whole-opposite-socle.md). For the [rational multilevel quotient varieties](../notes/2026-12-13-one-rational-isogeny-on-a-rank-zero-abelian-variety-realizes-every-original-finite-selmer-group-inside-usual-sha.md) they allow $a=1$ for every thickness $m$: all their characters have rank zero, and $\prod_{j=a+1}^{a+m}\Phi_{p^j}(\tau)X=p^mX$. The displayed isogeny kernel, rational symmetric isomorphism and full order calculation there and in its sequels consequently apply at that lower level as well. Under first-orbit nonvanishing they apply at $a=0$.

## A balanced pairing on the opposite group

On $H_n$ there is a perfect alternating group pairing for which $\tau$ is self-adjoint. To detail the integral issue, use the GL$_2$-type model of the weight-two theta form of the self-dual character $\Phi$. At the selected coefficient place the local coefficient ring is $\mathbf Z_p$ since the tame character values have order dividing $p-1$ and $K$ is split. Choose the full-order model and a rational polarization whose adjoint fixes the totally real coefficient field, as on the modular quotient. On the selected two-dimensional $p$-adic Tate component its alternating pairing is a nonzero scalar times a unimodular alternating pairing. Divide by this scalar's $p$-power and use the coefficient idempotent to obtain an integral symmetric duality on this component, perfect on its Tate lattice. This defines an integral $p$-adic homomorphism to the dual on the component: one can take the idempotent times the scaled rational homomorphism and use saturation of the integral Tate homomorphism lattice. Equivalently an integral Tate map that is a rational multiple of an abelian-variety homomorphism lies in the $p$-adic completion of the homomorphisms, as a numerator killing the required $p^k$-torsion factors through $[p^k]$. The determinant of the induced self-dual representation is cyclotomic, and the two CM slots are mutual duals under this pairing.

The resulting Cassels–Tate pairing on the full selected coefficient-primary group over $K_n$ is perfect since the groups are finite. Compose its second argument with $c$, which exchanges the two CM slots. This yields a perfect pairing on the one slot $H_n$. It is alternating because Cassels–Tate for a symmetric duality is skew, $c$ preserves that pairing, $c^2=1$, and $p$ is odd. Invariance of Cassels–Tate under $\tau$ and $c\tau c=\tau^{-1}$ now make $\tau$ self-adjoint for the composed pairing.

Put $h=\dim_{\mathbf F_p}H_n[p]$. The nilpotence index of $\tau-1$ on $H_n[p]$ and on $H_n/pH_n$ is at most $h/2$ if $h>0$. Indeed filter $H_n[p]$ by the subgroups $p^{i-1}H_n[p^i]$. Each successive quotient
$$
       G_i=p^{i-1}H_n[p^i]\big/p^iH_n[p^{i+1}]
$$
has a perfect alternating pairing given on representatives by $p^{i-1}\langle x,y\rangle$ for $x,y\in H_n[p^i]$. This is well-defined; perfectness follows by dualizing the finite group filtration, or by separating the cyclic factors of order exactly $p^i$ from those of smaller and larger order in the evaluation against its dual. Each $G_i$ retains self-adjointness of $\tau$. A cyclic subspace in such a symplectic vector space is isotropic, so every Jordan block on $G_i$ has length at most $\dim G_i/2$. Nilpotence lengths add as upper bounds across a filtration. Duality gives the same upper bound on $H_n/pH_n$.

By the shared strict residual condition with $A$, the residual Selmer dimension for $\Phi/K_n$ is at most $d+p^n$, and its point rank is $p^n$, giving $h\le d$ as in the deep opposite-socle calculation. Thus the preceding bound is at most $\lambda_p$. The endpoint input above gives $\lambda_p<\varphi(p^j)$ for $j\ge2$ and, conditionally as stated, for $j=1$.

## Acting at all thicknesses

Let $T=\gamma^{-1}\tau-1$ on $H_n$ and $e=\varphi(p^j)$. Its reduction on both residual spaces is $\tau-1$. Up to the scalar unit $\gamma^e$ the translated polynomial equals
$$
                  p+pTg(T)+T^e,\qquad g(T)\in\mathbf Z_p[T].
$$
For $h=0$ the assertion is immediate. Otherwise write $b$ for an integer nilpotence bound strictly below $e$ as above. Since $T^b H_n\subset pH_n$, one has $T^eH_n\subset pTH_n$. The polynomial therefore takes $H_n$ into $pH_n$ and its image is all of $pH_n$ modulo $T(pH_n)$. The action of $T$ is nilpotent on the finite $p$-group, so the image is all of $pH_n$. On $H_n[p]$ the polynomial kills every element since $T^e$ does. Finiteness and equality of the image sizes give the exact kernel in (1).

Each of these operators sends $H_n[p^k]$ into $H_n[p^{k-1}]$ because it kills $H_n[p]$. Their product consequently kills $H_n[p^m]$ and has image $p^mH_n$ by (1). Comparison of orders proves (2). Finally the original primitive group at $j\ge2$ has order $p^d$ and is already killed by $p$. Apply the [single translated-kernel formula](../notes/2026-12-13-all-deep-translates-of-the-inverse-weight-kernel-in-one-usual-sha-tower-stabilize-at-rank-zero-central-components.md) and (1) to obtain (3); the proof of that formula at $j=2$ only needs the rank-zero result supplied by the endpoint sieve. This identifies the full rational $p$-filtration on the opposite rank-one tower while leaving the order at the untranslated original center open.
