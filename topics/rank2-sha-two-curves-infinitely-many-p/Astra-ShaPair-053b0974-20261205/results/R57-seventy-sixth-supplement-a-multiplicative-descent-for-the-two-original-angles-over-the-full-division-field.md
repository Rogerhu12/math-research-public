# A multiplicative descent for the two original angles over the full division field

Let $E=E_d$ for $d=137,219$, $K=\mathbf Q(i)$, and let $p>3$ be a sufficiently large inert study prime. Put $m=p^a$, $F=K(E[m])$, and choose an $\mathcal O_K/m$-basis $\eta$ of $E[m]$. Fix two good distinct inert auxiliary primes $s,\ell$ with $m\mid s+1,\ell+1$, away from the old modulus and $p$. Use the complete native positive Robert function $g$ from R57.12 with $g(O)=1$, and the native auxiliary torsion labels $P_x,Q_y$. For $q=s,\ell$, the projective angular logarithm $j_q$ takes values in $\mathbf Z/m$. Take the lifts $0,\ldots,m-1$ throughout. Denote the order-$m$ ring-class field at $q$ by $K_q$, and set $H=F K_s K_\ell$. The local inertia of $K_q/K$ at $q$ is the entire group, whereas $F/K$ is unramified at $s,\ell$. Thus $\operatorname{Gal}(H/F)=\langle\sigma\rangle\times\langle\tau\rangle$, both factors of order $m$. Orient these generators so that $\sigma$ increases the $s$-label of torsion by one and $\tau$ increases the $\ell$-label by one. Both auxiliary primes split completely in $F/K$, since their arithmetic Frobenius on $E[m]$ is $[-q]=1$. Each also splits in the other ring-class field, since its prime ideal has rational generator.

## A class in the multiplicative group of $F$

Write $N_g=1+\cdots+g^{m-1}$, $D_g=\sum_{j=0}^{m-1}jg^j$; let group ring operators on a multiplicative group be exponents. Form
$$
 y(\eta)=\prod_{\substack{j_s(x)=0\\j_\ell(y)=0}}g(\eta+P_x+Q_y)
 \quad\text{and}\quad W(\eta)=y(\eta)^{D_\sigma D_\tau}.
$$
The product is over nonzero points in each indicated fiber, including the scalar repetitions. CM reciprocity modulo the scalar subgroups shows that each cell product belongs to $H^\times$. The old character enters in $g$, and multiplication of either auxiliary label by a Gaussian unit has trivial angular label. All elementary evaluations are global algebraic units. Indeed after passage to potential good reduction, the native old support has nonzero dyadic and odd primitive components. It avoids $O$ even at a place dividing one of those orders. At any finite place a translate $\eta+P_x+Q_y$ retains at least two components of pairwise coprime orders prime to the old conductor, with at least one of them prime to the residue characteristic. It therefore also avoids the old support. On the good elliptic model the normalization $g(O)=1$ removes the possible vertical factor. This proves the unit assertion before descent.

For every auxiliary inert $q$, the old marked divisor is preserved by $[-q]$. Pairing $V$ and $-V$ at $O$ and using $g(-Z)=g(Z)^{-1}$ fixes the constant in
$$
 \prod_{V\in E[q]}g(Z+V)=g([-q]Z).
$$
Consequently $y^{N_\sigma}=y^{N_\tau}=1$ exactly: in the first norm, the product over nonzero $s$-torsion at each $\eta+Q_y$ is $g([-s](\eta+Q_y))/g(\eta+Q_y)$; now $[-s]\eta=\eta$, and $[-s]$ permutes the entire zero-angle $\ell$-fiber. The other norm is the same calculation at $\ell$.

The two assignments $b_\sigma=y^{D_\tau}$, $b_\tau=y^{D_\sigma}$ extend to a multiplicative 1-cocycle of $\operatorname{Gal}(H/F)$ with values in $H^\times$. The two cyclic norms are one, and $b_\sigma^{\tau-1}=b_\tau^{\sigma-1}=y^m$ by $(g-1)D_g=m-N_g$. Choose $B\in H^\times$ with $gB/B=b_g$. Hilbert 90 gives such a $B$. The class
$$
  \mathcal U_{s,\ell}(\eta)=W(\eta)/B^m
      \quad\text{in }F^\times/F^{\times m}                             \tag{1}
$$
is well-defined: the displayed element is fixed and different choices of $B$ differ by a factor in $F^\times$. The specified cocycle matters here, since $F$ already contains $\mu_m$. Away from $s,\ell$ its valuation is a multiple of $m$, as $H/F$ is unramified there and $W$ is a unit.

Choose a place of $F$ at $s$ and identify its residue field with $\mathbf F_{s^2}$. For a uniformizer $\beta_s$ of the totally ramified local $K_s$ put $\zeta_s=\overline{\sigma\beta_s/\beta_s}$. It generates $\mu_m$ and is independent of the uniformizer. The analogous choice at $\ell$ uses $\tau$. Set
$$
 G_\ell(Z)=\prod_{y\ne0}g(Z+Q_y)^{j_\ell(y)},\qquad
 I_{s|\ell}(\eta)=\operatorname{ind}_{\zeta_s}
           \left(\overline{G_\ell(\eta)}^{(s^2-1)/m}\right)
        \ \in\mathbf Z/m .                                             \tag{2}
$$
The residue is defined over $\mathbf F_{s^2}$: its Frobenius on the prime-to-$s$ torsion is $[-s]$, fixing $\eta$ and preserving the projective $\ell$-labels. At the chosen place every $P_x$ specializes to $O$, since $E$ is supersingular at $s$. The first cell therefore specializes to the zero-angle $\ell$-product to the power $(s^2-1)/m=\#\ker j_s$. It follows that $\bar b_\sigma=\overline{G_\ell(\eta)}^{(s^2-1)/m}$. On the other hand, $\overline{\sigma B/B}=\zeta_s^{v_H(B)}$, with the normalized local valuation. Since the ramification degree is $m$ and $W$ is a unit, one gets
$$
       v_s(\mathcal U_{s,\ell}(\eta))=-I_{s|\ell}(\eta)\bmod m.         \tag{3}
$$
Both identities hold at every conjugate place and with $s,\ell$ interchanged.

## An identity for each actual rational point

Use the physical operator
$$
 G_{s,\ell}(Z)=\prod_{x,y}g(Z+P_x+Q_y)^{j_s(x)j_\ell(y)},\qquad
 H_{s,\ell}(O)=\left.(d\log G_{s,\ell}/\omega_d)\right|_O .
$$
For $P\in E(K)$ put $z(P)=\log_d(P)/p$ at $K_p$, using $(p+1)P$ and division of the logarithm by $p+1$ when necessary. At $q=s,\ell$ let $P_q\in E[m]$ denote the lift, under the chosen unramified reduction identification, of $[(q+1)/m]\bar P$; indeed the full group over $\mathbf F_{q^2}$ is killed by $q+1$. Write $\Delta=(\mathcal O_K/m)^\times$. The local Lubin--Tate inertia at $p$ is the entire $\Delta$, so $F/K$ has exactly one prime over $p$ and $\Delta$ is also its full global Galois group. The two remaining sums are in $\mathcal O_K/m$, and act by complex multiplication:
$$
 \begin{split}
 [(-1)^a(p+1)z(P)H_{s,\ell}(O)]\eta
 &=-\left[\sum_{\delta\in\Delta}\delta^{-1}I_{s|\ell}(\delta\eta)\right]P_s\\
 &\phantom{={}}-\left[\sum_{\delta\in\Delta}\delta^{-1}I_{\ell|s}(\delta\eta)\right]P_\ell .
 \end{split}                                                          \tag{4}
$$
All terms are at precision $m$. In (4) the left-hand coefficient uses $W/m\simeq\mathcal O_K/m$ for the unramified quadratic ring $W=\mathcal O_{K_p}$. At a fixed pair of primes this uses the literal physical double log derivative before division by its old Euler and normalization factors. The native original arithmetic reading is related to this derivative by R57.12(5); the old factors must be retained on passing to the primitive angular section.

To prove (4), fix one primitive $m$-th root of unity in $F$. The Hilbert invariant uses this same global identification $\mu_m^{\otimes 2}\simeq\mu_m$ at every place. The rational point $P$ has an ordinary Kummer class in $H^1(F,E[m])$ for the usual Selmer conditions, also when the original signed genus class is zero or the usual primary group is infinite. Pairing with $t$ and then cupping with (1) is taken in global Galois cohomology. No usual local condition is required on the multiplicative class (1) at $s,\ell$. For $t\in E[m](F)$ use the Kummer class $w_t(P)\in F^\times/F^{\times m}$ sending $\gamma$ to $e_m(t,\gamma X-X)$ for $[m]X=P$. Use arithmetic Artin and the global Hilbert product of $w_t(P)$ with (1). The auxiliary ring-class fields split at the rational ideal $(p)$, so (1) at the unique $p$-place is exactly $G_{s,\ell}(\eta)$ modulo $m$-powers. The inert Weil-unit calculation by the Lubin--Tate reciprocity law gives its local symbol as the pairing of $t$ with the left side of (4). At any finite place away from $p$ the elliptic Kummer class of $P$ is unramified. This follows at good places from étaleness of $[m]$; at the fixed bad places one can pass to a bounded prime-to-$p$ extension giving good reduction and use restriction on inertia followed by corestriction. Hence all places outside $p,s,\ell$ have trivial local symbol by (1). At $q=s,\ell$, arithmetic Frobenius acts on the special fiber by $[-q]$, giving $\mathrm{Fr}_{q^2}X-X=-P_q$. Combining (3) with this last minus sign gives a plus sign in the two local products.

For precision on the conjugates, label all the primes above $q$ by embeddings $\iota_q\circ\delta$ from the fixed embedding $\iota_q$. The reduction of the globally fixed $\mu_m$-coordinate at the new embedding changes by $\det\delta$. By the Weil pairing $e_m(\delta t,P_q)^{(\det\delta)^{-1}}=e_m(t,\delta^{-1}P_q)$. Meanwhile (3) at this embedding reads $I_{q|q'}(\delta\eta)$; the chosen ring-class tame generator, hence its residual $\zeta_q$, is unaffected as the ring-class extension of $q$ and $F$ are linearly disjoint with the former totally ramified. The global product is therefore the pairing of $t$ with the left side plus the two sums on the right taken with positive sign. The perfect Weil pairing proves (4). No projector divided by the order of $\Delta$ is involved, including for $a>1$.

In particular one may take a fixed non-torsion $P\in E_d(\mathbf Q)$, independently of $s,\ell$. Its $p$-adic logarithm is nonzero since the formal logarithm is injective on $pW$ and the reduction group is finite of prime-to-$p$ order. Thus the fixed multiplier $z(P)$ loses exactly its finite valuation at this $p$, even when the isogenies defining the original signed genus point are unavailable. R57.15 implies finiteness of the usual primary group if its primitive double coefficient is nonzero at some finite precision. To apply it via (4), the indicated sum of weighted tame residues must be nonzero after accounting for the stated old factors and the multiplier $z(P)$. Individual nonzero residues at a particular conjugate of $q$ do not suffice.

## Split study primes on the angle ray of the study uniformizer

Now let $p$ split in $K$. Fix a study place $\mathfrak p$, its Gaussian Frobenius $\pi=\psi_d(\mathfrak p)$ with $v_{\mathfrak p}\pi=1$, and $\alpha=\bar\pi=p/\pi$ at that embedding. Impose the two ray conditions $j_s(\pi)=j_\ell(\pi)=0\bmod m$ of the ordinary connected-division calculation. Rational integers have zero projective angle, so $j_s(\bar\pi)=j_\ell(\bar\pi)=0$ as well. Both ring-class fields then split at each study place. Define (1)--(3) using the full global field $F=K(E[m])$ as before, and write the primitive CM torsion basis as $\eta=\eta_\pi+\eta_{\bar\pi}$ with both coordinates primitive. Those three formulas hold verbatim. At the two study places the two Lubin--Tate inertia groups act independently on the connected axes and trivially on the étale axes. Thus the full Galois group is $\Delta=(\mathcal O_K/m)^\times$, and $F_\pi=K(E[\pi^a])$ has a unique prime over $\mathfrak p$. Denote projection to $E[\pi^a]$ by $e_\pi$. One has the exact true-division identity in $E[\pi^a]$
$$
 \begin{split}
 [\alpha^{-1}(\alpha-1)(p-\alpha)z_{\mathfrak p}(P)
                    H_{s,\ell}(O)]\eta_\pi
   &=-\left[\sum_{\delta\in\Delta}\delta^{-1}I_{s|\ell}(\delta\eta)\right]e_\pi P_s\\
   &\phantom{={}}-\left[\sum_{\delta\in\Delta}\delta^{-1}I_{\ell|s}(\delta\eta)\right]e_\pi P_\ell .
 \end{split}                                                          \tag{5}
$$
Here $z_{\mathfrak p}(P)=\log_d(P)/p$ in the native Néron coordinate over $K_{\mathfrak p}=\mathbf Q_p$. All factors outside $z_{\mathfrak p}(P)H_{s,\ell}(O)$ on the left are units. Indeed $\alpha\equiv1\bmod p$ would imply $p\mid\#E_d(\mathbf F_p)$, impossible for sufficiently large split primes by the Hasse bound and full rational two-torsion. Both sides use the native original curve.

There is a lossless global norm behind (5). The product over the full primitive $\bar\pi^a$ shell is taken before using the ordinary local explicit reciprocity. Indeed the auxiliary class-field data are linearly disjoint from $F$, by the same ramification argument used before (1). On $F K_s K_\ell/F_\pi K_s K_\ell$ the entire group $(\mathbf Z/m)^\times$ therefore rotates $\eta_{\bar\pi}$ through the primitive generators and preserves all auxiliary cells. For each cell function $Y(Z)$, its two auxiliary labels being fixed angular fibers, one has
$$
              \prod_{V\in E[\bar\pi]}Y(Z+V)=Y([\bar\pi]Z).
$$
For the underlying $g$, $[\bar\pi]=[\psi_d(\bar{\mathfrak p})]$ preserves the old divisor by CM reciprocity; evaluation at $O$ fixes the constant by oddness of the order of $E[\bar\pi]$ and $g(-V)=1/g(V)$. Multiplication by $\bar\pi$ preserves each of the two auxiliary angular fibers. This proves the cell identity as rational functions. Iterating it for the whole kernel of $[\bar\pi]^a$ and dividing out the kernel of $[\bar\pi]^{a-1}$ gives the primitive shell norm, equally for $W=G_{s,\ell}(\eta)$. In particular, at the unique $\mathfrak p$-place of $F_\pi$,
$$
 \operatorname{N}_{F/F_\pi}\mathcal U_{s,\ell}(\eta)
    =\big[G_{s,\ell}([\bar\pi]^a\eta_\pi)/
                 G_{s,\ell}([\bar\pi]^{a-1}\eta_\pi)\big]
     \quad\text{modulo }m\text{-th powers}.                             \tag{6}
$$
To check (6) in the indicated completion, first norm the identity $W=B^m\mathcal U$ over $F K_sK_\ell/F_\pi K_sK_\ell$. The two auxiliary fields split at $\mathfrak p$, so subsequent restriction to the chosen completion incurs no residual ambiguity. This makes the product in (6) the norm over all the primes above this place, including all local unramified degrees.

Choose $t$ in $E[\bar\pi^a](F)$. At $\bar{\mathfrak p}$ the elliptic Kummer of $P$ has only the connected $\bar\pi$-component: the reduction group is prime to $p$, and $[\pi]$ is a unit on the formal group there. Thus the Weil character is trivial at every prime above $\bar{\mathfrak p}$, as the $\bar\pi$-axis pairs trivially with itself. At $\mathfrak p$ only the $\pi$-displacement matters. This displacement character with values in $E[\pi^a]$ is defined over $F_\pi$: $P$ is already $K$-rational and the values are $F_\pi$-rational. Compatibility of Artin with the norm identifies the total of the $\mathfrak p$-symbols over $F$ with its pairing with $t$ on the norm (6). To see that no choice of a prime of $F$ over $F_\pi$ changes the pairing, a conjugating element of $\operatorname{Gal}(F/F_\pi)$ acts trivially on the $\pi$-displacement and by the same scalar on $t$ and on $\mu_m$. These latter scalars cancel in the fixed global Hilbert coordinate.

On $\pi^a$-division, with the actual $[m]$-division convention, the ordinary explicit reciprocity computation gives displacement $[\alpha^{-a}(p-\alpha)z_{\mathfrak p}(P)H_{s,\ell}(O)]\eta_\pi$ for $G_{s,\ell}(\eta_\pi)$. With generator $[\bar\pi]^j\eta_\pi$ this is multiplied by $\alpha^j$. Applying it to the numerator and denominator of (6) leaves $\alpha^{a-1}(\alpha-1)$ times that displacement. The previously computed tame factors and the same $\det\delta$ conversion apply to every $\delta\in\Delta$. Perfect duality of the two opposite CM axes proves (5). In particular there is no factor $\varphi(m)$ from summing the étale conjugates. Simply restricting $G_{s,\ell}(\eta_\pi)$ to the full division field in place of its true primitive shell would introduce such a factor.


## Exact scope and registered inputs

The local reciprocity calculations in (4) and (5) are those proved in R57.73 and R57.74, with the same actual Robert function, invariant differential, arithmetic Artin convention and native torsion markings. Formula (1) is a genuine multiplicative Hilbert--90 descent, and (3) computes its singular valuations. The point $P$ can be fixed independently of the original derived genus class. Its nonzero elliptic logarithm only removes that particular multiplier at a finite loss of precision.

Neither equation proves a nonzero value of its two weighted sums. In particular a nonzero scalar residue before summing over the complete $\Delta$, or an unweighted reference unit, cannot be substituted for the sums in (4) or (5). To meet the first topic goal one must still prove an original primitive two-angle coefficient nonzero at some finite precision for unbounded study primes; the second goal further requires a fixed original curve and the stipulated cofinite-prime statement.

Registered source for the original signed positive function and its physical two-angle reading: R57.12. The original full-primary consequence at a nonzero primitive angle is R57.15. The exact local formulas are [R57.73](R57-seventy-third-supplement-the-marked-weil-unit-and-the-two-original-robert-angles-at-every-inert-depth.md) and [R57.74](R57-seventy-fourth-supplement-the-ordinary-connected-division-reading-on-the-angle-ray-of-the-study-uniformizer.md).
