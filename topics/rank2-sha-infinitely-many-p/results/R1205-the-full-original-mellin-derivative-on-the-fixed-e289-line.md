# R1205. The full original Mellin derivative on the fixed tame weight-two form of $E_{289}$

**Proved intermediate result.** The argument uses the actual original measures throughout. It identifies their complete derivative with an explicitly recovered scalar on one fixed classical line; it does not prove the scalar nonzero for infinitely many study primes.

The fixed tree and all old characters are [R1198](R1198-the-fixed-unitary-tree-values-of-the-two-original-measures.md) and [R1201](R1201-the-actual-e289-jacquet-langlands-tree-and-antisymmetric-slopes.md). The two-column norm-shell calculation and the integral theta subtraction are [R1202](R1202-the-original-center-as-two-harmonic-theta-coefficients.md) and [R1203](R1203-the-original-center-in-weight-p-plus-one.md).

Let $S=H_{1,17}$ and $H=H_{3,17}$. Use the original measures, principal Mellin coordinate for $g=1+p$, split Frobenius $\pi$ for $E_{17}$, and the actual finite quaternion function $F_B$ in the weight-two representation of $E_{289}$. Write
$$
 \alpha=\overline{\psi_{289}(\mathfrak p)}=\rho_p^{-1}\bar\pi,\qquad
 \beta=\psi_{289}(\mathfrak p)=p/\alpha,\qquad
 D=G_H(0)G'_S(0),\qquad
 \ell(x)=\log_p\langle x\rangle/\log_p(1+p).
$$
Thus $\alpha$ is a unit at the chosen prime and $\beta$ has valuation one there. The limit below is in the uniform norm on all Fourier coefficients. We write $U$ for the coefficient operator $a_m(Ub)=a_{pm}(b)$ and $\mathcal D_M$ for removal of the indices not coprime to $M$. The fixed integer $M$ contains the tame level primes and can be enlarged once for the quaternion order and its congruence subgroups. The normalized newform of $E_{289}$ is written $f_{289}$, with ordinary stabilization $f_{289,\alpha}=f_{289}-\beta f_{289}(p z)$.

**Theorem.** For all sufficiently large good split $p$, there is an explicitly defined logarithmic weight-two $p$-adic cusp form $Q_p$ of fixed tame level as below. Its coefficients satisfy, for all $t\ge0$ and $(n,Mp)=1$,
$$
   a_{np^t}(Q_p)\equiv 12\alpha^{t+3}\,a_n(f_{289})\,D
                                  \pmod {p^{t+2}}.                  \tag{1}
$$
In particular
$$
 \alpha^{-j}U^j\mathcal D_M Q_p
   \longrightarrow 12\alpha^3D\,\mathcal D_M f_{289,\alpha},\qquad
 \left\|\alpha^{-j}U^j\mathcal D_M Q_p-
                 12\alpha^3D\,\mathcal D_M f_{289,\alpha}\right\|_p
                 \le p^{-j-2}.                                     \tag{2}
$$
The right side in (2) belongs to the stabilized line of one fixed classical weight-two tame newform. Thus the original derivative-zero condition $G'_S(0)=0$ is equivalent to bounded coefficients of the zero-constant formal primitive $(q\,d/dq)^{-1}\mathcal D_M Q_p$. When it holds those primitive coefficients are all in $p^2\mathbf Z_p$. The theorem identifies the scalar on the fixed line; it does not assert that it is nonzero for infinitely many $p$.

## 1. The fixed tame selector and the logarithmic form

For the quaternion algebra and order use $\mathcal O=\mathcal O_K+J\mathcal O_K$ as in the two-shell proof. Write $w=u+Jv$, $n(w)=Nu+Nv$. The finite class function $F_B$ may be replaced in this proof by a $K$-valued one without changing any original unit slope or any good Hecke relation. In fact take the finite-dimensional $K$-span in $\mathbf C$ of $1$ and all its values. Choose a $K$-linear functional from this span to $K$ fixing $1$. Apply it to $F_B$ pointwise to obtain $F^*$. The exact unit slope values $\rho_p^j W_j(t)$ belong to $K$. Every unramified eigenvalue $a_n(f_{289})$ is rational, so $F^*$ retains all these Hecke identities, including those at good inert places. It has one fixed common denominator. After excluding its prime factors all its class values are integral at the study prime. This choice of field-linear functional affects no scalar on the right of (1).

Define $f$ on $(\mathcal O/M)^\times$ by evaluating $F^*$ with the inverse of the lifted old residue at the level places and the identity elsewhere, and take zero on nonunits. Choose $M$ so that this is well-defined. Then $f(we)=f(w)$ for all twelve integral quaternionic units, by rational left invariance. Put $h_0(w)=f(w)$ and $h_1(w)=f(w\bar\pi)$. Only the residue of $\bar\pi$ modulo the fixed $M$ enters $h_1$. At the chosen embedding define finite sums
$$
 C_h(b)=\sum_{\substack{n(w)=b\\\pi\nmid uv}}h(w)\bigl(\ell(u)-\ell(v)\bigr),
 \qquad b\ge1,
$$
and zero-constant series $k_h$ by $a_m(k_h)=C_h(pm)$. Our test form is
$$
                      L=U k_{h_0}+k_{h_1},\qquad Q_p=(U-\beta)L.     \tag{3}
$$

Here $k_h$ is a uniform coefficient limit of classical cusp forms with weights tending to two in $p$-adic weight space. To see this put $d=(p-1)p^r$, let $A_h,B_h$ be the tame theta series of $h(w)u^d,h(w)v^d$, and set $h_\lambda(w)=h(\lambda w)$. Use the classical numerator
$$
 T_p(A_h-B_h)-\pi^d A_{h_\pi}+\bar\pi^d B_{h_\pi}
                 -\bar\pi^d A_{h_{\bar\pi}}+\pi^d B_{h_{\bar\pi}}
$$
divided by $d\log_p(1+p)$. The coefficient field here is understood after extending scalars to $\mathbf Q_p$ at $\mathfrak p$. The fixed-lattice theta transformation gives the same tame level for every $r$. All cusp constants vanish: the transforms at other cusps are finite linear combinations of dual-coset theta series with the same homogeneous positive-degree harmonic test, which vanishes at zero. In the $m$th coefficient $T_p$ differs from the index-$pm$ coefficient by a term divisible by $p^{d+1}$ since the diamond transforms are $p$-integral. For the norm equation $Nu+Nv=pm$, the two mixed cases where exactly one coordinate is a unit are removed exactly by left factors $\pi,\bar\pi$, respectively; the unwanted two-nonunit terms in these subtractions are all divisible by $p^d$. This is the argument of the weight-$p+1$ formula applied at degree $d$. On two-unit terms $(u^d-v^d)/(d\log_p(1+p))$ tends uniformly on $\mathbf Z_p^{\times\,2}$ to $\ell(u)-\ell(v)$, by the exponential series. The other errors after division have valuation at least $d-r-1$. None of these bounds depend on $m$, by the ultrametric inequality and the fixed integral weights. This proves the claimed convergence and weight. The coefficient operator $U$ is continuous in the same norm and takes classical forms to classical forms with at most the usual $p$-level change. Thus (3) defines a weight-two $p$-adic cusp form. The finite removal $\mathcal D_M$ is the coefficient operation obtained by taking the product of $1-V_\ell U_\ell$ at the primes of $M$; any increase of tame level here is fixed. No classicality assertion about an arbitrary coefficientwise limit is necessary below.

## 2. The original convolution and a centered compatible choice of lifts

Set $F_j(t)=F_B(h_{p,j,t})$ at primitive unit slopes, and $F_0=0$. Write
$$
 d_j(t)=\sum_{c\in(\mathbf Z/p^j)^\times} A_{H,j}(c)A_{S,j}(tc).
$$
These are the masses of the pushforward of the product of the two original restricted measures under $(x,y)\mapsto y/x$, with the $H$ coordinate first. Its $\ell$-moment is $D$, since the mass of $S$ on units is zero and $G_H(0)$ is the original reference mass. The all-depth finite Fourier identities give
$$
                 d_j(t)=\alpha^{-j}\big(F_j(t)-\alpha^{-1}F_{j-1}(t)\big).
                                                                    \tag{4}
$$
Indeed the full additive average at depth $j$ has denominator $p^j$ and multiplier $\psi_{289}(\mathfrak p)^j$ in $F_j$. The imprimitive additive labels give the same previous average, with multiplier ratio $\psi_{289}(\mathfrak p)/p=\alpha^{-1}$. For the primitive labels the two conjugate Fourier evaluations from R376 have product factor $\epsilon^{-j}\bar\pi^{2j}$, up to the common simultaneous relabeling which preserves $tc/c$. Its product with $\psi_{289}(\mathfrak p)^j/p^j$ is $\alpha^j$, as asserted.

For a class $t$ of units modulo $p^j$ choose its actual lift as its Teichmüller root times $(1+p)^e$, where $e$ is the centered exponent in the interval from $-(p^{j-1}-1)/2$ to $(p^{j-1}-1)/2$. Denote its $\ell$-value by $e_j(t)$ and put $B_j=\sum_t e_j(t)F_j(t)$. The centered exponents over one class at depth $j-1$ are its exponent plus $p^{j-2}$ times $-(p-1)/2,\ldots,(p-1)/2$. Their sum is exactly $p$ times the earlier exponent. Moreover $e_j(t)$ agrees with $\ell$ everywhere in the residue ball modulo $p^{j-1}$. The original bounded integral measures therefore give from (4)
$$
                  B_j-\beta B_{j-1}\equiv\alpha^j D
                                     \pmod {p^{j-1}}\quad(j\ge2).   \tag{5}
$$

## 3. Other prime ideals give exactly the original good Hecke eigenvalues

Fix $(n,Mp)=1$. In the shell $n(w)=np^j$ impose primitivity at $p$, equivalently $w\notin p\mathcal O$. The associated right ideals of the maximal order are bijective with pairs consisting of a cyclic index-$p^j$ lattice at $p$ and unrestricted integral local lattices with determinant product $n$ at the primes of $n$. The determinant of each generator is its positive reduced norm; the Euclidean order gives precisely twelve generators per ideal. At the other places the right ideals are maximal. For a fixed lattice at $p$ the sum of $f(w)$ over the other ideals is therefore $(T_n F^*)(h_{p,j,t})$, once per ideal. This is the usual unnormalized weight-two quaternionic $T_n$: at $\ell^a\parallel n$ all index-$\ell^a$ sublattices are included, also those contained in $\ell\mathbf Z_\ell^2$. Counting intermediate lattices gives $T_{\ell^{a+1}}=T_\ell T_{\ell^a}-\ell T_{\ell^{a-1}}$, with trivial center. The sum is $a_n(f_{289})F_j(t)$.

The first-column and second-column rule from the two-shell formula now applies to these ideals. On a primitive unit first column $\ell(u)-\ell(v)$ agrees modulo $p^{j-1}$ with $e_j(t)$ for $t=-u/v$. A primitive column with exactly one unit belongs to an excluded slope. If the first column vanishes modulo $\pi$, write $w=w'\pi$ and use the second column $\bar\pi(-\bar v',\bar u')$. With $z=w'J$ its coordinates become the two arguments of the ordinary log ratio and the new weight is $f(z\bar\pi)$ by right-unit invariance. Imprimitive $w\in p\mathcal O$ enter neither two-unit logarithmic sum. Thus, with an error uniform also in $n$,
$$
 C_{h_0}(np^j)+C_{h_1}(np^{j-1})\equiv
                    12 a_n(f_{289})B_j\pmod {p^{j-1}}.             \tag{6}
$$
Each individual replacement of a logarithm by the true centered exponent costs at most this precision, and the class weights are integral. For $j\ge3$, the left side is $a_{np^{j-2}}(L)$. Apply (6) at $j$ and $j-1$, multiplying the latter by $\beta$ of valuation one. Its left side also equals $a_{np^{j-3}}(L)$ at $j=3$. Combining with (5) proves (1) on taking $t=j-3$.

Finally, the normalized $p$-stabilization has $a_{np^t}(f_{289,\alpha})=\alpha^t a_n(f_{289})$ for $(n,p)=1$. Equation (1) at $j+t$ gives (2) coefficient by coefficient with the displayed uniform bound. If $D=0$, division of the coefficient at $np^t$ by $np^t$ still leaves two powers of $p$ at every retained index. If $D\ne0$, the terms at $p^t$ in (1) eventually have the fixed valuation of $12D$, so division by $p^t$ is unbounded. Since the mass $G_H(0)$ is a unit at these primes by R308, this proves the equivalence with the original derivative-zero condition. By R295(5)–(6), infinite usual primary Sha implies this condition; the reverse implication has not been proved.
