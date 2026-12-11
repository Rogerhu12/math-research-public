# R2149 — Canonical affine principalization and the geometric mean of the faithful residues

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-canonical-affine-principalization-and-the-geometric-mean-of-the-faithful-residues.md)。以下保留全部证明正文。

# Canonical affine principalization and the geometric mean of the faithful residues

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $p$ be a sufficiently large split prime of good reduction. Choose either factor in $p=\pi\bar\pi$, put $F=K(E[\pi])$, $F^c=K(E[\bar\pi])$, and denote the respective residual CM characters by $\psi$ and $\beta=\psi^c$. Set $L=FF^c$, $n=p-1$, $t=\varphi(n)$, and
$$
 A=\mathrm{Cl}(F)_\psi[p],\qquad d=\dim_{\mathbf F_p}A.
$$
Character subscripts on $p$-groups use the character idempotent, taking the Teichmüller lift when necessary. At $\pi$ the inertia of $F/K$ is the full group $\mathbf F_p^\times$, whereas $F^c/K$ is unramified. Thus $F\cap F^c=K$ and $\Delta=\mathrm{Gal}(L/K)=(\mathbf F_p^\times)^2$. The Weil pairing gives $\chi_{\rm cyc}=\psi\beta$ modulo $p$ and $L=F(\mu_p)$.

There is a canonical elementary abelian extension $B/F^c$ of degree $p^{d+1}$, Galois over $K$, with scalar action $\beta$ on its translation group. Its maximal everywhere unramified subfield over $F^c$ is the entire $\beta$-component $H$ of the ordinary exponent-$p$ Hilbert class field of $F^c$, and
$$
                         [B:H]=p.                                      \tag{1}
$$
Each class of $A$ principalizes in $FK'$ for a degree-$p$ extension $K'/K$ contained in $B$ when $d>0$. All classes together principalize after compositing $F$ with one degree-$p^d$ subfield of $B$. Over the analogous single subfield of the unramified part $H$, the quotient of $A$ by the ordinary capitulation kernel has dimension at most one. We characterize that last line by the global units of $LH$.

Independently, write $H_{\rm st}$ and $D_*$ for the positive strong ambiguous class-number product and primitive log-unit covolume in [R2143](R2143-a-primitive-relative-class-number-bound-for-the-entire-original-primary-corank.md). For the common primitive conductor $\mathfrak f_p$ of the faithful characters of $\mathrm{Gal}(F/K)$, we prove
$$
 \frac1t\log(H_{\rm st}D_*)=
 \frac12\log(|D_K|N\mathfrak f_p)-\log(2\pi)
 +\frac12\sum_{q\mid n}\frac{\log q}{q-1}+o(1),                       \tag{2}
$$
where $q$ runs over rational prime divisors. In particular
$$
 v_p H_{\rm st}\le \frac t2+
 \frac{t}{2\log p}\left(\sum_{q\mid n}\frac{\log q}{q-1}
                             -\log(n/t)\right)+O_E(t/\log p).
                                                                         \tag{3}
$$
The improvement $\log(n/t)$ in the parentheses can grow without bound along split primes, by Dirichlet's theorem on successive fixed primorial progressions.

## Virtual units and the Hilbert class field of the conjugate line

Let $V$ be the $\psi$-part of the virtual units in $F^\times/F^{\times p}$, those elements whose finite valuations are divisible by $p$. The formula $(a)=I^p$, $\kappa(a)=[I]$, gives an exact sequence
$$
 0\longrightarrow(\mathcal O_F^\times/\mathcal O_F^{\times p})_\psi
 \longrightarrow V\stackrel{\kappa}{\longrightarrow}A\longrightarrow0.
$$
Take a generator of the $p$-th power of an ideal to see surjectivity before applying the idempotent. The units modulo torsion have rational character the regular character of $\mathrm{Gal}(F/K)$ minus its trivial character, by Dirichlet's theorem with the complex places indexed by this group. There is no $\mu_p$ in $F$. The left space has dimension one, so $\dim V=d+1$.

Over $L$ the radicals still have dimension $d+1$ by the prime-to-$p$ degree of $L/F$. Put $M=L(\sqrt[p]{V})$. Kummer duality gives $\mathrm{Gal}(M/L)=\operatorname{Hom}(V,\mu_p)$ with scalar $\Delta$-action $\chi_{\rm cyc}\psi^{-1}=\beta$. The preimage of $\Delta_0=\ker\beta$ in $\mathrm{Gal}(M/K)$ is the direct product of the translations with a unique lift of $\Delta_0$. Indeed prime-to-$p$ splitting gives a complement, and trivial action and coprime orders give uniqueness. This lift is normal in $\mathrm{Gal}(M/K)$. Its fixed field $B$ has $M=LB$, $B\cap L=F^c$ and $\mathrm{Gal}(B/K)\simeq \mathbf F_p^{d+1}\rtimes\mathbf F_p^\times$ with scalar action. A subspace $T\subset V$ gives a subfield $B_T$ in the same way, functorially under inclusion.

Class field theory identifies $H$ with the maximal everywhere unramified elementary abelian $p$-extension of $F^c$ on which the conjugation action over $K$ is $\beta$. To see $H\subset B$, form $LH/L$ and take its Kummer radical. Its character is $\chi_{\rm cyc}\beta^{-1}=\psi$. This radical descends from $F^\times/F^{\times p}$ by restriction and norm over $L/F$. Unramifiedness of $LH/L$ forces valuations of each radical divisible by $p$, including at places over $p$, since unramified extensions preserve the value group. The indices for $L/F$ are prime to $p$, so divisibility already holds over $F$. The radical lies in $V$. Removing the unique lift of $\Delta_0$ gives $H\subset B$. Conversely any unramified subextension of $B/F^c$ has the required scalar action and lies in $H$. Conjugating ideals interchanges $A$ and $\mathrm{Cl}(F^c)_\beta[p]$. The latter has the same dimension as the corresponding character quotient modulo $p$, by the elementary divisor theorem. Thus $[H:F^c]=p^d$, proving (1).

Away from $p$, a virtual radical becomes a local unit on removing a $p$-th power and its roots lie in the maximal unramified extension by Hensel lifting. This descends from $L$ to $F^c$ because $[L:F^c]$ is prime to $p$. The inertia groups over the two $p$-places therefore generate $\mathrm{Gal}(B/H)$. Each nontrivial inertia group is this same line.

For a nonzero $a\in V$, take the fixed field $K'_a$ of a complement to the translations in $\mathrm{Gal}(B_{\langle a\rangle}/K)$. It has degree $p$ and normal closure $B_{\langle a\rangle}$, by faithfulness of the scalar action. The ideal representing $\kappa(a)$ becomes $(\sqrt[p]{a})$ over $LK'_a$, so it principalizes over $FK'_a$ by the prime-to-$p$ degree and ideal norms. Choose a linear section $T$ of $\kappa$ and a complement in $\mathrm{Gal}(B_T/K)$. The same argument in its fixed field of degree $p^d$ works simultaneously for every ideal class. Let $V_{\rm ur}$ be the radical of $LH/L$. It has dimension $d$, and $\kappa(V_{\rm ur})$ has dimension $d$ or $d-1$ according as the unit line is outside or inside $V_{\rm ur}$. This gives actual principalization for a subspace of codimension at most one using radicals whose affine normal closures lie in $H$. Independent specified radicals require an equally large radical subspace by Kummer duality.

## The ordinary kernel of one nonnormal degree-$p$ field

Suppose $c=\kappa(a)\ne0$, put $M_a=L(\sqrt[p]{a})$, $P=\mathrm{Gal}(M_a/L)$, $U=\mathcal O_{M_a}^\times$ and $\mu=\mu(M_a)$. Then
$$
 \ker(A\to\mathrm{Cl}(FK'_a))\simeq H^1(P,U)_\psi,\qquad
 \ker(A\to\mathrm{Cl}(FK'_a))/\langle c\rangle
                \ \hookrightarrow\ H^1(P,U/\mu)_\psi .                  \tag{4}
$$
Extension of ideals identifies the $\psi$-class group over $F$ with that over $L$ since $\psi$ is trivial on $\mathrm{Gal}(L/F)$ and one descends invariants by norm at $p$. The prime-to-$p$ base change from $FK'_a$ to $M_a$ also detects triviality. For $M_a/L$ the ideal sequences and Hilbert 90 identify capitulation with the kernel of $H^1(P,U)\to I_{M_a}^P/I_L$, writing $I_L$ for extended fractional ideals. The target is the sum of permutation modules on ramified places of $L$ with coefficients $\mathbf Z/p$. At $\pi$ their decomposition group has nontrivial $\psi$ on inertia. At $\bar\pi$ its unramified Frobenius has $\psi$-value the ordinary unit root modulo $p$, namely $a_p(E)\bmod p$. This is different from $1$. Indeed for large $p$ Hasse would force $a_p=1$, whereas the rational three-torsion point $(0,15)$ and $p\equiv1\bmod3$ give $a_p\equiv2\bmod3$. Thus neither permutation module has a $\psi$-part. The resulting kernel is killed by $p$, proving the first formula. The $p$-power roots of unity in $M_a$ are exactly $\mu_p$. The field $L$ has degree prime to $p$ over $K$ and adjoining $\mu_{p^2}$ to it would give a cyclic $p$-extension with trivial conjugation on its translation group over $K$, whereas $P$ has nontrivial character $\beta$. Hence $H^1(P,\mu)_\psi=\operatorname{Hom}(P,\mu_p)$ is a line. Its generator $\sigma\mapsto\sigma(\sqrt[p]{a})/\sqrt[p]{a}$ gives $c$ up to the boundary sign. The long exact unit sequence gives the injection in (4).

A bound of one or two on the last cohomology group cannot follow from the rational Dirichlet character alone. Here is an explicit integral lattice calculation. Let $G=P\rtimes\Delta$, $P=\langle g\rangle$, and let $g$ act by multiplication by $\zeta_p$ on $W=\mathbf Z_p[\zeta_p]$. Let $\delta\in\Delta$ act by the automorphism of exponent $\beta(\delta)$ times the Teichmüller scalar $\psi(\delta)\beta(\delta)$. The $P$-norm is zero. Evaluation of a cocycle at $g$ identifies $H^1(P,W)$ with $W/(\zeta_p-1)W$, on which conjugating the argument contributes $\beta^{-1}$. Hence $H^1(P,W)$ is a $\psi$-line. In the $\psi|_{\Delta_0}$-component of the rational regular representation, the $P$-invariants are the $n$ lines $\psi\beta^i$, one each for $0\le i<n$. The complement consists of $n$ copies of $W\otimes\mathbf Q_p$. Over a splitting field the nontrivial $P$-characters form one orbit with stabilizer $\Delta_0$ in $\Delta$, and its prescribed character gives one irreducible representation of degree $n$, with multiplicity $n$ in the regular representation. Use all $n$ copies of the displayed integral $W$ and the given invariant lines. The rational character is precisely the Dirichlet unit character on this nontrivial component and the $\psi$-cohomology has dimension $n$. Which lattices occur as actual arithmetic units remains relevant to (4).

## The remaining ordinary capitulation class after the unramified extension

Put $N=LH$ and let $J=\ker(A\to\mathrm{Cl}(N))$. Then
$$
 A/J\simeq
 \frac{\operatorname{res}_{N/F}(V)}
 {\operatorname{res}_{N/F}(V)\cap(\mathcal O_N^\times N^{\times p}/N^{\times p})}.
                                                                         \tag{5}
$$
The numerator has dimension one since restriction on $V$ has kernel $V_{\rm ur}$. For $(a)=I^p$, the class of $a$ over $N$ is represented by a unit if and only if $I\mathcal O_N$ is principal, by equality of fractional ideal valuations. Changing the lift by a unit leaves this condition unchanged. This proves (5). Every nonzero member of the numerator generates the same Kummer extension $M/N$. Thus $J=A$ if and only if $M=N(\sqrt[p]{u})$ for a global unit $u$ of $N$. Otherwise $J=\kappa(V_{\rm ur})$ has codimension exactly one. If $K'_H$ is the fixed field of a complement to the translations of $H/K$, the same kernel is obtained over $FK'_H$ by prime-to-$p$ descent. This describes the entire ordinary kernel, allowing arbitrary principal ideal generators.

## The existing bare group formula for this family

For $F_m=K(E[\pi^m])$, $\Delta_m=\mathrm{Gal}(F_m/K)$, let $\lambda_m$ be the $\mathbf Z_p$-length of $\operatorname{Hom}_{\Delta_m}(\mathrm{Cl}(F_m),E[\pi^m])$. The integral strict Selmer comparison on this curve and at these split primes is [R1598](R1598-the-odd-smith-positions-of-the-original-division-class-groups.md), which recovers the full usual group types by odd Smith positions. [R1095](R1095-one-ordinary-division-field-class-group-recovers-every-truncated-usual-primary-group.md) treats the earlier inert $E_{137}$ case and [R1604](R1604-both-exchanged-local-lines-and-alternating-class-group-positions.md) treats the exchanged companion. For a comparison in rational $p$-division fields under other local hypotheses see [Prasad–Shekhar, Theorem 4.1](https://arxiv.org/pdf/1912.12928).

Let $d_m$ be the length of the cokernel of rational usual Selmer localization in $E(\mathbf Q_p)/p^m$, a local group of length $m$. Subtracting the image length from usual Selmer length using R1598 gives
$$
 \lambda_m=m+\operatorname{length}\Sha(E/\mathbf Q)[p^m]+d_m,\qquad
 d=\lambda_1=1+\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]+d_1 .
$$
Thus the affine degrees in (1) involve every residual Sha class. Coefficient reduction takes the higher localization image into the lower image, so $d_{m+1}\ge d_m$ by writing the images as $p^{d_i}\mathbf Z/p^i$. A fixed nontorsion rational point bounds the local indices since its local logarithm in the rank-one lattice is nonzero. Thus $d_m$ stabilizes. If $r_p$ is the divisible corank of the usual primary Sha, then $r_p\le\lambda_{m+1}-\lambda_m-1$, with eventual equality after the local indices and lengths of the finite quotient stabilize. This is a length consequence of the earlier Smith description.

## The geometric mean of the faithful residues

Write $\mathbb E_*$ for the mean over the $t$ characters of exact order $n$. Along all sufficiently large split primes we claim
$$
                     \mathbb E_*\log|L_K(1,\chi)|=o(1).                 \tag{6}
$$
The functions in (6) have their primitive Euler factors. During the approximation we may omit a fixed auxiliary modulus away from $\pi$. At a ramified place of a faithful character there is no Euler factor. At an omitted unramified fixed place the average logarithm of its Euler factor is $o(1)$ by the fixed-place order argument below and the convergent logarithm expansion. The common imprimitive convention therefore gives the same result.

The lattice estimate used for (8) of R2143 gives uniformly for faithful $\chi$ and $B_0\ge1$
$$
 L_K(1,\chi)=\sum_{N\mathfrak a\le B_0p}\frac{\chi(\mathfrak a)}{N\mathfrak a}
                  +O_E(B_0^{-1/2}).
$$
In detail, the conductor modulus, enlarged at most by the fixed old factor, has norm comparable with $p$. The Eisenstein ring is principal. Sum over generators and divide by six, taking value zero off the ideals prime to the modulus. A fundamental parallelogram of the modulus lattice carries all residues with complete sum zero. The incomplete boundary in a disk of radius $\sqrt z$ contributes $O_E(\sqrt{pz}+p)$ lattice points, by the rotated and scaled Eisenstein shape. Partial summation gives the displayed error. Also an Artin value occurs at most $O_E(B_0)$ times among ideals of norm at most $B_0p$. For a generator $\alpha$ the one-sided CM character has value $\epsilon_\alpha\alpha\bmod\pi$ up to a common choice of inverse convention, with $\epsilon_\alpha\in\mu_6$. Its representatives lie in a bounded number of residue classes of an Eisenstein lattice of norm $p$. Packing in a disk proves the multiplicity bound.

Let $S_Y=\sum_{N\mathfrak a\le Y}\chi(\mathfrak a)/N\mathfrak a$, where $1\le Y\le B_0p$. After the truncation at $B_0p$, bound the unnormalized second moment on faithful characters by that on all $n$ characters. Orthogonality groups the tail by Artin value, Cauchy–Schwarz costs at most $O_E(B_0)$ within each class, and $\sum_{N\mathfrak a>Y}(N\mathfrak a)^{-2}\ll Y^{-1}$ by the fixed-field ideal count. Consequently
$$
             \mathbb E_*|L_K(1,\chi)-S_Y|^2
                   \ll (n/t)B_0/Y+1/B_0.                                \tag{7}
$$
Put $X=(\log\log p)^2$, $B_0=X^6$, $Y=\exp(C_0X)$ for a fixed $C_0>0$, and $M_X=\prod_{Nv\le X}(1-\chi(v)/Nv)$. Its support has norm at most $\exp(O(X))$ by the prime-ideal Chebyshev bound in this fixed field, and its sum of absolute coefficients is $\ll(\log(3X))^C$ by the Euler product bound. For distinct ideals $\mathfrak a,\mathfrak b$ of norm at most $\exp(O(X))$ prime to the modulus, take Eisenstein generators $\alpha,\beta'$. If the Artin quotient has order $D$, then $\pi\mid\alpha^D-\epsilon(\beta')^D$ for some sixth root of unity. Distinct ideals give a nonzero difference. Its norm shows $D\gg\log(p)/X$. The absolute faithful mean of the character of the quotient is $|\mu(D)|/\varphi(D)$ by the Ramanujan sum, hence $\ll X\log\log(p)/\log(p)$.

The short polynomial $S_YM_X-1$ has sum of absolute coefficients $\ll X(\log(3X))^C$ and support of norm at most $\exp(O(X))$. Its mean square differs from the sum of the squares of its collected ideal coefficients by
$$
 \ll (X(\log(3X))^C)^2 X\log\log(p)/\log(p)=o(1/X).
$$
At norms up to $Y$ the coefficient vanishes unless the ideal is nontrivial and all its prime factors have norm greater than $X$, by finite Euler inversion. The remaining coefficients there are $1/N\mathfrak a$ on the ideals prime to the modulus, with square sum $O(1/X)$. At larger norms the coefficients are bounded by $d_K(\mathfrak a)/N\mathfrak a$, with $d_K$ the ideal divisor count. Their square sum is $O(Y^{-1/2})$ by absolute convergence of $\sum d_K(\mathfrak a)^2/(N\mathfrak a)^{3/2}$. Now (7), $n/t\ll\log\log p$ and the above bound on $|M_X|$ give
$$
                    \mathbb E_*|L_K(1,\chi)M_X-1|^2\ll 1/X.             \tag{8}
$$
Moreover $\mathbb E_*\log|M_X|=o(1)$. Expand each logarithm through powers $k\le X$, incurring total tail $O(X2^{-X})$. The norm argument for $v^k$ against the unit ideal replaces $X$ by $O(X\log(3X))$ in the Ramanujan bound, and the total absolute weight of the truncated sums is $O(\log(3X))$.

To pass from (8) to both sides of the logarithmic mean, every faithful primitive character has order at least three. The fixed-field Hecke zero-free region gives a zero-free disc $|s-1|\le c/\log p$ for a sufficiently small fixed $c>0$. See [J.-H. Ahn and S.-H. Kwon, Some explicit zero-free regions for Hecke L-functions, J. Number Theory 145 (2014), 433–473](https://doi.org/10.1016/j.jnt.2014.06.008). Throughout this disc $|L_K(s,\chi)|\ll\log p$ by summing to $p$ and bounding the remaining Dirichlet series via the same lattice-cell estimate and partial summation. At $s_0=1+c/(4\log p)$ the Euler product gives $|L_K(s_0,\chi)|\ge1/\zeta_K(s_0)\gg1/\log p$. Applying Harnack's inequality to the positive harmonic function $\log(C'\log p)-\log|L_K(s,\chi)|$ gives $|\log|L_K(1,\chi)||\ll\log\log p$. Finitely many omitted Euler factors preserve the bounds. The bound for $|\log|M_X||$ follows from its Euler factors.

On $|L_K(1,\chi)M_X-1|\le1/2$ the absolute logarithm is at most twice this difference in absolute value, of mean $O(X^{-1/2})$. The complementary set has proportion $O(1/X)$ by (8), giving $O((\log\log p)/X)$ in the log mean. Since the mean logarithm of $M_X$ tends to zero, this proves (6).

## The constant and the old local correction

Use the exact analytic class-number, strongly ambiguous and lattice identities (2), (4), (6) and (7) of R2143. At a fixed old place $v$ with nontrivial inertia let $D$ denote the decomposition order and $e$ the bounded inertia order. Over a fixed local extension where $E$ acquires good reduction, a residue Frobenius on the CM line has eigenvalue a fixed algebraic integer $\gamma$ of complex absolute value greater than one, allowing the two conjugate choices. Its image in the residual character group has order dividing $D$. Taking the norm of the nonzero $\gamma^D-1$, divisible at a prime over $p$, gives $D\gg_v\log p$. At an unramified fixed place the same argument gives increasing Artin order, so at each fixed power the faithful average tends to zero. This justifies the removal of Euler factors in (6).

The local signed correction of R2143 is
$$
 -\frac nD\sum_{q\mid e}\log(q)\!
       \prod_{\substack{\ell\mid n\\ \ell\ {\rm prime},\ \ell\ne q}}
        \left(1-\frac{\gcd(D,\ell)}{\ell}\right).
$$
If $D$ has two distinct prime divisors each term vanishes. If $D$ is a prime power with base $q$ and $e>1$, the correction is $-tq\log(q)/(D(q-1))$. Since $q\mid e$ at the fixed old place, its magnitude is $O_E(t/\log p)$. At $\pi$ the decomposition order $n$ is divisible by $2$ and $3$, so the signed correction vanishes. The bounded roots-of-unity factors in R2143 contribute $O_E(2^{\omega(n)})=o(t)$ to the logarithm. Conductor-discriminant multiplies the faithful discriminant factors to $(|D_K|N\mathfrak f_p)^{t/2}$. All faithful characters have the same conductor because all are injective on $\mathrm{Gal}(F/K)$. The alternating powers of $d'$ from R2143, weighted by $\mu(d')$ for $d'\mid\operatorname{rad}(n)$, contribute $t\sum_{q\mid n}\log(q)/(2(q-1))$. Indeed $\sum\mu(d')\log(d')=0$ as $n$ has at least two distinct prime factors, and $\sum \mu(d')\log(d')/d'=-(t/n)\sum_{q\mid n}\log(q)/(q-1)$. The archimedean factor gives $(2\pi)^{-t}$. The product of faithful Hecke residues has logarithm $o(t)$ by (6), giving (2).

Finally $N\mathfrak f_p\asymp_E p$ and $D_*\ge(4c_K\sqrt{n/t})^t$ by the fixed-field abelian height gap and primitive lattice estimate of R2143. Taking logarithms and using $p^{v_p H_{\rm st}}\le H_{\rm st}$ proves (3). The estimates concern all faithful characters together. The main prime-frequency assertion for the distinguished original character remains open.
