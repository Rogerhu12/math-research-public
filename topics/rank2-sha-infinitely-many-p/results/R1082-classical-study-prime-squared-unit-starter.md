# R1082：研究素数自身的p²环类层给经典系统的单位面

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

固定同一E389和K−7，把研究超奇异p自身的conductor-p²环类层作为实际单位starter。**完整迹关系、通常严格Selmer条件和所得原点的二阶必要消失已付；原点非零尚未付。** 这里p在K分裂或惰均允许，K不随p改变。

Let $E=389\mathrm{a}1$, $K=\mathbf Q(\sqrt{-7})$, and let $p\ge5$ be a sufficiently large good supersingular prime of $E$, distinct from $7,389$. Keep the same oriented cyclic $389$-isogeny, modular map $\phi$, and actual zero conductor-one point as in the classical R1082 theorem. Put $\epsilon=\chi_K(p)\in\{1,-1\}$. The supersingular trace is $a_p(E)=0$. No restriction on the splitting of $p$ in $K$ is made.

## The actual cyclic quotient and all the reverse edges

Let $H_f$ denote the ring class field of conductor $f$. Class number one and units $\{\pm1\}$ identify the group for conductor $p^2$ with the local-unit quotient
$$
 (\mathcal O_K/p^2)^\times/(\mathbf Z/p^2)^\times.
$$
It has order $p(p-\epsilon)$, with a cyclic order-$p$ wild quotient $C$ after killing its prime-to-$p$ part of order $p-\epsilon$. This follows directly from reduction to modulus $p$ and the additive ratio of principal units. At the split prime this is the quotient of the two units by the diagonal; in the inert case its tame factor is $\mathbf F_{p^2}^\times/\mathbf F_p^\times$, with principal-unit quotient of dimension one. Write $L=H_{p^2}^{H}$ with $|H|=p-\epsilon$, $\operatorname{Gal}(L/K)=C$. The true starter point is
$$
 P=\operatorname{Tr}_{H_{p^2}/L}\phi(x_{p^2}).
$$
For squarefree products $n$ of the usual split testing primes different from $p$, take the same complete prime-to-the-selected-quotients traces as in R1082, and take the additional factor $H$ at $p$. The class groups at $n$ and $p^2$ are independent product factors by CRT. Denote by $P_n,P_{np^2}$ the resulting points, with $P_1=O$.

The following computation is on the characteristic-zero Hecke tree. It is valid before specialization at $p$. From an actual conductor-$n$ parent there are $p-\epsilon$ descending $p$-lines. If $p$ splits, two other lines are horizontal, and act by the two genuine prime ideals above $p$, including their transported $389$ flags. For the conductor-one point both are principal and return to this very oriented point. For $n>1$ their Artin actions need not be trivial. If $p$ is inert all $p+1$ lines are descending. From each middle descending point there is exactly one ascending edge, dual to the first edge. Its composite with the first map is $[p]$, which carries the starting $389$ subgroup to itself. All other $p$ lines descend to conductor $np^2$. This gives every length-two downward path exactly once, and the local-unit quotient above acts simply transitively on them over the old ring field. For a middle point $x'$ the Hecke relation after applying $\phi$ therefore gives
$$
 \sum_{\text{down from }x'}\phi(x'')=a_p(E)\phi(x')-\phi(x_n)=-\phi(x_n).
$$
First sum over all the middle points and then trace the other complete fibres. One obtains, for every tester face, the exact integral equality
$$
 N_C P_{np^2}=-(p-\epsilon)P_n .
\tag{1}
$$
In particular $N_C P=O$. The unit in (1) is the number of true middle descending edges with its sign. Even when $p$ is split its two horizontal Artin translates at conductor $n$ do not enter as if they were both identity: the entire middle term already has the coefficient $a_p=0$.

At each further test prime $t$ the usual two horizontal and $t-1$ descending lines give the original norm and local finite--singular calculation of the classical theorem. Choose $t,u,\ldots$ split in $L$ and mutually split in their tester fields. At $t$ this makes all the starter coordinates available individually. The $p^2$-coefficient Shapiro arrays and adjugate formula are unchanged. Splitting at $p$ of a new tester field is unnecessary for (1). If included, it is a real auxiliary prime condition. The requisite Frobenius and Kummer prescriptions are compatible with the additional solvable field $L$: $L/K$ is anticyclotomic of odd degree $p$ and disjoint from a cyclotomic intersection, on which conjugation acts trivially. The rest of the joint evaluation proof uses the same full special-linear residual image and central $-I$ as in the classical criterion.

## First and odd second coefficients

Use $C$ and its generator in the regular-unit-face proof of R1080. Its group-ring identities require the order $p$ of $C$, inversion under $c$, the unit face (1), and the true tester faces, all now available. In particular the zero-cochain adjustment on a unit regular face and the virtual two-tester difference are retained. There is one local change worth making explicit. In the old proof the starter away from $p$ had a vanishing full local cohomology, which removed its contribution to global reciprocity and its local complex from the strict lifting obstruction. Here the starter is $p$ itself. Every rational test is already strict zero there. In the odd-second proof its inverse-regular lift is also strictly zero there, and the strict local complex at $p$ is the zero complex at every coefficient length. Hence it is unnecessary to assert acyclicity of $H^1(K_v,E[p])$ at this starter. The local Kummer dimensions, the bound two for the negative strict obstruction, the availability of one liftable positive test when $d\ge3$, and the unconditional $p$-parity argument are exactly the supersingular classical calculation; this applies even to the ramified action of $C$ at $p$. All the nonzero local comparisons in this argument occur at the auxiliary primes $t,u,\ldots$, not at the research prime.

The classical involution is still $cP=-s_0 P$ for the actual class $s_0\in C$ of the oriented ideal over $389$. This follows by interchanging the two CM orientations using the Fricke involution and the torsion-free cusp normalization; it holds prime to the tame conductor $389$. Under inversion of $C$ the first augmentation coefficient of the point source is positive after the zero bottom; its second is negative when the first is zero. Thus if the rational strict residual dimension is at least three, the original first and full second coefficients of $P$ vanish. Equivalently, with $X=\sigma-1$ and $M=\ker(N_C:E(L)\otimes\mathbf Z_p\to E(K)\otimes\mathbf Z_p)$, one has
$$
 P\in X^2 M.
\tag{2}
$$
Here the equivalence is the integral cyclotomic-lattice argument of R1082, using $E(L)[p]=0$ from its solvable field and the large residual image. If $d\le2$, the usual $p^\infty$-Selmer parity and the finite Cassels pairing give $\Sha(E/\mathbf Q)[p^\infty]=0$ as before. Failure of (2) is therefore a sufficient test for this usual full conclusion. No nonzero coefficient is inferred just from the unit in (1).

## The local depth forced by (2)

At any prime above $p$, the local extension from $K_v$ to $L$ is totally ramified cyclic of degree $p$, of conductor exponent two and lower break one. Indeed local reciprocity maps the units onto the wild quotient $C$ and the second principal units trivially; the first principal units map onto $C$. In the inert case this last map on residue units is the quotient of the $\mathbf F_{p^2}$ additive group by its rational line. In the split case the local ratio uses just one component. The base $K_v$ is unramified over $\mathbf Q_p$. The residue group $E(\mathbf F_p)$ or $E(\mathbf F_{p^2})$ has order prime to $p$, so the local $p$-adic completion equals the formal group $E_1(L_v)$. The supersingular formal logarithm is integral and isometric on its maximal ideal in this degree-$p$ extension. Indeed $[p](z)\equiv u z^{p^2}+\cdots\bmod p$ with $u$ a unit, and all terms of degree $2$ through $p^2-1$ have coefficients in $p\mathcal O$. At $v_p(z)\ge1/p$ all nonlinear terms have valuation strictly greater than $1+v_p(z)$. Iterating $p^{-j}[p^j](z)$ gives the formal logarithm with the same leading term, on every positive valuation layer. For the additive lattice, $X$ takes $\mathfrak m^i$ into $\mathfrak m^{i+1}$ for $i\ge1$, by lower break one (or the integral uniformizer expansion). Thus (2) implies
$$
 \log_E P\in\mathfrak m_{L_v}^{\,3}\qquad(v\mid p).
\tag{3}
$$
This lower bound concerns the complete tame trace in $P$. An untraced quasi-canonical lift, or a single slope of the modular parametrization at its reduction, need not satisfy it.

Sources: the R1082 classical minus-seven norm and two-tester proof, the supersingular strict-complex extension, and Darmon, *Rational Points on Modular Elliptic Curves*, §3.4 for the Heegner Hecke tree and its norm relations.

## Root audit of the starter and local logarithm

The retained input is the [classical minus-seven source](R1082-classical-minus-seven-split-heegner-single-test.md) and its [supersingular strict-local extension](R1082-classical-supersingular-usual-local-conditions.md). Every one of the \(p-\epsilon\) middle edges and every one of the \(p\) downward edges above it is present. At a tester conductor \(n\), the two horizontal Artin actions need not be trivial. The equality \(a_p(E)=0\) eliminates their entire middle-point contribution before any such action could be replaced by an identity.

The local logarithm assertion uses the height-two formal group, not a small-ramification bound for an arbitrary formal group. If \(v_p(z)\ge1/p\), the nonlinear terms of \([p](z)\) all have valuation greater than \(1+v_p(z)\): those of degree below \(p^2\) have a coefficient divisible by \(p\), and those of degree at least \(p^2\) satisfy the same strict inequality from their degree. The successive normalized iterates converge to a strict isometry with leading coefficient one. Its inverse is obtained by contraction on each ideal. Consequently passage from the actual formal-group norm to the additive trace at ramification degree \(p\) is legitimate.

No assertion here is a nonvanishing theorem. The complete local trace must be evaluated before applying the filtration test.
