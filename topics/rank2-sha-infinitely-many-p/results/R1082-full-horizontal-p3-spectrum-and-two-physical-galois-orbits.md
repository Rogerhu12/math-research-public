# Both signs and the two wild Galois orbits of the conductor-$p^3$ test

**会话核验：2026-11-30。** 接续[实际水平 p³ 新测试](R1082-genuine-horizontal-p3-new-test-for-the-opposite-cusp.md)，残余权的输入为[完整局部化谱](R1082-full-localized-proper-jacobian-spectrum.md)。根核整 old 商、全部 graded 角及两个 corner、两号 exact new 维数、实际加法 Fourier 局部算子和真 global Hecke 线；这里只数所指定物理完成域的共轭。

Use the actual fixed scalar tame module in the preceding conductor-$p^3$ horizontal-period result. The study prime is $p\equiv11\bmod56$, and the residual Hecke system $\mathfrak m$ is that of the spherical $h$ on $E_{274}$. Use the same good-away idempotent $\mathcal P$ on all the finite path modules. The underlying scalar module and Hecke operators have a rational model. If using fixed algebraic toric normalizations, take a fixed unramified coefficient extension $\Phi/\mathbf Q_p$ for them and retain their common scalar. Here the two Serre weights admitted by $\mathfrak m$ are precisely $\mathbf1$ and the untwisted Steinberg weight. Each has multiplicity one in the localized definite coefficient functor at this tame datum. These are the inputs of the full-localized-spectrum and two-edge results. In particular Iwahori localization consists of the two old neighbor evaluations and the unit Gram argument identifies this statement integrally. The formulas below use the full localized module, not just a choice of local inertial type.

At each sign of path reversal, the characteristic-zero exact conductor-$p^3$ localized scalar space has dimension $p-1$. There are $p-1$ separate one-dimensional local Fourier summands for that sign, indexed by $t\in\mathbf F_p^\times$. Each is a genuine global eigenspace for good Hecke operators. At the positive sign the horizontal test is a precisely normalized difference of the complete periods in the two *physical* Galois orbits, with representatives $t=1,-1$. The statements involve only the specified localizations of the eigenvalue fields. They give neither an estimate at other primes above $p$ in the global fields nor an assertion that one of these periods is already primitive.

## The integral old quotient and its two signs

Work with integral functions on nonbacktracking three-edge paths and the two degeneracy pullbacks from two-edge paths. On the $p$ by $p$ fiber of each oriented central edge write $r,k$ for the affine left and right coordinates of the preceding proof. The two images are functions of $(r,\text{edge})$ and $(k,\text{edge})$. Their sum is saturated: vanishing of every mixed finite difference says that the value at $(r,k)$ equals the sum at $(r,k_0)$ and $(r_0,k)$ minus that at $(r_0,k_0)$. This gives an integral left and right function. Choose origins on orbit representatives and average over their actual finite stabilizers, whose orders are $p$-units. This remains a decomposition in the fixed scalar tame module. Conversely every such sum has zero mixed differences. This criterion works over the valuation ring and over its residue field. In particular the quotient by the two old images is torsion-free and commutes with reduction. It is not necessary to split the characteristic-zero orthogonal new part integrally. The Hecke idempotent commutes with these operations, as do the two sign projectors $(1\pm\mathsf w)/2$.

In characteristic $p$ every fiber function has a unique representative of individual degrees at most $p-1$ in $r,k$. Filter by total degree. Changes of oriented chart are independent affine transformations of the variables, with reciprocal slopes. On associated graded the monomial $r^i k^j$ at the central Iwahori therefore has diagonal character $\alpha^{i-j}$, up to reversing all characters with the frame convention, where $\alpha(\operatorname{diag}(a,d))=a/d$. The pro-unipotent translations act trivially there. On the full path graph the corresponding graded space is the fixed tame definite module with this coefficient at Iwahori level, equivalently with the finite coefficient $\operatorname{Ind}_{B(\mathbf F_p)}^{\mathrm{GL}_2(\mathbf F_p)}\alpha^{i-j}$ at the initial vertex. This assertion includes the actual good Hecke transports. Stabilizer averaging makes the associated definite functor exact; intersecting with the two old images removes exactly the monomials $i=0$ or $j=0$. The latter assertion also follows on taking the fiber quotient above and then its polynomial filtration.

For completeness if $u=i-j$ and $2u\ne0\bmod p-1$, up to a determinant twist and possible dual the indicated induction consists of functions on nonzero vectors homogeneous of degree $d$, with $1\le d\le p-2$. Its homogeneous polynomials of degree $d$ form the simple submodule of dimension $d+1$. Pair with homogeneous functions of degree $p-1-d$ by summing the product over projective lines. This is a perfect pairing, independent of representative, and the homogeneous polynomials in the two spaces pair to zero: the sum over the lines of any polynomial of degree $p-1$ is zero, including the contribution at infinity. By dimensions the quotient is dual to the simple polynomial module of degree $p-1-d$. Both dimensions are strictly between $1$ and $p$. Thus neither admitted Serre weight occurs. For $u=(p-1)/2\bmod p-1$ the induction is the permutation representation twisted by the nontrivial quadratic determinant. Its two weights are the corresponding twists of $\mathbf1$ and $\mathrm{St}$, also excluded. For $u=0\bmod p-1$ the localized graded piece is exactly the two old Iwahori lines.

In the full three-path space the surviving indices are $i=j$ and the two off-diagonal corners $(0,p-1),(p-1,0)$. In the quotient by the true old images only $i=j=1,\ldots,p-1$ remain. Reversal exchanges $r,k$ with reciprocal slopes in the compatible charts. It acts on each graded $(i,i)$ by reversing the marked central edge, without further factor on $(rk)^i$. On the two localized old Iwahori vectors it interchanges the endpoint evaluations with their transports. Thus each such graded piece contributes one dimension to each sign. The two off-diagonal corners in the full module are exchanged and are both removed in the quotient, as is the $(0,0)$ piece. The exact sign projectors and torsion-free quotient give characteristic-zero dimension $p-1$ for each sign. In characteristic zero the quotient has the same signs and dimensions as the orthogonal exact-conductor-three space by the newvector and endpoint-degeneracy comparison. This does not identify their integral lattices.

## The individual Fourier summands all occur

Let $\zeta=\zeta_p$ and set
$$
 K_t(r,k)=\sum_{a\in\mathbf F_p^\times}\zeta^{ar+(t/a)k},
              \qquad t\in\mathbf F_p^\times .
 \tag{11}
$$
On each fiber take the space of all additive Fourier coordinates $(a,b)$ with $a b=t$. Diagonal changes of chart have reciprocal slopes and preserve the product; translations multiply these coordinates by phases and preserve their span. Reversal swaps the two frequencies, also preserving their product. Thus these are well-defined characteristic-zero subspaces of the genuine path space. The decomposition is $p$-local: on a reference central edge the pro-unipotent Iwahori acts on the two affine coordinates by its quotient $\mathbf F_p^2$ of independent translations, given by the upper-right entry and the lower-left entry divided by $p$ in a scalar-unipotent frame. This quotient is normalized by the Iwahori. The sum of the ordinary Fourier idempotents for $ab=t$ is invariant under this normalization. Applying it on every central edge commutes with translating paths by $\mathrm{PGL}_2(\mathbf Q_p)$; equivalently it is a local Hecke endomorphism of the permutation space on the three-edge segments. In particular it commutes with all good-away Hecke correspondences. The Fourier idempotents here are characteristic-zero devices. No denominator $p^2$ from them will be used to obtain an integral vector. The common zero-trace space of the two endpoints is exactly the sum of these subspaces in characteristic zero, since a zero of either frequency is precisely an endpoint degeneracy.

With the same charts and stabilizer averages as in (9) define
$$
 Y_{t,\pm}=\frac12(1\pm\mathsf w)\big(h(w_a)K_t(r,k)\big).
 \tag{12}
$$
Both endpoint traces vanish exactly by additive-character orthogonality. The lines of (12) retain all the physical tame transports. The vector and its projected value have coefficients integral in $\Phi(\zeta+\zeta^{-1})$, since replacing $a$ by $-a$ in (11) proves reality over that field. Modulo $\zeta-1$ the Kloosterman sum is $-1$. Consequently
$$
 \mathcal P Y_{t,\pm}\equiv
        -\big(h(w_a)\pm h(w)\big)/2\pmod{\zeta-1}.
 \tag{13}
$$
The old Iwahori functions on the right already belong to the original $\mathfrak m$. Each is nonzero as a function. For the plus sign use $T_p h=0$ at a nonzero residual vertex as in (10). For the minus sign equality of all neighbor values with $h(w)$ there would instead give $(p+1)h(w)\ne0$. Hence (12) supplies a primitive vector in every $t$ for each sign, even after actual localization. Since the total dimension for each sign is $p-1$, each of its $p-1$ mutually disjoint summands has dimension exactly one. In particular these are genuine good-Hecke eigenvectors, without dividing by their possibly nonunit norms. Distinct $t$ in a given sign have distinct global automorphic systems. Indeed each local irreducible occurring here has a one-dimensional conductor-$p^3$ newvector space. The local product-frequency idempotents above act on that one-dimensional space by either zero or one. One such representation cannot occupy two different $t$, including if a fixed tame invariant space elsewhere had multiplicity. Strong multiplicity one then separates the global systems by their good Hecke eigenvalues.

For $\sigma_u(\zeta)=\zeta^u$ over $\Phi$, formula (11) gives $\sigma_u K_t=K_{u^2 t}$. The edge charts, the averages, $\mathsf w$ and the integral projector can all be taken over $\Phi$. Thus the two representatives $t=\pm1$ give exactly two *local* Galois orbits at each sign, both of size $(p-1)/2$ because $p=3\bmod4$. The eigenlines and their eigenvalues are defined over $\Phi(\zeta+\zeta^{-1})$, and the distinct conjugate systems give the full degree $(p-1)/2$ over $\Phi$. The involution traces are on the full physical residue system. This argument does not count the other possible physical completions of one global Hecke field by replacing it with $\mathbf Q(\zeta+\zeta^{-1})$.

## Gauss normalization for the actual horizontal evaluation

Write $[a]\in\mathbf Z_p^\times$ for the Teichmüller lift and
$$
          \tau=\sum_{a\ne0}[a]^{-1}\zeta^a .
$$
One has $\sigma_u\tau=[u]\tau$ and $\tau/(\zeta-1)\equiv -1\bmod\zeta-1$ by expansion and summing $a[a]^{-1}$ over $a\ne0$. In particular $v_p(\tau)=1/(p-1)$. Two independent one-variable Gauss sums give the **exact** identity
$$
             \sum_{t\ne0}[t]^{-1}K_t(r,k)
                           =\tau^2[r][k].
 \tag{14}
$$
If one coordinate is zero both sides vanish. Apply the same stabilizer averages, orientation average, full integral $\mathcal P$, and complete horizontal period $\mathcal T_{L,3}$ as in (7). Let $P_{+,t}=\mathcal T_{L,3}(\mathcal P Y_{t,+})$ with the normalization (12), and let $e_{\omega^2}$ denote the idempotent for $\sigma_u\mapsto [u]^2$ in the Galois group of $\Phi(\zeta+\zeta^{-1})/\Phi$. Formula (14) gives
$$
 \mathcal T_{L,3}(\mathcal P Z)
     = \frac{p-1}{2\tau^2}\,
                    e_{\omega^2}(P_{+,1}-P_{+,-1}).
 \tag{15}
$$
In fact $\sigma_u P_{+,t}=P_{+,u^2t}$, and $[-1]^{-1}=-1$ accounts for the sign of the second orbit. The denominator in (15) costs exactly $2/(p-1)$ in normalized valuation. The integral left side supplies the precise divided expression, independently of any Fourier projector on a lattice. In conjunction with (7), the reduction of (15) is the original complete opposite-cusp first coefficient under $v_\lambda(t_p)\ge2$. The algebraic test vectors in the two periods have already been normalized at the physical prime by (13). The formula does not assert that their difference has valuation exactly $2/(p-1)$ at infinitely many primes.
