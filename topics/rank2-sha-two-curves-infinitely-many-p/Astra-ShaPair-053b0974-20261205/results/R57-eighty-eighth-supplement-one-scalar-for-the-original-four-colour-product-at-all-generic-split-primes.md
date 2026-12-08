# A common scalar for the marked four-colour product at different generic split primes

Keep the fixed $B,y$, components-clearing multiple $L$, elliptic frames and original four-colour marks of the fixed semiabelian-point comparison. Write $N_d(q)=\#E_{219}(\mathbf F_q)$, $N_1(q)=\#E_1(\mathbf F_q)$ and $\pi=a_q+b_q i$ for the marked primary generator. These $a_q,b_q$ are its actual integer coordinates. At a fixed sufficiently large study $p$ one and the same $\mathfrak c_p\in\mathbf Z_p$ satisfies
$$
 {N_d(q)\over N_1(q)}\,j_q(\mathcal B_q)^2
       =\mathfrak c_p\, j_q([N_d(q)]\bar y)^2\pmod{p^h}                \tag{1}
$$
for every allowed depth $h$ and every generic $q$ at that depth. Here $p^h\mid q-1$, $\pi\bmod\mathfrak p\ne\pm1$, the original R57.54 old ray and colour marking are used, and at a split study prime the two study places must split in the order-$p^h$ ratio extension. Either study splitting type is allowed. The study and all old conventions, including the chosen $y$, are fixed throughout. The square is intrinsic under reversing the split-torus coordinate, and both sides change by the same square if the angular generator is changed.

The valuation of $\mathfrak c_p$ is the whole usual primary length $t$, interpreted as infinity in the infinite-primary case. Moreover $\mathfrak c_p=u_p^2$ for some $u_p\in\mathbf Z_p$, determined up to sign. At each $q$ allowed at depth $2h$, at the lower precision one therefore has the actual congruence
$$
    {b_q\over a_q-1}\,j_q(\mathcal B_q)
              =\pm u_p\,j_q([N_d(q)]\bar y)\pmod{p^h}.                \tag{2}
$$
The sign may depend on $q$. In particular $v_p(u_p)=v_p(\Gamma_{219,p})$. There is no assertion here that $u_p$ is nonzero for unboundedly many study primes.

## Fixing the determinant orientation without dividing a primary cofactor

Put $m=p^h$, and use the same finite Gaussian coefficient ring $R$ and ratio algebra $A$ as in the semiabelian-point proof. Fix once at this precision two distinct rational inert auxiliary primes $s,\ell$ whose finite rows on both projected ordered point bases are independent modulo $p$. Use the original R57.8 and R57.10 basis packets; at inert study use the same translates and Gaussian-dual identification as in R57.79. These two auxiliary primes split in every ratio field $F$ under consideration since a rational principal generator has unit ratio at the two Gaussian primes over $q$. In particular arbitrary variation of $q$ does not require changing these two calibrating primes. Fix at $s,\ell$ the order-$m$ tame quotient coordinates, a choice of generator or contraction on each tensor factor of the Kolyvagin system, bases of the corresponding singular modules, and the matching finite–singular rows, in the order $s,\ell$. These choices are over the ground field. Over $A$ their lifts at the two completely split places reduce to these choices: the rank-one Frobenius polynomial and the $R$-linear finite–singular comparison at augmentation are the original ones. Changing the labels of the places of $F$ above them gives group monomials of augmentation one.

For any core enlarged to contain this pair, let $M$ be the square presentation, with the study row last. Let $V$ be its two right null columns at augmentation given by the actual fixed points, and let $L_0$ be the two left null rows with each coefficient the true Tate evaluation of the corresponding dual point, including the study coordinate. Both admit completions to invertible matrices. Write $J_{\mathrm{ref}}$ for the matrix of the two unit coordinate columns selecting the singular rows at $s,\ell$, in that order. Write $F_{\mathrm{ref}}$ for the two corresponding finite–singular replacement rows on the relaxed module at augmentation. The determinants of
$$
              L_0 J_{\mathrm{ref}},\qquad F_{\mathrm{ref}} V
$$
are units. Their product $d_{\mathrm{ref}}$ is independent of $q$, of all other core primes and of the basis of the relaxed space. In fact the first matrix consists of the two local Tate evaluations against the fixed singular basis vectors at $s,\ell$; the second consists of the two fixed finite–singular evaluations of the two actual points. These descriptions use only the original ground local modules. They also explain how to keep the signs when ordering a new, larger core: place $s,\ell$ first and use the same ordered tensor contractions each time. The relative sign of replacing these two particular rows then depends only on this ordered pair, or, equivalently, is absorbed in the fixed choice of its finite–singular contractions.

Here is the exact determinant calculation. Complete $L_0,V$ to left and right changes of basis and write $D$ for the complementary square block of $M_0=M(1)$. Combine $\det D$, the two inverse determinants of these basis changes and the reduction of the coefficient of the *same* Stark element at this core into a scalar $w_F\in R$. Let $H=L_0 M'(1)V$, the calibrated first derivative matrix. The degree-two part of the original determinant with no row replacements is $w_F\det H$, including the Stark coefficient. Replace precisely the two selected rows by $F_{\mathrm{ref}}$, now at augmentation. Its determinant including the same Stark coefficient is
$$
                        w_F d_{\mathrm{ref}}.                          \tag{3}
$$
For a direct verification write the additive update as $J_{\mathrm{ref}}(F_{\mathrm{ref}}-J_{\mathrm{ref}}^{\,t}M_0)$. It has rank at most two. In the determinant expansion the zero upper left rows and columns demand two update factors. The surviving contribution on this block is the determinant of $L_0J_{\mathrm{ref}}(F_{\mathrm{ref}}-J_{\mathrm{ref}}^{\,t}M_0)V$, which gives (3). Equivalently add a scalar variable on the update: its determinant polynomial has degree at most two, and the two lower coefficients vanish. This argument works over $R$ even when $w_F$ is zero or a zero-divisor.

By the oriented Stark-to-Kolyvagin regulator, the determinant with these two row replacements is exactly the study reading on $\kappa^F_{s\ell}$ after augmentation. For this assertion the empty and two-prime components are taken from the very same Stark element on the very same enlarged core. The canonical maps are contractions on ordered exterior powers, hence the determinant with two replacement covectors is the alternating determinant in (3), with only the fixed tensor-orientation sign already specified. This comparison involves no change of basis of the entire Stark module between two fields or between two different cores. The two auxiliary places split in each other's tame extensions. The regulator and derivative comparison at these two slots is the BSS II §§4–6 comparison used in R57.79 and R57.85. In the raw description at those slots the cross-Frobenius correction vanishes. Corestriction of the actual normalized elliptic-unit class over $F K(s,\ell)$ to $K(s,\ell)$ applies the two omitted Euler operators at $v=(\pi),w=(\bar\pi)$. After applying both auxiliary derivatives their descended invariant class is acted on by the augmentations of these operators. Equivalently one can apply the derivative to the Euler-system norm identity: the operators commute with both derivatives and the result on $K(s,\ell)$ is invariant. The maps at the fixed two slots agree with the original ones by the complete splitting just explained. Thus the actual value in (3) is
$$
            P_v(1)P_w(1)\,\rho(\kappa^K_{s\ell}),\qquad
            P_v(1)P_w(1)=(1+\pi^{-1})(1+\bar\pi^{-1})
                           ={N_d(q)\over q}.                          \tag{4}
$$
This is at precision $m$, with the fixed Betti twist, smoothing removed as in R57.15 and the actual unnormalized regular corestriction. Corestriction here is augmentation, with no division or multiplication by $[F:K]$. In particular (3)–(4) determine $w_F=(N_d(q)/q)e_h$, where $e_h=\rho(\kappa^K_{s\ell})/d_{\mathrm{ref}}\in R$, up to the one fixed orientation sign. Its truncated valuation is $\min(h,t)$ by R57.79 and R57.83. There has been no division by $w_F$, $\det D$, or a Kolyvagin component.

## The two literal leading coefficients

Compute $H$ in the fixed source and Tate-dual point frames. As the semiabelian-point proof shows by global reciprocity, its diagonal vanishes and its off-diagonal entries are opposites. More precisely the local Kummer class of $y$ is computed at each Gaussian place by multiplying by $N_d(q)$, where this is invertible; its invariant with the true local angular character is $\pm N_d(q)^{-1}j_q([N_d(q)]\bar y)$. The two equal local contributions compensate the division by two in the global point over $2X_2$. Therefore
$$
      \det H = c_{\rm frame}\,
            {j_q([N_d(q)]\bar y)^2\over N_d(q)^2}.                    \tag{5}
$$
The unit $c_{\rm frame}$ is fixed at the study place. For instance taking the projected pairing $e_m(x,[i]y)+i e_m(x,y)$ and the same cup invariants at every place determines the frame, and the only conversion to the fixed Gaussian Tate pairing is a single coefficient unit. There are no choices of separate scalars at $v,w$; the same global cup map and the local reciprocity pairing $j\cup\operatorname{Kum}(u)\mapsto\pm j(\operatorname{rec}u)$ were used at both places. The determinant definition $H=L_0 M'V$ makes changes of any other row frames cancel with their duals.

For the left side, use the precise R57.55 formulas (2)–(3), not just the associated cyclic ideals. Write $C_0=(\Omega_3/\Omega_{219})C_{219,3}^{-1}(s_{219}/s_3)L(E_3,1)/\Omega_3$ in the fixed old normalizations of that proof. At augmentation the period-square multiplier is $C_0 (q-2)N_1(q)/q^2$; the intertwiner counts are $q-2,q$ and the deleted reference Euler product is $N_1(q)/q$. The linear coefficient multiplying $j_q(\mathcal B_q)$ in $P_{219}/P_3$ is $2\pi^{-1}/(72(1-\pi^{-1})^2)$. Since $q=1\bmod m$ and $N_1(q)\equiv -(z-1)^2/z\bmod m$, where here $z$ denotes the full reduction of $\pi$ at precision $m$, the resulting leading coefficient is exactly
$$
               [X^2]K_{219,q}(1+X)
                ={ -4 C_0\over 72^2 N_1(q)}\, j_q(\mathcal B_q)^2
                         \quad\bmod m.                                \tag{6}
$$
The regular Burungale–Flach identification multiplies (6) by a unit independent of $q$. Its Betti vector is the identity vector of the induced CM lattice, whose Fourier coordinates are the same fixed ground vector. The differential normalization is fixed. The $p$-Euler element has augmentation $p+1$ in the supersingular case, and the two specified split factors of R57.83 (4) otherwise, all independent of $q$. Any fixed old Euler operator or smoothing operator has its fixed ground augmentation. Translation or inversion of all regular labels has no effect on this quadratic coefficient since the lower coefficients vanish. These observations follow directly from the integral regular comparison in R57.15 and R57.83, applied to the ratio field as in R57.85.

Equating (6) in this frame to $w_F\det H$ from (3)–(5), and using $q=1\bmod m$, proves (1) at this depth with a scalar $c_h\in R$ independent of $q$; its truncated valuation is the valuation of $e_h$. All $q$-dependent factors have been written explicitly.

## Descending the scalar and taking its square root

At each depth there exists a compatible generic $q$ for which $j_q([N_d(q)]\bar y)$ is a unit, by the central commutator and Chebotarev in the semiabelian-point calculation. Thus (1) uniquely determines $c_h$ and places it in the *rational* coefficient subring $\mathbf Z/m$. At depth $h+1$ take such a $q$ there and reduce its angular generator to depth $h$. The same auxiliary prime satisfies all the lower-depth conditions, including the study-place splitting. Both of the two numerical readings reduce, so $c_{h+1}\bmod p^h=c_h$. This does not require selecting the same calibrating inert pair at consecutive depths. Their unique inverse limit is $\mathfrak c_p$ and has the stated valuation.

In $\mathbf Z/m$ one has $a_q^2+b_q^2=q=1$. Genericity makes $a_q-1$ and $b_q$ units, and
$$
              {N_d(q)\over N_1(q)}
                 ={1+a_q\over1-a_q}
                 =\left({b_q\over a_q-1}\right)^2 .                  \tag{7}
$$
At a prime with the unit denominator reading this shows $c_h$ is a square *in the rational coefficient ring*. The squares in $\mathbf Z_p$ form a closed set (the squaring map is continuous and $\mathbf Z_p$ is compact), so $\mathfrak c_p=u_p^2$. Apply (1),(7) at depth $2h$. If two integral residues have congruent squares at precision $p^{2h}$, at least one of their sum and difference vanishes modulo $p^h$, by the valuation of their product. This gives (2), also when both sides vanish. The comparison calibrates the complete quaternionic product at all these different auxiliary primes against a single study scalar. The existence of a primitive toric residue controls its measuring point and leaves the nonvanishing of $u_p$ at infinitely many study primes open.


## Checked source and normalization

The fixed comparison is [R57.87](R57-eighty-seventh-supplement-a-fixed-rational-semiabelian-point-in-the-generic-four-colour-formula.md), commit a7cd3f45ea58a92b01346b2895da1f374313849b, proof blob 3568fdfdc2467b8377c55e598383765ba11a650c. The root reread the literal cyclic formulas in R57.55, blob 04ff297590b3ccb9887a1af25147be924c4f954e, and the common-core regulator inputs in R57.79 (e0b9e5dd22aa4fc33b316f375836831d23258aae) and R57.83 (edf073560050bc7de14eefe0a937a2a71448129b). The raw proof is the exact 13256-byte blob d26df74d07395fd3941cfa1f850d675fda78c2b7, reread in full.

The scalar depends on the fixed point, components-clearing multiple and source frames specified at the start. A different explicit divisor lift in a generalized Jacobian must be compared in those frames before giving this scalar a numerical value. Its independence of the auxiliary prime does not make it independent of the study prime, or prove its nonvanishing.
