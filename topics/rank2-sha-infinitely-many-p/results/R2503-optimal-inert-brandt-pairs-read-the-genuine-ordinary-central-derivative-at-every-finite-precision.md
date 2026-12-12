# R2503 — Optimal inert Brandt pairs read the genuine ordinary central derivative at every finite precision

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-optimal-inert-brandt-pairs-read-the-genuine-ordinary-central-derivative-at-every-finite-precision.md)。以下保留全部证明正文。

# Optimal inert Brandt pairs read the genuine ordinary central derivative at every finite precision

Put $A:y^2=x^3+225$, $P=(-6,3)$, $Q=(6,21)$ and $E_1:y^2=x^3+1$. Let $F$ be the fixed old Galois field of the [integral CM point towers](../notes/2026-12-11-the-original-ordinary-tangent-in-the-fixed-companion-tate-line-of-a-global-system-of-quasi-canonical-points.md), enlarged to contain the fixed twists and $\mu_{120}$. Fix a sufficiently large study prime $r=\alpha\rho$ on the strong split ray, with the original marked place above $\alpha$. Write
$$
        D_r=I_C'(0)/I_V(0)\in\mathbf Z_r,\qquad
        t_r=\log_r|\Sha(A/\mathbf Q)[r^\infty]| ,
$$
with $t_r=\infty$ for an infinite primary. Here $I_C,I_V$ are the genuine ordinary numerator and reference. Choose any precision $n\ge1$ and any auxiliary depth $a\ge n+1$.

For each oriented inert auxiliary $q$ below, $v_r(q+1)=a$, $q\equiv-1\bmod120$, and the actual conductor-$r^{n+1}$ CM orbit is rational over $\mathbf F_{q^2}$. Take the two stabilized finite sums for each $S=C,V$ from [the exterior first-order reading, equation (5)](../notes/2026-12-12-one-exterior-prime-reads-the-genuine-ordinary-central-derivative-to-every-prescribed-precision.md), in $E_1(\mathbf F_{q^2})/[\alpha^n]$. Write $x_{S,0}(q),x_{S,1}(q)$ for their finite-field Kummer coordinates in one fixed global basis of $E_1[\alpha^n]$, reduced at the oriented places. The distinction between points over different finite fields is essential here. Differences always refer to these coordinates in a common torsion line. Write $y(q)$ for the two rational point readings in the same manner for $A$ at precision $r^a$, using the positive Frobenius line.

**Pair theorem.** There are two inert rational primes $q_0,q_1$ such that their two old rows have unit determinant, and in $\mathbf Z/r^n$,
$$
       x_{V,0}(q_1)-x_{V,0}(q_0)\ \text{is a unit},\qquad
       D_r=\frac{x_{C,1}(q_1)-x_{C,1}(q_0)}
                    {x_{V,0}(q_1)-x_{V,0}(q_0)}.                      \tag{1}
$$
At this very pair the actual integer Brandt circle tensor has
$$
                v_r(\operatorname{ord}W_{EE}(q_0,q_1))=(a-t_r)_+.    \tag{2}
$$
The choice uses the kernels of two global translation readings. It needs neither the value of $D_r$ nor a nonvanishing or primitivity assumption on the numerator.

**Three-prime theorem.** There are inert rational primes $q_0,q_1,q_2$ selected using only old rational point data, torsion fields and local Artin elements. All three pairs have unit old determinant and satisfy (2). Write $\Delta^2 x=x(q_2)-2x(q_1)+x(q_0)$. Then
$$
       \Delta^2 x_{C,0}=0,\qquad
       \Delta^2 x_{V,0}\in(\mathbf Z/r^n)^\times,\qquad
       \Delta^2 x_{C,1}=D_r\,\Delta^2 x_{V,0}.                         \tag{3}
$$
The same three primes recover the image of the entire physical quotient $I_C(X)/I_V(X)$ in
$
      R_a=(\mathbf Z/r^a)[X]/\big((1+X)^{r^{a-1}}-1\big)
$
by a single division by a unit. In particular one triple reads the first $r^{a-1}$ Taylor coefficients modulo $r$. One can prescribe $r$ primes indexed by $0\le j<r$, with every pair optimal in (2) and (3) at each three consecutive indices. Either theorem allows any prescribed finite set $\mathcal R$ of study primes, with individual $a_r\ge n_r+1$, on the same pair or triple. For the longer sequence with a simultaneous set, use length at most $\min_{r\in\mathcal R}r$.

## Local calibration killing the two old rows

Let $H=G_{F^{\rm ab}}$. The coefficient for either of the global specialized towers over $F$ is
$$
 W_n=\Psi_\rho(E_1)\big(1-\ell(\vartheta)\epsilon\big),\quad
 \epsilon^2=0,\quad
 \vartheta=\Psi_\alpha(E_1)/\Psi_\rho(E_1),\quad
 \ell(b)=\log(b^{r-1})/\log(1+r).
$$
Restriction to $H$ gives homomorphisms into $(\mathbf Z/r^n)[\epsilon]/\epsilon^2$. All old rational Kummer readings also restrict to homomorphisms. These assertions hold on any subgroup fixing their finite coefficients.

Take $h$ in the local closed commutator at the marked place, constructed in [the common local commutator calculation](../notes/2026-12-12-one-exterior-prime-reads-the-genuine-ordinary-central-derivative-to-every-prescribed-precision.md). It is defined by the residual unramified Tate character and local Artin reciprocity. The $V$ augmentation on $h$ is a unit and its entire $C$ reading equals $\epsilon D_r$ times its $V$ reading. At the conjugate place above $\rho$ every localization of these towers is zero because the underlying points are formal there and $[\alpha]$ is a formal automorphism. In particular their evaluation on $chc$ vanishes, with $c$ complex conjugation.

Choose an element $\sigma$ in inertia at the marked place whose cyclotomic value is a primitive Teichmüller unit of order $r-1$. Ordinary connected inertia acts by the cyclotomic character and the opposite Tate character is unramified. Thus $\sigma$ acts trivially on all of $W_n$ and by that Teichmüller unit on the connected old Tate line. Form
$$
                  h_*=\prod_{i=0}^{r-2}\sigma^i h\sigma^{-i}\in H.     \tag{4}
$$
The two old connected Kummer readings vanish on (4) by the sum of the Teichmüller powers. Their opposite components already vanish on the local commutator: the old points over $F_v=\mathbf Q_r$ have zero opposite primary completion, since multiplication by $\rho$ is a formal automorphism and the special fiber has order prime to $r$. The latter holds on the strong ray by the fixed twist identification and the nonanomalousness of $E_1$. Conjugating (4) by $c$ interchanges the two old coordinates. Thus both old rows vanish also on the reflected sum. On the two new towers, (4) multiplies the original local readings by $r-1$, and its reflection still contributes zero. Denote the resulting reference augmentation by $b$, a unit.

## Affine square readings and a primitive kernel

Choose $s\in G_F$ acting on the two $r$-adic Tate lines of $E_1$ by $1+r^a$ modulo $r^{a+1}$ on both. The ordinary inertia groups at one place of each type in $F$ surject separately onto the indicated principal units while fixing the opposite line. Their product supplies $s$. Put $d=cs$. On the original data up through the coefficient, orbit and torsion precisions being used, $s$ is trivial on the coefficient representations and acts trivially on the orbit. It need not fix the division points. For every $k\in H$, prescribe a rational Frobenius $g=dk$. It acts as $c$ on $F$, as $-1-2r^a\bmod r^{a+1}$ on cyclotomic exponents, and $g^2$ fixes all of the coefficient, orbit and torsion fields used for the readings. In particular the auxiliary depth is exactly $a$. Such prescriptions are made on finite quotients only.

For every old or new coordinate, the actual evaluation on $(dk)^2$ has the form
$$
                         X(d^2)+\mathcal L_X(k),\qquad
              \mathcal L_X(k)=X(k)+X(dkd^{-1}).                       \tag{5}
$$
Indeed $(dk)^2=(dkd^{-1})d^2k$ and the three factors in this expression fix the coefficients. The second term in $\mathcal L_X$ is the reflected reading on $ckc$: conjugation by $s$ does not affect it, since $csc$ also acts trivially on the coefficients. Therefore $\mathcal L_X$ is a homomorphism on $H$. In particular, writing $\mathcal Y$ for its two old coordinates, (4) gives
$$
 \mathcal Y(h_*)=0,\quad
 \mathcal L_{C,0}(h_*)=0,\quad
 \mathcal L_{V,0}(h_*)=b,\quad \mathcal L_{C,1}(h_*)=D_r b.           \tag{6}
$$
Here and below the subscripts indicate which $S$ and which power of $\epsilon$ is used.

The old map $\mathcal Y:H\to(\mathbf Z/r^a)^2$ is onto. Indeed the restrictions of the $\rho$-Kummer classes of the two independent rational points are independent modulo $r$: any residual relation also kills the conjugate $\alpha$ component on $H$, and hence gives a rational relation by inflation-restriction using a nontrivial scalar in the abelian Cartan and the fixed prime-to-$r$ degree of the old extension. Independence of $P,Q$ modulo $r$ holds outside their fixed index. The two orientations have distinct residual Cartan characters. Projecting onto either orientation, followed by Nakayama on the full integral image, gives surjectivity on the sum of the two reflected components. This is the old-row part of [the inert prescription](../notes/2026-12-12-inert-auxiliaries-prescribe-the-original-ordinary-angular-row-and-detect-the-complete-cubic-derivatives.md). In finite-field coordinates the rational reduction may be measured on the square: restriction from $\mathbf F_q$ to $\mathbf F_{q^2}$ multiplies the invariant Frobenius Kummer coordinate by $2$, a unit; the rational invariant line projects isomorphically to the $\alpha$ component. Thus its determinant valuation agrees with the determinant valuation in the actual cyclic groups $A(\mathbf F_q)/r^a$.

For the pair theorem take two elements of $H$ giving the two standard old basis vectors. In the joint abelian image subtract suitable multiples of $h_*$ from each to make both reference augmentations zero. Write $c_1,c_2\in\mathbf Z/r^n$ for their resulting $\mathcal L_{C,1}$. The kernel of $c_1 u_1+c_2 u_2=0\bmod r^n$ contains an integer vector primitive at $r$. If both coefficients vanish use $(1,0)$; otherwise take integer lifts and divide $(-c_2,c_1)$ by their common $r$-power. A lift $k_*$ of that combination to $H$ has primitive old row and both $\mathcal L_{V,0}(k_*)=\mathcal L_{C,1}(k_*)=0$. Choose a first baseline $k_0$ so its actual old row is transverse modulo $r$ to $\mathcal Y(k_*)$. Comparing $dk_0$ and $dk_0 k_*h_*$ in (5) proves (1) and the unit determinant. This argument imposes no condition on the difference of the numerator augmentations in (1).

For the three-prime theorem choose $k_0,k_1$ giving actual old rows $(1,0),(0,1)$. Use the following $H$-elements for $0\le j<r$:
$$
                        k_0^{1-j} k_1^j h_*^{\binom j2}.
$$
Only their images under homomorphisms enter the calculation. Every coordinate on the resulting squares is an affine function of $j$ plus $\binom j2\mathcal L_X(h_*)$. The old rows are exactly $(1-j,j)$, whose pairwise determinants are $j-i$ at indices $i<j$. The second difference is (6) at every three consecutive indices. In this prescription $k_0,k_1$ need only solve the old rational Kummer conditions, and the definition of $h_*$ uses local Artin data alone. This proves (3). In either construction each different pair of independent old rows forces different underlying rational primes: at a single rational prime the rational Kummer row in its cyclic local group has a unique projective direction, independent of the choice of oriented place.

At good inert primes the square of Frobenius on $E_1$ is $[-q]$. Hence the finite-field primary quotients have the claimed precision. Shapiro and finite-field Kummer give exactly the two point-sum coordinates, as in the exterior first-order reading. For the old points apply [the unsquared inert Brandt ideal and its integer tensor](../notes/2026-12-12-the-unsquared-inert-brandt-ideal-and-the-exact-order-of-the-two-logarithm-integer-tensor.md) to each actual pair with determinant valuation zero. This gives (2), including arbitrary depths and infinite primary.

## Full finite group algebra on the same three primes

Let $L=r^{a-1}$, $T_+=(1+r)^{1/(r-1)}-1$, and specialize $1+T=(1+T_+)(1+X)$ in $R_a$. The principal unit $1+T_+$ has $L$th power congruent to one modulo $r^a$. Thus this is a homomorphism from the group ring of the wild conductor-$r^a$ orbit, and the coefficient character becomes $\Psi_\rho(1+X)^{-\ell(\vartheta)}$. In particular the full coefficient is already trivial over $B=F(E_1[r^a])$. For each selected $q$ take the genuine stabilized tame point $Y_{S,a}$ and all its wild translates as in the integral point tower. In the finite-field Kummer coordinate of $E_1(\mathbf F_{q^2})/[\alpha^a]$, considered as the scalar line in $R_a$, form
$
        \mathcal P_S(q)=\sum_{\delta\in\Gamma_{a-1}}
               a_\delta^{-1}(1+X)^{-\ell(a_\delta)}
                  \operatorname{Kum}_{q^2}\big(\overline{\delta Y_{S,a}}\big).
$
Here $a_\delta\in1+r\mathbf Z_r\bmod r^a$ is the principal-unit label and the exponent is taken modulo $L$. The finite Shapiro formula from the exterior first-order reading applies in the whole group algebra, with the written image of the inverse group element. This uses no averaging by $L$.

The reference evaluated on $h_*$ is a unit of $R_a$, since its reduction modulo $(r,X)$ is a unit and the finite group algebra of a cyclic $r$-group over $\mathbf Z/r^a$ is local. The reflected evaluations vanish at the opposite ordinary place. Equation (6) of the integral point tower, before any specialization, gives the full local ratio $I_C(X)/I_V(X)$ on this coefficient module. The average (4) again multiplies both readings by $r-1$ as $\ell(\vartheta(\sigma))=0$. Apply the affine square identity (5) in $R_a$ to the identical three-prime prescription. It gives
$
     \Delta^2\mathcal P_V\in R_a^\times,\qquad
     (\Delta^2\mathcal P_C)(\Delta^2\mathcal P_V)^{-1}
                       =I_C(X)/I_V(X)\quad\text{in }R_a .
$
Both sides use the common local normalization of the integral point towers. Modulo $r$ the relation is $X^L=0$. More generally the natural substitution into $(\mathbf Z/r^n)[X]/X^{k+1}$ is valid whenever $n+\lfloor\log_r k\rfloor\le a-1$ for $k\ge1$. Indeed $k<L$ and $v_r\binom{L}{j}=a-1-v_r(j)$ for $1\le j\le k$, by writing $\binom{L}{j}=(L/j)\binom{L-1}{j-1}$ and reducing the second factor modulo $r$. In that quotient the $j$th point-sum weight is $a_\delta^{-1}\binom{-\ell(a_\delta)}j$. Thus the triple selected independently of the angular readings handles all such integral jets at once.

## Simultaneous rational inert primes and their sizes

For a finite $\mathcal R$ take $B=F(E_1[r^{a_r}]:r\in\mathcal R)$, Galois over $\mathbf Q$ and abelian over $F$. It contains the required orbit and coefficient fields. Choose $s$ simultaneously by multiplying local principal-inertia elements as above; inertia at one study prime acts trivially on the other Tate modules. Each local $h_{*,r}$ contributes zero to the readings at other study primes by unramifiedness. The image of $H$ under all the finite old and new translation homomorphisms is a subgroup of a product of finite abelian groups of mutually coprime orders indexed by $r$. Its separate prime-primary projections split as a direct product. Hence all the choices of $k_j$ in the pair theorem or in the three-prime theorem can be made independently at each $r$ in a common element of $H$. For (3) use the product of the $h_{*,r}$.

For clarity, a quotient by the anti-invariant part of a ray group gives an effective inert Chebotarev bound for both constructions. Over $B$ use the maximal ray extension $D$ of modulus $\prod_{r\in\mathcal R}r^{a_r+1}\mathcal O_B$ with Galois group $G$ of order supported on $\mathcal R$. The modulus is Galois invariant. This extension contains all the actual translation fields and their conjugates over $B$: they are abelian, of exponent dividing $r^{a_r}$ for the $r$ readings, unramified away from the study primes, and locally every $1+r^{a_r+1}\mathcal O_{B_v}$ is an $r^{a_r}$th power at $v\mid r$. The latter follows by taking logarithms and exponentiating after division by $r^{a_r}$. The old rational point translations are unramified elsewhere by good reduction over $F$. The extension also contains $B(\mu_{r^{a_r+1}})$ by the cyclotomic character and its conductor bound.

Let $B^+=B^{\langle c\rangle}$. Split the odd group $G=G^+\oplus G^-$ according to the action of $c$, and let $D^+=D^{G^-}$. Over $B^+$ the extension $D^+$ is abelian with group $G^+\times\langle c\rangle$. Any lift of a prescribed $c\bar u$ in this quotient to $\operatorname{Gal}(D/B^+)$ has square $(1+c)u$ in $G$, independent of the discarded component. Thus specifying the image of each $dk_j$ in this abelian quotient prescribes its entire square on $D$. Choose a prime of $B^+$ of absolute degree one in its Artin class, and orient a place of $D$ over it. Its rational prime is inert in $K$ and satisfies all the square prescriptions. In particular the three-prime construction requires no evaluations of the angular sums to specify the ray classes.

Each of the auxiliary rational primes can be taken to satisfy
$$
       \log q\ll_F [B:F]\sum_{r\in\mathcal R}(a_r+1)\log r,\qquad
       [B:F]\le\prod_{r\in\mathcal R}\varphi(r^{a_r})^2.               \tag{7}
$$
Indeed $B=B^+K$ and every place of $B^+$ above any study $r$ splits in $B$, since $r$ splits in $K$. At these places the character conductor bound from the displayed modulus descends unchanged. At the remaining places the odd characters of $D^+/B^+$ are unramified: inertia injects into the quadratic quotient since $D/B$ is unramified there. The quadratic characters have conductor bounded by the fixed discriminant of $K$ extended to $B^+$. Further, $\log\operatorname{rd}(B)\ll_F\sum_r(a_r+1)\log r$ by conductor-discriminant over $F$: the two ordinary Tate characters modulo $r^{a_r}$ have inertia conductor at most $a_r+1$ and are unramified away from $r$. The degree bound in (7) also absorbs $\log[B^+:\mathbf Q]$. Apply [Thorner and Zaman, (1.3) and Theorem 1.1](https://arxiv.org/pdf/1604.01750) to the abelian extension $D^+/B^+$; (1.3) expressly requires norm a rational prime. To avoid the finitely many old bad rational primes under the degree-one ideals, one may replace $B$ in the ray construction by $B(\mu_L)$ for a fixed prime $L\equiv1\bmod120$ larger than every old bad prime plus one. This changes the degree by a bounded factor in (7); $s$ fixes this extra field by unramifiedness, and $H$ fixes it by abelianity over $F$. At a candidate rational prime different from $L$ the restriction to $\mu_L$ forces $q\equiv-1\bmod L$, even if the underlying prime ramifies elsewhere in the base. At $L$ the unramified $\mu_{120}$ marking excludes it instead. Study primes are excluded by splitting of $B/B^+$ there. Thus the chosen degree-one ideals give good rational Frobenius elements of the asserted sizes.

A nonzero right-hand side in (1) or (3) at any precision gives the ordinary simple zero criterion and finiteness of the full usual primary. Independently the orders in (2), as $a$ increases, detect its exact finite length or its infinitude. These comparisons place the two tests on the same auxiliary primes at no determinant cost. Nonzero derivative digits or nonzero Brandt orders for infinitely many different study primes still require an arithmetic lower bound.