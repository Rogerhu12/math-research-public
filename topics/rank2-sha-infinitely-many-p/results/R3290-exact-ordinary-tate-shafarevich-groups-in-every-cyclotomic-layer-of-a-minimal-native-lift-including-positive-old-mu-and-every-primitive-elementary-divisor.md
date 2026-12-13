# R3290 — Exact ordinary Tate–Shafarevich groups in every cyclotomic layer of a minimal native lift, including positive old mu and every primitive elementary divisor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-exact-ordinary-tate-shafarevich-groups-in-every-cyclotomic-layer-of-a-minimal-native-lift-including-positive-old-mu-and-every-primitive-elementary-divisor.md)。以下保留全部证明正文。

# Exact ordinary Tate–Shafarevich groups in every cyclotomic layer of a minimal native lift, including positive old mu and every primitive elementary divisor

Use $E:y^2=x^3+225$ and the [integral cyclotomic Tamagawa and matrix comparison](../notes/2026-12-13-the-integral-cyclotomic-tamagawa-quotient-all-higher-fitting-ideals-and-recovery-of-the-full-original-iwasawa-module-from-one-native-steinberg-matrix.md). Fix a sufficiently large split ordinary prime $p$. Write $\mu=\mu_E\in\{0,1\}$ and $\lambda=\lambda_E$ for the primitive ordinary invariants of the original curve on the trivial Teichmüller component, and $k=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$. Choose $a\ge2$, put $P=p^{a-1}$, and require
$$
                             (p-3)P>\lambda.                               \tag{1}
$$
For every fixed eligible $p$ this holds at all sufficiently large depths. Take any minimal native lift $g$ of depth $a$ in the preceding theorem: the coefficient place has ring $\mathbf Z_p$, there are $k$ positive Steinberg markers with exact $v_p(v+1)=a$, and the usual $\operatorname{Sel}(\mathbf Q,A_g)$ is zero. Negative exact-depth markers, if present, are allowed. Such lifts exist by the residual basis construction. Let $\mathbf Q_n$ be the degree-$p^n$ cyclotomic layer, and denote the usual coefficient-place primary Tate–Shafarevich group of the genuine modular abelian variety of $g$ over that layer by $G_n$.

All the $G_n$ are finite. In each layer the Mordell–Weil group of that variety has rank zero, and every finite-order cyclotomic twist of $g$ has nonzero central value. For $n<a$ the group $G_n$ vanishes. For $n\ge a$ put
$$
            b=n-a+1,\qquad L=p^n-P,\qquad d=\lambda+kP.
$$
If $\mu=0$, then as abelian groups
$$
                            G_n\simeq(\mathbf Z/p^b)^d.                    \tag{2}
$$
More precisely the actual subgroup under restriction in the infinite Selmer group is its entire $p^b$-torsion.

If $\mu=1$, use the elementary divisors of the original module over the discrete valuation ring $D=\mathbf F_p[[T]]$, $T=\gamma-1$:
$$
 X_E/pX_E\simeq D\oplus\bigoplus_{i=1}^{k-1} D/(T^{t_i}),\qquad
             h_E=\lambda-\sum_{i=1}^{k-1}t_i,\qquad h=P+h_E .
$$
Here $h_E\ge0$. Then
$$
      G_n\simeq
       (\mathbf Z/p)^{L-h}\ \oplus\
       (\mathbf Z/p^b)^{d-h}\ \oplus\
       (\mathbf Z/p^{b+1})^{h}.                                           \tag{3}
$$
In both cases the total length is $\mu(p^n-P)+(n-a+1)d$. None of the ranks or multiplicities in (2) or (3) depend on the auxiliary level beyond $p,a,k$.

There is also a description with the actual action of $\Gamma=\operatorname{Gal}(\mathbf Q_\infty/\mathbf Q)$. Write $W=\gamma^P-1$, $C_n=(\gamma^{p^n}-1)/W$ for $n\ge a-1$, and $X=X_g$. Then
$$
                      G_n^\vee\simeq X/C_nX.                              \tag{4}
$$
Here $C_{a-1}=1$. For every $j\ge a$ let $O_j=\mathbf Z_p[\zeta_{p^j}]$ and use the action $\gamma\mapsto\zeta_{p^j}$. In an integral filtration of the right side of (4) the successive primitive $O_j$-pieces, for $a\le j\le n$, have precisely the following $k$ elementary-divisor lengths:
$$
                        P+b_1(j),\ldots,P+b_k(j).                          \tag{5}
$$
The $b_i(j)$ are all the elementary-divisor lengths of the original $X_E/\Phi_{p^j}(\gamma)X_E$ over $O_j$, padded with zeros. In particular at the first nonzero layer (5) describes the entire actual group with its action. Further, for $H=\operatorname{Gal}(\mathbf Q_n/\mathbf Q_{a-1})$,
$$
       G_n^H\simeq
       \big((\mathbf Z/p^{\min(a,b)})[\operatorname{Gal}(\mathbf Q_{a-1}/\mathbf Q)]\big)^k .
                                                                            \tag{6}
$$

## Every character and finite-layer control

By the preceding matrix theorem $X$ has a presentation by
$$
              M=p^a I_k+WB,\qquad
              \operatorname{coker}_{\Lambda/p^a}(\bar B)=X_E/p^aX_E .
$$
Here $\det M$ generates the primitive ordinary analytic ideal of $g$, and $\det B$ and $\mathcal L_E$ agree modulo $p^a$ up to a $\Lambda$-unit. At the trivial character and every character of exact order at most $P$, the ordinary primitive value has $p$-valuation $ak$. This also follows directly from $W=0$.

For a primitive character of order $p^j$ with $j\ge a$, set $e_j=\varphi(p^j)$ and evaluate at $\gamma=\zeta_{p^j}$. Use the integral valuation on $O_j$, so $v_j(p)=e_j$ and $v_j(W)=P$. Since $e_j>\lambda$, Weierstrass preparation gives $v_j(\mathcal L_E)=\mu e_j+\lambda$ at this character: the leading distinguished term has degree $\lambda$ and all lower terms have coefficients divisible by $p$. The inequality (1) gives
$$
              \mu e_j+\lambda<a e_j-P.
$$
It follows that $\det B$ has this same finite valuation and that $B$ evaluated here is invertible over the fraction field. Moreover $B+(p^a/W)I_k$ is integrally equivalent to $B$ over $O_j$, since all entries of $(p^a/W)B^{-1}$ are in the maximal ideal. Each elementary exponent of $B$ is smaller than $ae_j$, so all its elementary divisors can already be read modulo $p^a$. The displayed original-module isomorphism gives exactly the $b_i(j)$, since the original specialization also has finite length $\mu e_j+\lambda<ae_j$. This proves (5) for $X/\Phi_{p^j}(\gamma)X$ and gives, in the valuation normalized by $v_p(p)=1$,
$$
          v_p\bigl(\mathcal L_g(\zeta_{p^j})\bigr)
                         =\mu+\frac{\lambda+kP}{\varphi(p^j)}.             \tag{7}
$$
The formula holds for every primitive character of the stated order uniformly in the choices of the level. Ordinary interpolation at nontrivial finite-order characters uses nonzero Gauss and ordinary factors, and nonanomalous reduction handles the trivial specialization. Thus all these true complex central values are nonzero. Cotorsion and the nonvanishing at every relevant character imply finite coinvariants of $X$ at every finite layer. Global restriction injects the usual Selmer group into the finite group of infinite-layer invariants. This gives finiteness of usual Selmer at the selected coefficient place. Since Mordell–Weil tensored with the local coefficient field injects into its rational Selmer group, its rank as a module over the coefficient field is zero. Thus the modular abelian variety has rank zero and the usual coefficient-primary Selmer group equals $G_n$.

For $n<a$, all new markers split completely, and descent of the zero base group as in the preceding theorem gives $G_n=0$. For $n\ge a-1$ there are exactly $P$ places over each new marker and residue degree $f=p^{n-a+1}$. Outside the positive markers the finite preimage of the infinite local condition equals the usual finite condition. At negative markers the unramified local group is zero because the residue-degree power of the negative sign is still negative, and singular restriction is injective. At $p$ use good ordinary nonanomalous reduction and total ramification; at old primes there is no $p$-component correction. At each positive place, unramified $H^1$ equals $\mathbf Z/p^a$, computed on the finite quotient of inertia invariants, and singular $H^1$ vanishes because the $f$th power of $1/v$ is still $-1\bmod p$. All these local classes vanish at infinity. The decomposition action of the original Frobenius on the finite quotient is $+1$, so it is trivial on these unramified classes as well: conjugation fixes the $f$th residual power, and acts on its values through that finite quotient. As a $\Gamma$-module the sum of local corrections is exactly $(\Lambda/(W,p^a))^k$.

The compact dual of the finite usual Selmer problem is zero since both dual rational Selmer groups vanish and residual global invariants vanish. Poitou--Tate therefore gives surjectivity onto the displayed local corrections via the finite global preimage of infinite-layer invariants. As in the preceding theorem, one obtains the exact sequence
$$
  0\longrightarrow(\Lambda/(W,p^a))^k
       \longrightarrow X/(WC_n)X\longrightarrow G_n^\vee\longrightarrow0. \tag{8}
$$
Left duality does not change the permutation module in this formula. Both $W$ and $C_n$ are regular on $X$: they have no common height-one support with $\det M$, and $X$ has no nonzero finite submodule. Thus the entire $W$-kernel on the middle term of (8) is $C_n X/W C_n X\simeq X/WX$, the latter having order $p^{akP}$ by the matrix theorem. The left term of (8) is killed by $W$ and has that very order. This proves (4). The product factorization of $C_n$ into $\Phi_{p^j}(\gamma)$ gives the asserted integral filtration by successive quotients: each factor is regular on $X$, and multiplication by it identifies the module for the previous product with the corresponding submodule of the module for the new product. Summing (7), with multiplicities, gives the length formula.

For (6) descend an invariant finite class to $\mathbf Q_{a-1}$ by global inflation--restriction using the absence of global invariants. The usual group there is zero, and all finite preimages of the local condition at level $n$ are the base ones except at the positive places. Those base local groups in (8) are the unramified cohomology of the finite component with trivial residue action. Restriction to residue degree $p^b$ acts by $p^b$, by the norm-sum formula on an unramified cocycle. Thus the allowed kernel is precisely the $p^b$-torsion of the local component. Every such choice is globally realized by the surjectivity at $\mathbf Q_{a-1}$, and restriction is globally injective. This proves (6) with its indicated action.

## The integral elementary divisors at all depths

First the native invariants are $\mu_g=\mu$ and $\lambda_g=d$. Indeed comparison modulo $p^a$ gives $\mathcal L_g\equiv u W^k\mathcal L_E\bmod p^a$ for a unit $u$, and $a>\mu$. Divide by $p^\mu$ and use $W\equiv T^P\bmod p$. Reducing the entire native presentation modulo $p$, the elementary divisors of $X/pX$ as a $D$-module are obtained from those of $X_E/pX_E$ by leaving any free part free and adding $P$ to every finite elementary exponent. This follows by reducing (3) and (4) of the preceding matrix theorem, then taking a Smith form over $D$. There are $k$ generators and both presentations are minimal.

When $\mu=0$, $X$ is $\mathbf Z_p$-free of rank $d$. Indeed it has no finite submodule, so zero $\mu$ excludes all $p$-torsion, and its distinguished characteristic polynomial gives the finite $\mathbf Z_p$-rank. The same reasoning gives original rank $\lambda$ over $\mathbf Z_p$, so each finite exponent of $X_E/pX_E$ is at most $\lambda$. Thus $T^{P+\lambda}$ kills $X/pX$. In $D$, $C_a\equiv T^{(p-1)P}$. By (1) it follows that $C_aX\subset pX$. Formula (7) gives $\operatorname{length}(X/C_aX)=d$, hence $C_a X=pX$. Also $\gamma^{p^a}$ acts as the identity modulo $p$ on $X$. If $A$ is any matrix congruent to the identity modulo $p$ over $\mathbf Z_p$, each sum $I+A+\cdots+A^{p-1}$ is $p$ times an invertible integral matrix: expand $A=I+pH$, divide by $p$, and reduce modulo $p$, using $p$ odd. Apply this to successive $p$-powers of the action of $\gamma^{p^a}$. The norm-product factorization yields $C_n X=p^b X$ for all $n\ge a$. This proves (2) and its equivariant dual form. Global restriction embeds $G_n$ into the infinite Selmer group, whose underlying group is $(\mathbf Q_p/\mathbf Z_p)^d$. The identified subgroup is killed by $p^b$ and has the order of the full $p^b$-torsion, proving the claim about the actual restriction image.

Suppose now $\mu=1$. Then $H=X[p^\infty]=X[p]$ is free of rank one over $D$, and $F=X/H$ is free of rank $d$ over $\mathbf Z_p$. To see the first assertion, choose a single power of $p$ killing $H$ by Noetherianity. At the localization at $(p)$ its length is one, so $pH$ is finite, hence zero. Its remaining $D$-torsion would also be finite, and is zero. For the second assertion $F$ has no $p$-torsion, is $\mathbf Z_p$-finite by zero $\mu$, and has characteristic ideal $\mathcal L_g/p$ up to a unit. This gives its rank. The identical assertions for the old module, with rank $\lambda$ on its free quotient, apply as well.

Since $F$ is $\mathbf Z_p$-free, reduction modulo $p$ is exact on $0\to H\to X\to F\to0$. The injection of $D$ into $X/pX$ has nonzero projection to its single free summand, since the cokernel has finite length. Choose a generator there and write this projection as a unit times $T^h$. Taking lengths, one has
$$
          d=h+\sum_{i=1}^{k-1}(P+t_i),
                 \qquad h=P+\lambda-\sum_{i=1}^{k-1}t_i.
$$
Indeed in the quotient the finite summands still form an injected submodule and the quotient by them is $D/(T^h)$. The original calculation gives $h_E\ge0$ by the same argument without the added $P$; it is exactly the index exponent of the projected original $p$-torsion line. Hence $F/pF$ is killed by $T^{2P+\lambda}$, by first killing its quotient of length $h$, then its finite summands of exponent at most $P+\max_i t_i$. The sum of those two exponent bounds is at most $2P+\lambda$. If the finite list is empty the same bound holds using just $h$.

It follows from (1) that $C_a F\subset pF$ and $\gamma^{p^a}$ acts as the identity modulo $p$ on $F$. Its determinant calculation uses the characteristic ideal $\mathcal L_g/p$: the total valuation of $C_a$ on the free lattice is $d$, by (7) and the removal of the $e_a$ contribution from $\mu=1$. Thus $C_a F=pF$. The same norm-product argument gives $C_n F=p^b F$ for all $n\ge a$. Since $C_n$ is regular on $F$, (4) exhibits $G_n^\vee$ as an extension
$$
  0\longrightarrow D/(T^{\,L})
      \longrightarrow X/C_nX
      \longrightarrow(\mathbf Z/p^b)^d\longrightarrow0,
$$
where $C_n\bmod p=T^L$ was used on $H$. To determine this extension as an abelian group, lift a basis of the right side and take its $p^b$ multiples on the left. Their rank $h_n$ in the exponent-$p$ group on the left gives $h_n$ cyclic groups of order $p^{b+1}$, $d-h_n$ untouched cyclic groups of order $p^b$, and $L-h_n$ remaining groups of order $p$. This follows by independent basis changes in the target vector space and on the chosen lifts using a lift of a change of basis modulo $p$. On the other hand
$$
 \dim_{\mathbf F_p}(X/(p,C_n)X)
       = L+\sum_{i=1}^{k-1}(P+t_i) = L+d-h ,
$$
since $L\ge(p-1)P$ dominates all $P+t_i$. The same dimension from the extension is $L+d-h_n$, so $h_n=h$, proving (3).

The group rings used in (4)--(8) have not been replaced by their character normalizations. Character evaluation supplies the orders or the individual primitive pieces, and the finite local descent plus the integral module comparison supply the full groups. All these rank-zero conclusions concern the modular abelian variety attached to $g$ at its selected coefficient place. The construction varies $g$ with $p$ and $a$ and does not prove that the original rank-two curve has finite usual primary group at infinitely many different primes.
