# R15 — All ordinary torsion shells with the actual marking characters

**已证明，中间结果。主目标尚未解决。** The theorem is first proved on the full marking ray; the final section retains the two actual deck eigenvalues and extends the individual-row criterion to every sufficiently large split prime. All quotient-character tests remain in the statement.

Fix a sufficiently large split prime $p$ **on the full Gaussian ray of the given common fine marking**. This means that $p=\pi\bar\pi$ with $v_p(\pi)=1$ and $\pi,\bar\pi$ both acting identically on that marking. Use the same physical/dual bases and the same original conductor-$800$ numerator map as in [R12](R12-the-ordinary-first-shell-of-the-same-original-elliptic-germs.md). Put $J(q)=\log_A(F(q)-F(1))$, $q=1+s$, $X_b=C\log q$, and $D=q\,d/dq$. The original center image is torsion. One can also use a fixed CM linear combination of the two numerator maps after their transport to the same marked chart, imposing the full ray of both markings. The Hecke eigenvalue $a_p$ of $A$ is the same in both terms. Let $\mathscr B$ consist of centered functions analytic on the entire open disk $|q-1|<1$, after scalar extension to $\mathbf C_p$.

Take any nontorsion fixed Gaussian rotation $\beta$ at this good prime, or a product giving the topological generator of the closed subgroup of a fixed finite list as in R9 supplement. Set
$$
    H=\overline{\langle\beta,\mu_4\rangle}\subset\mathbf Z_p^\times,\qquad
    \delta_\beta f(q)=f(q^\beta)-f(q),\qquad Y_j=\delta_\beta^{-j}J .
$$
The inverse specifies the unique centered characteristic-zero germ. All $Y_j$ are invariant under $\mu_4$ by the original fourth symmetry. The group $H$ is open since $\log_p\beta\ne0$. For a character $\chi$ of the finite quotient $\mathbf Z_p^\times/H$, write $\chi=\omega^a\chi_{\rm pr}$, $\xi=\chi_{\rm pr}(1+p)$, and define
$$
  B_\chi(T)=\int_{\mathbf Z_p^\times}\chi(x)x^{-1}
                (1+T)^{\log_p x/\log_p(1+p)}d\mu_{DJ}(x)
            =H_{J,a}\big(\xi(1+T)-1\big),
$$
where $\mu_{DJ}$ and $H_{J,a}$ are the measures and branches of R12. For every integer $d\ge1$,
$$
       \boxed{\quad Y_d\in\mathscr B
              \ \Longleftrightarrow\
              \operatorname {ord}_{T=0}B_\chi(T)\ge d
                 \text{ for all }\chi\in(\mathbf Z_p^\times/H)^\vee.\quad}       \tag{1}
$$
In particular, if $H=\mathbf Z_p^\times$ and the original usual primary group is infinite at $p$, then the original twice-divided germ $Y_2$ is analytic throughout the unit disk. This uses R12's implication $\operatorname{ord}_0H_J\ge2$. Full residual generation modulo $\mu_4$ suffices for R12's first-shell theorem. For the present full-disk implication from that single branch, the principal component must also generate $1+p\mathbf Z_p$ unless the extra finite-character zeros are separately supplied. Formula (1) describes all such extra tests.

## The weight-two moving point trace on the full marking

Put $u=\bar\pi^2\in\mathbf Z_p^\times$ and $r=\pi/\bar\pi=p/u$. For an analytic function on the entire disk let
$$
    (\mathcal T f)(q)=f(q^{p/u})+\sum_{Y^p=q^u}f(Y).
$$
The finite root sum is analytic on the unit disk: on nested strict source disks approaching its boundary, the power map is finite free of degree $p$ as in [R50, complete root trace and last section](../../Astra-TwoSha-421b40c0-20261203/results/R50-ordinary-moving-hecke-trace-of-the-fixed-gaussian-germ.md), and one takes the finite algebra trace on each. These formulas agree at nested radii. The connected branch and **all** $p$ étale-side branches are exactly the actual marked isogeny correspondence in R50. Here the weight-two object is the elliptic point. There are no weight-one Hodge-line multipliers on a sum of such points. The map on the modular Jacobian is an eigenmap for the unweighted sum with eigenvalue $a_p$, up to a torsion constant for the normalized maps as explained in R12. Subtraction of the $p+1$ target centers and $a_p$ source centers contributes torsion, since the full ray identifies all the centers with the same actual torsion numerator point. Taking elliptic logarithms gives
$$
                         \mathcal T J=a_pJ.                                  \tag{2}
$$
The identity holds on the disk via the analytic correspondence, or first near the source and then everywhere by the identity theorem. Formula (2) uses the full-ray identification. On an arbitrary ray the horizontal charts in (2) need not have the same marking. The R12 first-shell theorem does not require this stronger condition.

For every unit $b\in\mathbf Z_p^\times$ the substitution $q\mapsto q^b$ commutes with $\mathcal T$: it permutes the entire root fiber with the source changed by that power. In particular if $Y_j\in\mathscr B$ and $(\mathcal T-a_p)Y_{j-1}=0$, then $(\mathcal T-a_p)Y_j$ is constant. Its difference under $\beta$ vanishes, and on the formal coordinate $\log q$ only degree zero is invariant. That constant equals $\sum_{\zeta^p=1}Y_j(\zeta)$ by centering.

## Orbit sums and the first occurrence of a given character

For any centered $\mu_4$-invariant $f\in\mathscr B$, the based inverse $\delta_\beta^{-1}f$ belongs to $\mathscr B$ exactly when all the sums of $f$ on the $H$-orbits of primitive $p^k$-th roots vanish for every $k\ge1$. This is the strict-disk proof in R12 repeated on larger strict disks. For clarity choose a slightly larger disk inside the unit disk to bound the integral before restricting. The cyclic Volkenborn operator average converges there since $P_{\beta^{sp^h}}\to1$ in operator norm for $s=\operatorname{ord}(\beta\bmod p)$, by the integral power series and the strict radius. Its value at a root is the mean on its finite $\beta$-orbit, since all sufficiently long averaging lists consist of full orbits. Its germ times $(\log_p\beta)^{-1}d\log\log q$ is the differential of the unique based inverse. The only poles before the chosen boundary are the simple zeros of $\log q$ at the finitely many roots of unity there, including $1$ where the numerator is zero. Orbit vanishing removes each pole; the remaining differential integrates on smaller disks, and the normalized primitives are compatible. Necessity also follows directly by telescoping around each orbit. Each $H$-orbit is a union of $\beta$-orbits differing by fourth-root substitutions on which $f$ is invariant, so their means agree.

Fix compatible primitive roots $\zeta_{p^k}$. For any $\chi$ of the quotient factoring modulo $p^k$ write
$$
                S_{k,\chi}(f)=\sum_{b\bmod p^k,\ (p,b)=1}
                              \chi(b)\,f(\zeta_{p^k}^b).
$$
The vanishing of these sums for all available characters is equivalent by finite Fourier inversion to all the preceding orbit means at level $k$. Define the starting level $c(\chi)\ge1$ to be the conductor exponent for a nontrivial character and to be $1$ for the trivial character. Suppose $(\mathcal T-a_p)f=0$. For $k\ge c(\chi)$ multiply this equation at $\zeta_{p^k}^b$ by $\chi(b)$ and sum. The étale-side contribution is $\chi(u)^{-1}S_{k+1,\chi}(f)$, since a target exponent $h$ satisfies $h\equiv ub\bmod p^k$. For $k\ge2$ and $\chi$ factoring modulo $p^{k-1}$ the connected term is $p\chi(u)S_{k-1,\chi}(f)$, by $q^{p/u}=\zeta_{p^{k-1}}^{b/u}$. For $k=c(\chi)\ge2$ the connected term is zero by summation on the kernel of reduction. At $k=1$ it is zero for every $\chi$ by centering. Thus it is enough that $S_{c(\chi),\chi}(f)=0$ for every $\chi$: the recurrence then proves all higher sums vanish. This is how a finite list of character tests controls all torsion levels; a new primitive wild character still requires its own starting value.

## Finite Fourier comparison in every multiplicative character

Write $c=c(\chi)$ and extend $\chi$ by zero on multiples of $p$ in $\mathbf Z/p^c$. Put
$$
 c_b=p^{-c}\sum_{v\bmod p^c,\ (p,v)=1}\chi(v)\zeta_{p^c}^{-bv},
 \qquad M_\chi(f,m)=\sum_{b\bmod p^c}c_b(D^m f)(\zeta_{p^c}^b).
$$
For a nontrivial character primitive of conductor $p^c$, $c_b=0$ for $p\mid b$ and $c_b=\chi(b)^{-1}c_1$ for $(b,p)=1$. The first equality follows by translating $v$ by the kernel of reduction modulo $p^{c-1}$ if $c\ge2$, or by the sum of the nontrivial character for $c=1$. The second follows by changing $bv$ to $v$. Also $c_1\ne0$, since otherwise Fourier inversion of the nonzero function $\chi$ would give zero. For the trivial character $c=1$, $c_0=(p-1)/p$ and $c_b=-1/p$ for $b\ne0$. Hence, for centered $f$, vanishing of $M_\chi(f,0)$ is equivalent to vanishing of $S_{c,\chi^{-1}}(f)$.

For $m>0$ divisible by $p-1$ boundedness of the Amice measure of $DJ$ gives the **exact** identity
$$
  M_\chi(J,m)
  =\int_{\mathbf Z_p^\times}\chi(x)x^{m-1}\,d\mu_{DJ}(x)
  =B_\chi((1+p)^m-1).                                                     \tag{3}
$$
Indeed substitution of $\zeta_{p^c}^b$ in the bounded transform of $DJ$ is legitimate, and $\sum_b c_b\zeta_{p^c}^{bx}=\chi(x)$ for units and $0$ off the units. For every centered $f\in\mathscr B$ and $m_\nu=(p-1)p^\nu$ there is also the limit
$$
                      M_\chi(f,m_\nu)\longrightarrow M_\chi(f,0).
$$
To see this take a closed disk of radius $R<1$ sufficiently near $1$ that $q\mapsto w=q^{p^c}$ is finite free of degree $p^c$ onto the disk of radius $R^{p^c}$ (iterate R50), and $p^{-c}R^{-p^c}<1$. Write $f=\sum_{v=0}^{p^c-1}q^v f_v(q^{p^c})$. On the $v$th summand $D=v+p^cD_w$. Fourier weighting at the roots deletes the summands with $p\mid v$ even at $m=0$. For the units $v$, $(v+p^cD_w)^{m_\nu}\to1$ in norm by the strict bound on $p^cD_w$. This proves the asserted limit.

If $Y_j\in\mathscr B$, the characteristic-zero identity $\delta_\beta^jY_j=J$ holds on the entire disk. The Fourier projector defining $M_\chi$ is invariant under permutation of the roots by $\beta$, because $\chi(\beta)=1$. Differentiating gives
$$
            M_\chi(J,m)=(\beta^m-1)^jM_\chi(Y_j,m).
$$
Consequently $Y_j\in\mathscr B$ implies $\operatorname{ord}_0B_\chi\ge j$ for every listed $\chi$: otherwise (3) divided by $(\beta^{m_\nu}-1)^j$ would diverge, contradicting the finite limit. In this case the same limit gives
$$
           M_\chi(Y_j,0)=
          \left(\frac{\log_p(1+p)}{\log_p\beta}\right)^j [T^j]B_\chi(T).
                                                                             \tag{4}
$$
This proves necessity in (1), including the correct factorial convention.

For sufficiency suppose all the stated zero orders are at least $d$. Begin with $Y_0=J\in\mathscr B$ satisfying (2). If $0\le j<d$ and $Y_j$ is analytic and homogeneous for $\mathcal T-a_p$, (4) says every initial character sum of $Y_j$ vanishes. The Hecke recurrence and the orbit criterion give $Y_{j+1}\in\mathscr B$. Its trace defect is constant by commutation. The trivial-character case of (4), together with the explicit trivial weights, gives
$$
    (\mathcal T-a_p)Y_{j+1}=
       -p\left(\frac{\log_p(1+p)}{\log_p\beta}\right)^{j+1}
                    [T^{j+1}]H_J(T).                                     \tag{5}
$$
For $j+1<d$ it is zero, giving the required induction. For $j+1=d$ it may be nonzero; no further analyticity is needed. In particular the trace for $Y_1$ is homogeneous when $H_J'(0)=0$. The trace for the already analytic $Y_2$ may contain the nonzero term $-p(\log_p(1+p)/\log_p\beta)^2H_J''(0)/2$. This proves (1).

The fixed global vector in [R9 supplement](R9-supplement-one-global-vector-and-weighted-product-denominators.md) extends throughout this same ordinary disk whenever (1) holds with $d=2$: its comparison vector consists of finite polynomial angular translates of $Y_2$, and every global-minus-local component has integral coefficients in the integral ordinary chart $t=t(q-1)$. Conversely, if the whole vector is analytic there then the local group-ring square-ideal argument of R12, applied on every strict disk, gives the analyticity of the uniquely centered $Y_2$ there. No claim of full closure for cofinitely many primes is used. This local full-ray statement does not prove a nonzero ordinary leading coefficient at infinitely many primes.


## The actual two horizontal marking characters off the full ray

The full-disk criterion (1) of [the all-shell calculation](#r15--all-ordinary-torsion-shells-with-the-actual-marking-characters) holds for each original conductor-$800$ numerator $J_{F_d}$ at **every sufficiently large split prime**, with the same list of quotient characters. Here is the moving correspondence retaining its two actual compact-unit factors when the prime is outside the full marking ray. The assertion is for each genuine test tensor separately.

Take a fixed principal level $N$ carrying the actual maps and marks (or pull the given level back to this principal level). Choose the CM embedding and right-action convention at the designated square $(E,\eta)$, where $\eta$ gives the full ordered level basis. For $\alpha=\pi,\bar\pi$ define $k_\alpha$ by the Gaussian multiplication matrix on the basis at $v\mid N$, and by $1$ elsewhere, in particular at $p$. The right deck action sends $\eta$ to $\eta\circ k_\alpha=[\alpha]\circ\eta$. If a left or inverse level-basis convention is used, $k_\alpha$ denotes the actual deck element giving this same transported basis; the eigenvalue is the scalar of its pullback. In the specified right convention put
$$
       e_{\alpha,d}=\xi_{d,0,f}(k_\alpha)^{-1},
       \qquad \xi_{d,0}=\chi_d\,\theta_5^{-1}
$$
for the numerator. These compact-unit eigenvalues are fourth roots of unity. Their product equals one: $k_\pi k_{\bar\pi}$ is a rational scalar $p$ at each $v\mid N$ and identity elsewhere, and the local toric characters are trivial on the rational centers.

Indeed the actual finite pure tensor has the inverse-character type for this **entire compact unit torus**. At nonsplit exceptional places this is the original character line; at the one-ramified-constituent split places the ratio of the two diagonal units acts on the Kirillov function by its indicated multiplicative character (the central action is trivial). At $\ell$ on the numerator the actual quadratic Gauss line, supported on units, transforms by the same prescribed quadratic unit character. At the remaining places the compact units preserve the spherical vector. These are the lines in [common-conductor R67, fixed tame test lines](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-both-original-secondary-periods-on-the-curve-of-conductor-800.md#fixed-tame-test-lines-and-their-genuine-phase) and [original R67, finite-unit action in §2](../../Astra-TwoSha-421b40c0-20261203/results/R67-original-central-ratios-from-two-adjacent-elliptic-periods.md). Thus the finite right translation multiplies the actual weight-two differential by $e_{\alpha,d}$ on the union of components. For the contracted map this follows by applying the $I$-linear contraction $f_1+i f_2\mapsto f_1+[i]f_2$ to the right-action identity on the rational modular-parametrization representation, or on differentials by $[i]^*\omega=i\omega$. On étale deformations the deck element only changes the finite level basis. Its $p$-component is identity, so the underlying deformation and the chosen physical/dual bases are preserved. Integration based at the respective centers identifies the logarithm germ at $(E,[\alpha]\eta)$ with $e_{\alpha,d}J_{F_d}(q)$ in the same underlying ST coordinate. This uses compact-unit equivariance across the components. It does not extrapolate the vanishing of R67's external conjugate from one component to a different component.

Choose the original square as **source**, with its given marking. The two horizontal quotients, after identifying their underlying canonical curves with $E$, are the maps $[\pi]$ and $[\bar\pi]$ from that fixed CM elliptic curve. Their prime-to-$p$ output markings are exactly $[\pi]\eta$ and $[\bar\pi]\eta$, by transporting the ordered basis through the quotient. These identifications exist because the two CM ideals are principal, and specify the maps, not only the resulting unmarked $j$-invariants. Changing a Gaussian generator by a fourth root merely changes that target identification by the corresponding actual automorphism, with the transported basis and the ST action changed together. For these chosen identifications the [R50 Katz lifting equations](../../Astra-TwoSha-421b40c0-20261203/results/R50-ordinary-moving-hecke-trace-of-the-fixed-gaussian-germ.md#exact-horizontal-and-nonhorizontal-hecke-terms-on-the-full-ray) on the underlying deformations are $q^{p/u}$ for the connected branch and $Y^p=q^u$ for all $p$ étale-side branches, $u=\bar\pi^2$. They use the chosen Gaussian endomorphisms on the two $p$-adic Tate factors; including the finite-level deck transformations has no effect on those factors. Every member of the étale-side target family has the same reduced tame marking. The identification by $k_{\bar\pi}$ on that entire connected deformation disk follows from uniqueness of étale lift of its finite basis after reduction, equally on all $p$ characteristic-zero members of a fiber.

The sum of all $p+1$ uncentered elliptic points is $[a_p]$ of the source point modulo a torsion constant. The images of the original center and its two transported centers under the numerator are torsion: for the former this is R67, and the finite right action on the cusp-normalized quasi-map gives the latter by the same scalar modulo torsion. Equivalently R6/R12's marked CM reciprocity gives the same assertion. On taking the original based logarithms one obtains
$$
 \boxed{\quad
 (\mathcal T_d J_{F_d})(q):=
 e_{\pi,d}J_{F_d}(q^{p/u})
       +e_{\bar\pi,d}\sum_{Y^p=q^u}J_{F_d}(Y)=a_pJ_{F_d}(q).
 \quad}                                                                    \tag{1}
$$
Thus the actual marks need not be rationally identified. Their two phases are included. Equation (1) specializes to the previous full-ray identity when both deck elements are trivial.

The constant scalars commute with all unit power substitutions. In the proof of the full-disk criterion the coefficient of $S_{k+1,\chi}$ in the recurrence becomes the nonzero $e_{\bar\pi,d}\chi(u)^{-1}$; each connected term is multiplied by $e_{\pi,d}$. This propagates vanishing from exactly the same initial levels. Formula (5) of that proof becomes
$$
  (\mathcal T_d-a_p)Y_j=
       -p e_{\bar\pi,d}
         \left(\frac{\log_p(1+p)}{\log_p\beta}\right)^j[T^j]H_{J_{F_d}}(T)
$$
at the indicated stages of the induction. Necessity of the finite-character tests does not involve the moving trace. This proves the individual-row full-disk criterion off the full ray, still with the complete principal/tame quotient tests from that calculation. In particular if $\overline{\langle\beta,\mu_4\rangle}=\mathbf Z_p^\times$, the usual-infinity implication on either original row gives its entire-unit-disk continuation for $Y_2$ at this $p$.

For the common linear combination $F_{137}+[h]F_{219}$, the two torus characters can differ, as R67 records explicitly at $137$ and $73$. When they differ on $k_\pi$, equation (1) is a pair of diagonal equations on the two-row vector. Under usual infinity of both groups the resulting analytic continuations may then be added to give the based continuation of the fixed combination. A scalar Hecke equation with a single pair of phases for the combination is justified on the full ray, or whenever the two rows have the same phases. No cofinite assertion on generation, and no infinite set of nonzero original secondary periods, follows here.
