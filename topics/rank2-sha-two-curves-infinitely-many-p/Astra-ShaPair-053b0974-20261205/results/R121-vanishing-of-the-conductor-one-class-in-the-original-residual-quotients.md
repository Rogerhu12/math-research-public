# Vanishing of the conductor-one CM class in the two normalized residual quotients

Let $K=\mathbf Q(i)$. Fix the original signed $137\times1$ Hamilton vector, its old torus character $\eta$, and the auxiliary division prime $\ell$ and Jacobian $A$ of the normalized single-quotient theorem. For a sufficiently large **split** study prime $p$ use either coefficient embedding $\mathbf Z[i]\to\mathbf F_p$. For $\nu=\pm1$ write $q_\nu$ for the residual quotient and use the actual $\eta$-weighted old trace. After twisting, its coefficient module over $K$ is
$$
 W=W_1\oplus W_-,\qquad
 W_1=\rho,\quad W_-=\bar\rho\tau_{137},\quad
 W_+=W_-^\vee(1)=\rho\tau_{137}.
 \tag{1}
$$
Here and below the characters are reduced modulo $p$. The bar on $\rho$ means the opposite CM character. The two characters $W_\pm$ are the opposite idempotents of $E_{137}[p]$. The original $\eta$ is quadratic, $\eta/\eta^c=\tau_{137}$, and the norm character of the good-prime Hecke operator is $\chi_{137}$. Write $P_0$ for the **full** conductor-one $\eta$-weighted trace of the marked CM divisor, with the componentwise degree correction of the original component-group formula. Equivalently it is a rational point on the quadratic twist $A^\eta/K$, with the fixed prime-to-$p$ coefficient denominators. Define $z_0=q_{\nu,*}\kappa(P_0)$, with the twist understood. We prove
$$
 D=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_{137}/\mathbf Q)\ \geq 3
 \quad\Longrightarrow\quad z_0=0 .
 \tag{2}
$$
This applies to each $\nu$ and uses the usual Selmer conditions. Infinite usual $p$-primary Tate–Shafarevich group implies the hypothesis since $E_{137}(\mathbf Q)$ has rank at least two. The assertion concerns the conductor-one point in this residual quotient.

**Local conditions on the mother.** Its singular row at $\ell$ is the original conductor-one torus period. This is zero: in the original definite comparison its squared absolute value has the central factor $L(E_{137},1)=0$. The statement at conductor one also follows by applying the definite toric period formula directly to the full old test with trivial auxiliary character; local factors do not remove the zero. Use both $W_\ell$ and Frobenius in the normalized quotient construction. Its distinguished submodule $V_\nu$ has $\mathrm{Fr}_\ell$-lines $\nu,-\nu$, where $\xi_\nu\ne0$ is the period projection of the first line. The second line has zero period projection: on the entire $W_\ell=\nu$ period part Frobenius acts by $\nu$. It is therefore toric. For a local point with torus lift, over the unramified quadratic field on the stated central block, the Weil pairings of its Kummer cocycle with that toric line vanish, by isotropy of the torus. The whole local Kummer class consequently takes values in the annihilator of this line in $V_\nu^\vee(1)$; its singular coefficient there is the valuation already computed by the graph formula. One may first take the fixed unramified splitting field for the determinant marking and descend, since the extra central diamond order is fixed and prime to $p$. The $\eta$-twist and the finite old trace preserve this calculation. Thus $\operatorname{loc}_\ell z_0$ is unramified.

At every other good place away from $p$ use unramifiedness of Kummer classes at good reduction. At each of the finitely many old bad places $w\nmid p$, $H^1(K_w,E_d[p])=0$ for all sufficiently large $p$, $d=1,137$. Indeed both local Kummer and its local Tate dual have zero size in the residual vector-space sense, by finiteness of the component and reduction groups and unique $p$-divisibility on the formal neighbourhood. At $w\mid p$ the source has good reduction and the fixed twist is unramified. The projection to each elliptic idempotent extends on finite flat $p$-torsion, by Raynaud's uniqueness of prolongation for $e<p-1$ (also apply it to the generic graph of the homomorphism). Finite flat cohomology maps to the usual local Kummer condition on the good elliptic curve, by the flat Kummer sequence and Lang's theorem for its connected special fibre. The same statements hold after unramified extensions. The original $E_1/K$ has rank zero and finite Tate–Shafarevich group (over $\mathbf Q$ by its nonzero central value and the rank-zero theorem, and the $-1$ twist has the same equation). It follows that $z_{0,1}=0$ for large $p$ and
$$
 z=z_{0,-}\in\operatorname{Sel}(K,W_-).
 \tag{3}
$$
In fact the full localization of $z$ at $\ell$ is zero: the local coefficient line described above has nonzero projection on both summands of (1), since rational $\ell$-Frobenius exchanges the inducing CM lines before the $K$-twist. This stronger local fact is unnecessary in the following global pairing.

**A split conductor and its exact descent.** Choose a rational $s$ split in $K$, outside the old and bad places, such that
$$
 \chi_{137}(s)=-1,\qquad
 \mathrm{Fr}_s|_{E_{137}[p]}=1 .
 \tag{4}
$$
Then $s\equiv1\bmod p$ and $\mathrm{Fr}_s|_{E_1[p]}=-1$. Further conditions on $s$ are imposed below. Write $v,\bar v$ for the two primes, and set $A_v=\eta(v)^{-1}$ and $B_v=\eta(\bar v)^{-1}=-A_v$. The two horizontal CM translates act by $A_v,B_v$ on the old trace; $A_vB_v=\chi_{137}(s)$ and $A_v^2=1$. At $\bar v$ the scalars are interchanged. Write $L=T_s-A_v-B_v$ with $T_s$ the covariant geometric quotient correspondence. Its residual action on $W$ is zero. Indeed at $v$ the two eigenvalues of the twisted module $W$ are $-1,1$ by (1),(4), so also the untwisted trace is zero, and $A_v+B_v=0$. Changing to the transposed good eigenvalue multiplies this zero by $\chi_{137}(s)$.

Keep the old marking sufficiently fine that no noncentral Gaussian unit fixes it. The $s+1$ cyclic quotient lines of the split ordinary parent consist of the two horizontal ones and a regular $\mathbf F_s^\times$-orbit of the other $s-1$ lines. Locally the two lattices on the apartment are the horizontal neighbours, and the graphs of nonzero slopes form the indicated regular orbit under the ratio of the two torus units. The global relative CM ray group has this same kernel: pass from the marked maximal-order stabilizer to the conductor-$s$ stabilizer at this place, leaving the old idele level fixed. The former old global Gaussian units have trivial projective image. Pushing back to the original test restores its original fixed unit trace and both lifts. No $s$-dependent multiplicity is divided out.

Write $s-1=nd$, where $n$ is its $p$-part. In the full CM Galois orbit first sum over the entire prime-to-$p$ part with weight pulled back from the old $\eta$. Use the same fixed normalization of the old trace as for $P_0$, and use an **unnormalized** sum on the extra kernel of order $d$. Since the ray groups are abelian with old group of fixed order prime to $p$, this defines a point $P_s$ of the twisted Jacobian over the cyclic $p$-extension $L_s/K$, with $\Gamma=\operatorname{Gal}(L_s/K)$ of order $n$. It is ramified only at the two primes over $s$ and is totally ramified at each. No section of the map of full ray groups is involved. The geometric neighbour relation, with the fixed degree correction carried through, gives
$$
 N_\Gamma P_s=L P_0.
 \tag{5}
$$
In the special fibre at $v$ choose the horizontal quotient by the connected subgroup as Frobenius. The off-apartment subgroups are all étale in reduction: as graphs over the étale factor their connected entries reduce to the identity. The quotient and prime-to-$s$ marking then agree with the other horizontal quotient. Thus
$$
 \overline{P_s}= d B_v\,\overline{P_0}\ \text{at } v,
 \qquad \overline{P_s}=d A_v\,\overline{P_0}\ \text{at } \bar v .
 \tag{6}
$$
This uses the same cyclic quotient moduli convention as (5). Switching the two primes switches which horizontal quotient is called connected.

Fix a generator $\sigma$ of $\Gamma$ and put $\mathcal D=\sum_{i=0}^{n-1}i\sigma^i$, so $(\sigma-1)\mathcal D=n-N_\Gamma$. We record a cocycle for the derived class $z_s\in H^1(K,W)$ to keep the absence of division of a residual Hecke operator explicit. Work on the twisted variety, choose $pu=P_0$, $pu_s=P_s$, a lift $\tilde\sigma$, and write $\tilde{\mathcal D}$ for the same polynomial. For $g|_{L_s}=\sigma^k$, $0\le k<n$, put
$$
 z_s(g)=q_\nu\left((g-1)\tilde{\mathcal D}u_s-
       \sum_{j=0}^{k-1}\tilde\sigma^j(nu_s-Lu)\right).
 \tag{7}
$$
The argument lies in $p$-torsion by (5). Modulo the kernel of $q_\nu$, $nu_s-Lu$ has its translates well-defined by elements of $\Gamma$: ambiguity in a lift gives $n$ times $p$-torsion and $L$ applied to $p$-torsion, both killed after projection. One full turn sums to zero modulo that kernel, since $n(\sum_i\tilde\sigma^iu_s-Lu)$ is $n$ times $p$-torsion and the other terms are $L$ of $p$-torsion. This proves the cocycle law. Changing the division lifts or the lift of $\sigma$ changes (7) by a coboundary modulo the kernel. Over $L_s$ the class is precisely the projected Kummer class of $\mathcal D P_s$.

**The finite–singular calculation on the actual two places.** Take a local tame inertia lift mapping to $\sigma$ at $v$, and choose division lifts with $\bar u_s=dB_v\bar u$, possible because reduction is an isomorphism on prime-to-$s$ torsion. The first term in (7) has zero reduction on inertia. The untwisted geometric Frobenius is $A_v F'$ where $F'$ is arithmetic residue Frobenius on the **twisted** good fibre. The covariant Eichler–Shimura correspondence there is $T_s=A_v F'+s\chi_{137}(s)A_v^{-1}F'^{-1}$. The central diamond in this identity acts by its actual old character: one may work on the associated fixed central projective summand throughout and take all division lifts in that summand. Thus (5)–(7) give the following identity on the reduced torsion:
$$
 z_s(\sigma)_v
 =q_\nu\big((T_s-A_v-sB_v)\bar u\big)
 = A_v\,q_\nu\big((1-s(B_v/A_v)F'^{-1})(F'-1)\bar u\big).
 \tag{8}
$$
The last factor represents the usual finite Kummer value of $z_0$ at Frobenius. On $W_-$, $F'=1$ and its coefficient is $2A_v$ modulo $p$. On $W_1$, $F'=-1$, the coefficient is zero modulo $p$. This is also the complete vanishing of $H^1(K_v,W_1)$ since $s\equiv1\bmod p$. At $\bar v$ the corresponding coefficient using an inertia lift mapping to the **same** $\sigma$ is $2B_v$. The images in $\Gamma$ of the same generator of the rational residue units at $v,\bar v$ are inverses, by the split-torus ratio. This accounts for their opposite local reciprocity signs if common rational unit generators are used. No coefficient from an untwisted Frobenius value has been passed off as a twisted finite Kummer value.

At any good place away from $s,\ell$ the restriction of $z_s$ to the unramified extension $L_s$ is usual, by (7) and the good-reduction local arguments above. The local condition descends across such an extension, even when its degree is divisible by $p$. Indeed the norm onto the good elliptic curve's points is onto for a finite unramified local extension. It is onto on the connected reduction by Lang's theorem, and onto on successive formal quotients by the surjectivity of the residue-field trace, followed by completeness. By local duality, restriction is injective on the quotient by the usual Kummer condition (corestriction on its local dual is the norm). This applies to each CM idempotent and at the study places too. The finitely many old bad local cohomologies vanish as above. We leave the local condition at $\ell$ unrestricted for $z_s$.

**Choice of a dual class and a single Frobenius.** Each of $\operatorname{Sel}(K,W_\pm)$ has dimension $D$. Indeed restriction decomposes the usual group over $K$ into its two rational quadratic-character parts, giving two copies of the rational group (the $-1$ twist has the same equation). Complex conjugation exchanges the two CM idempotents, which therefore have equal dimension. Localizing $\operatorname{Sel}(K,W_+)$ at the unique prime above $\ell$ costs at most one dimension, since its finite unramified line has dimension one. Suppose $z\ne0$. From $D\ge3$ choose $w\in\operatorname{Sel}(K,W_+)$ with $\operatorname{loc}_\ell w=0$ and $w^c,z$ independent on $W_-$. Then $w,z^c$ are independent on $W_+$.

For completeness all four evaluations refer to **one** prime over a rational $s$. Adjoin the fixed old ray field and the two elliptic $p$-torsion fields to $K$, obtaining a Galois field $F$ of degree prime to $p$ for sufficiently large split $p$. Enlarge by its conjugates once if necessary. Over the fixed old field the image on $E_1[p]$ contains the full split Cartan: at the two primes over $p$, ordinary connected inertia independently gives each $\mathbf F_p^\times$ factor, the complementary line being unramified. The fixed old fields are unramified at these large $p$. Choose an old automorphism with $\tau_{137}=-1$ and adjust its elliptic image to $-I$ on $E_1[p]$ using this Cartan. It acts identically on $E_{137}[p]$ and has cyclotomic determinant one. Its lifts will give (4); no splitting at the old $137$ character was demanded.

Restriction to $G_F$ on either residual character's $H^1$ is injective, by inflation–restriction for the group of order prime to $p$. The four restricted classes are homomorphisms. On the $W_-$ coordinates $(z,w^c)$ their joint image has dimension two, because a proper image is killed by a nontrivial linear relation. The same holds for $(w,z^c)$ on $W_+$. These two distinct $\mathbf F_p^\times$-character parts split under the Cartan, so the joint four-coordinate image is full. The finite Galois extension cut out by these kernels, and if necessary its normal closure over $\mathbf Q$, allows the chosen old Frobenius lift to be multiplied by an element realizing any four prescribed increments. Choose a lift with $z,w$ nonzero and $z^c,w^c$ zero. The action on the coefficient lines at this lift is trivial by (4), so these unramified evaluations have no cocycle-representative ambiguity. Chebotarev gives degree-one places of $K$ with this property; equivalently choose a place above the split rational $s$ representing the chosen element in its conjugacy class. At that place $z(\mathrm{Fr}_v),w(\mathrm{Fr}_v)$ are nonzero. At its conjugate the two values vanish, because they are the conjugates of the two specified zero evaluations. This uses complex conjugation on the same joint Galois element.

Pair the $W_-$ projection of $z_s$ with $w$ using the Cartier duality $W_-\otimes W_+\to\mu_p$. At the places away from $s,\ell$ their usual conditions are orthogonal. At $\ell$ the second class vanishes. At $\bar v$ it also vanishes. At $v$ a finite nonzero value pairs perfectly with the singular quotient; by (8) the other value there is $2A_v z(\mathrm{Fr}_v)\ne0$. This contradicts global reciprocity, proving (2).

The proof pairs the two distinct CM axes in the true elliptic duality. It does not pair the single $\Pi$ copy with itself. In particular it has not identified the mixed generalized-Jacobian response of the fixed points $P,2iP'$ at an effective prime where $\mathrm{Fr}_Q=-1$ on $E_{137}[p]$.

**Sources.** The original old character, toric period and two angular lifts are those of the $137\times1$ theorem; the marked divisor and geometric-quotient convention are those of the auxiliary component-group and single-quotient theorems. For uniqueness of the integral finite flat models used above see Raynaud, *Schémas en groupes de type $(p,\ldots,p)$*, Corollaire 3.3.6, [published article](https://doi.org/10.24033/bsmf.1779).