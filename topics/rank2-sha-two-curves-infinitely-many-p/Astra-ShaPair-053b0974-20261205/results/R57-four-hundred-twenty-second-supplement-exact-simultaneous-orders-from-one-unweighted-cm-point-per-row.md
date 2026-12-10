# R57.422. Exact simultaneous orders from one unweighted CM point per row

Use R421 with $J=\mathbf Q(\sqrt{-311})$, $K=\mathbf Q(i)$. Fix a prime $q$ inert in both, $n=q+1$ prime to 19. Use any nonempty collection $S$ of sufficiently large study primes, split in both fields, dividing $n$; put $m_p=p^{a_p}\Vert n$. For each row let $P_d=P_d[q]$ be a **single** Heegner point, before any derivative or sum over classes. Let
$$
     p^{t_{d,p}}=\operatorname{ord}(\kappa_{d,q}\bmod m_p)
                  =\operatorname{ord}(Z_{d,q}\bmod m_pE_d(J[q])),
$$
where the classes have coefficients $E_d[m_p]$. The order of the zero element is one. The equality is by Kummer and restriction in R421.

Let $L=JK(\{E_d[m_p]:d=137,219,\ p\in S\})$. Select degree-one good primes $\mathfrak r$ of $J$, avoiding all designated characteristics, satisfying
$$
 \operatorname{Fr}_{\mathfrak r}|_L=1,\qquad
 \operatorname{Fr}_{\mathfrak r}|_{J[q]}=g,
$$
where $g$ is any fixed generator of $\operatorname{Gal}(J[q]/J)$. This is a positive-density set. Reduce the single $P_d$ at any prime above $\mathfrak r$ and put $i_{d,p}=v_p(\operatorname{ord}(\widetilde P_d))$. The order is independent of this choice since every conjugate is a Frobenius translate.

**Theorem.** At every such prime $i_{d,p}\le t_{d,p}$. Their joint distribution in relative natural density is exactly
$$
 \Pr(i_{d,p}\le j_{d,p}\text{ for all }d,p)
       =\prod_{d,p} p^{-2(t_{d,p}-j_{d,p})},
       \qquad 0\le j_{d,p}\le t_{d,p}.                            \tag{1}
$$
In particular one can realize **all** the maxima at a single reduction prime. No sum, choice of class lifts, derivative or discrete logarithm is required in the reduction test. It follows that for each study pair, finiteness of the original usual primary is equivalent to the existence of $q,\mathfrak r$ as here with $p\mid\operatorname{ord}(\widetilde P_d)$.

## 1. Field and integral identities

The class number of $J$ is 19. Indeed the counts of reduced forms of discriminant $-311$, for leading coefficients $1,\ldots,10$, are $1,2,2,2,2,4,2,2,2,0$ by testing $-a<b\le a$, $c=(b^2+311)/(4a)\in\mathbf Z_{\ge a}$ with the usual boundary convention. The reduction bound $a\le\sqrt{311/3}$ suffices. The ring class exact sequence at the inert prime gives a cyclic kernel
$\mathbf F_{q^2}^{\times}/\mathbf F_q^\times$ of order $n$, the inertia subgroup at $q$. The full group is abelian of order $19n$, hence cyclic under our restriction.

Write $L=JL_0$ with $L_0$ the Galois compositum over $\mathbf Q$ of $K$ and the indicated division fields. It is unramified at $311$ and $q$ by good reduction. Thus $L_0\cap J=\mathbf Q$; inertia at $311$ in $L/\mathbf Q$ is central. The intersection $L\cap J[q]$ is contained in $J[1]$ by inertia at $q$. It cannot be $J[1]$: its Galois group over $\mathbf Q$ would be dihedral of order 38 by inversion on ideal classes, with noncentral inertia at $311$ mapping onto the quadratic quotient. Hence the intersection is $J$, giving the asserted supply of primes by Chebotarev. Prime ideals of higher residue degree have density zero here.

In one row write $P=P_d$, choose $\sigma=g^{19}$, and take $1,g,\ldots,g^{18}$ as representatives in R421. The Heegner trace relation gives
$$
 N_{\langle\sigma\rangle}P=a_q(E_d)P_d[1]=0.
$$
Indeed the $q+1$ quotients at an inert prime give the conductor-$q$ orbit and the parametrization intertwines $T_q$ with $a_q$ on divisors relative to infinity. Thus, writing $D_{u,h}=\sum_{i=1}^{u-1}ih^i$,
$$
             (g-1)Z=nP,\qquad D_{19n,g}P=19Z.                        \tag{2}
$$
The first equation follows by multiplying the geometric sum by $g-1$, then using $(\sigma-1)D_{n,\sigma}=n-N_{\langle\sigma\rangle}$. Expand the full derivative at $19i+j$: the extra $j$-terms vanish by the trace. In particular (2) is integral, before any reduction.

## 2. Evaluation at a generator

Put $m=m_p,\ b=n/m$ and choose $mQ=Z$. For $x\in G_J$ restricting to $g^j$ on $J[q]$, $0\le j<19n$, the cocycle
$$
           c(x)=xQ-Q-b\sum_{i=0}^{j-1}g^iP
$$
takes values in $E_d[m]$ by (2); the cocycle identity follows by concatenation and the zero full trace. It represents $\kappa_{d,q}$ because its restriction is the Kummer class of $Z$ and restriction is injective as in R421.

Let $x$ be a lift of the prescribed arithmetic Frobenius. At this prime the reduced Frobenius endomorphism is a Gaussian integer $\pi=\pi_d$ by split CM reduction. Since all $m$-torsion is fixed, $\pi-1\in m\mathbf Z[i]$; here we use the free rank-one Gaussian torsion module. Reduce at a compatible place. Equation (2) gives
$$
 \begin{split}
 19\,\widetilde{c(x)}
 &=\frac{\pi-1}{m}D_{19n,\pi}\widetilde P-19b\widetilde P\\
 &=-\frac{1+\pi+\cdots+\pi^{19n-1}}m\,\widetilde P .                \tag{3}
 \end{split}
$$
Indeed $(\pi-1)D_{19n,\pi}=19n\pi^{19n}-\sum_{i<19n}\pi^i$ and $\pi^{19n}\widetilde P=\widetilde P$. Both divisions in (3) are in the endomorphism ring; no division of a reduced point is involved. The last coefficient is a unit at both places over $p$: the lifting-the-exponent formula applied to $\pi^{19n}-1$ gives valuation $v_p(19n)=a_p$ for the geometric sum. Equivalently expand it around 1. Since the left-hand side is $m$-torsion and $19$ is a unit, good reduction identifies the order of $c(x)$ with the $p$-part of the order of $\widetilde P$.

## 3. All the orders at once

By the central element argument in R421 §3, restriction of each class to $G_L$ is injective on cohomology. Its value there is a homomorphism and its image has exponent $p^{t_{d,p}}$. This image is $G_J$-stable and is exactly $E_d[p^{t_{d,p}}]$. Indeed $E_d[p]$ remains irreducible over $J$: ordinary inertia distinguishes the Gaussian lines and an element of $G_J$ interchanges them since $K\ne J$. For positive $t_{d,p}$, multiplication by $p^{t_{d,p}-1}$ makes the image surject onto $E_d[p]$; now apply Nakayama.

The joint image is the full product. Distinct primes separate by primary decomposition. At a common $p$, inertia at 137 acts by a sign on the first module and trivially on the second, by the quadratic twist descriptions and the good reduction of $E_1$. Such inertia lies in $G_J$ and the two idempotents separate the images since $p$ is odd.

The extension of $L$ cut out by the joint homomorphism is unramified above $q$. Indeed R421 §1 gives $\kappa_1=0$, and Howard's comparison in R421 §2 gives zero inertia evaluation for $\kappa_{d,q}$. Since the inertia of $LJ[q]/L$ at $q$ has index 19 in its Galois group, and the image orders are prime to 19, the two extensions of $L$ are linearly disjoint.

Chebotarev over $J$ now gives uniform counting in the product for the prescribed Frobenius on $LJ[q]$: the kernel of the joint homomorphism on $G_L$ is normal in $G_J$ by equivariance, and the order tests are conjugation invariant. In $E_d[p^t]$ there are $p^{2j}$ elements killed by $p^j$ for $0\le j\le t$. This proves (1) by (3), including the pointwise upper bound.

Finally the auxiliary primes in R421 can be required to satisfy $q\equiv1\bmod19$. In its proof add $\mu_{19}$ to the base field in §3; the inertia products at all study primes fix it, and the base congruences remain compatible by CRT. Thus positive $t_{d,p}$ occurs at a permitted $q$ if and only if the original primary group is finite. Formula (1) proves the claimed single-point criterion. In particular if G1 fails, all these individual reductions at the generator primes have order prime to every designated large $p$. Excluding such uniform avoidance as $q,p$ vary is still required.