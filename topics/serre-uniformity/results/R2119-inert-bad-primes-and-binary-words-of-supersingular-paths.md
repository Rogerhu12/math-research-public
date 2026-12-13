# A lower bound for inert bad primes from words of supersingular two-isogenies

Let $p>73$ be $7\bmod 8$, put $K=\mathbf Q(\sqrt{-p})$, $H$ its Hilbert class field, $C=\mathrm{Cl}(K)$ and $k=\overline{\mathbf F}_2$. Fix a prime $\mathfrak p\mid 2$ of $K$ and let $t\in C$ be the class translating a CM lattice by its $\mathfrak p$-isogeny. For $a\in C$, $a\ne1$, write
$$
 \mathcal B_a=\{\chi:C\longrightarrow k^\times:
      \chi(a)\ne1,\ \chi(t)\ne1,\ \mathcal S(\chi)\ne0\},\qquad
 A_a=\langle a\rangle\cap\bigcap_{\chi\in\mathcal B_a}\ker\chi.
$$
Here $\mathcal S$ is the strict group of [the half-line theorem](R2119-a-dyadic-obstruction-from-sums-over-half-the-lines.md). The subgroup $A_a$ depends on $p,a$ alone.

**Theorem (proved).** Let $q$ be an odd prime inert in $K$ with $q\equiv3,5\bmod8$. Suppose that all primes of $H$ above $q$ split in [the full elementary ray quotient](R2119-both-ordinary-branches-force-the-full-elementary-ray-quotient.md) for $a$ of [the common bad-prime theorem](R2119-a-common-elementary-extension-at-all-bad-primes-of-a-dyadic-source.md). Then
$$
                         q\ \ge\ 2|A_a|+1 .                       \tag{1}
$$
In particular for $q=3$ or $5$, the characters in $\mathcal B_a$ restrict faithfully as a family to $\langle a\rangle$, since $|A_a|$ is odd. More generally, writing $s=|\mathcal B_a|$ and $m=\operatorname{ord}(a)/|A_a|$, one has
$$
             m\ge\frac{2\operatorname{ord}(a)}{q-1},\qquad
                 m\le 2^s,\qquad
       s\ge \operatorname{ord}_{\ell^e}(2)\quad(\ell^e\mid m,\ \ell\ {\rm prime}).
$$
The bound $m\le 2^s-1$ holds if $s>0$. By [the strict dihedral class theorem](R2119-dyadic-contacts-force-strict-dihedral-classes-in-a-fixed-tower.md), each of the $s$ directions contributes to the strict class quotient of $H(\sqrt[4]{-p})$.

For a non-CM actual source with good supersingular reduction at two up to twisting and $p$-vertex $x'_a$ of the conductor-two block, (1) applies to every such $q$ which is a true pole or a prime ramified in the two-division sign. It also applies to every such $q\equiv5\bmod8$ with $v_q(j-1728)>0$, by the ordinary Gaussian part of the common bad-prime theorem: inertness gives $(q/p)=-1$, ruling out $q=u^2+p^2v^2$. For example, when $\mathcal B_a$ is empty no such prime below $2\operatorname{ord}(a)+1$ is possible. The result for $3$ recovers the faithful restriction in [the binary-word theorem](R2119-the-binary-word-of-a-cm-path-at-three-forces-strict-characters.md), with $5$ giving a second test of the same strength. No assumption that the strict groups vanish is needed in (1).

## 1. A square character on the supersingular paths

Use the coordinates on $X_0(16)$ and $X_0(8)$ in the theorem at three. The two maps from $X_0(16)$ have coordinates
$$
                       z=u^2,\qquad z'=\frac{2u}{u^2+1}.
$$
The cusps in $u$ are $0,\infty,\pm1,\pm i$, and all coordinates have good reduction at odd primes. There are $2(q-1)$ geometric supersingular points on $X_0(16)$, all defined over $\mathbf F_{q^2}$. Indeed on each supersingular curve there are $24$ cyclic sixteen-subgroups and the projective automorphism action on them is free. An order-four lift cannot act on a cyclic four-subgroup and a projective order-three automorphism has no line modulo two. This includes $q=3$. The count follows from the supersingular mass formula $\sum 1/(|\mathrm{Aut}|/2)=(q-1)/12$. A supersingular model over $\mathbf F_{q^2}$ with Frobenius $[-q]$ has all its cyclic sixteen-subgroups rational.

Let $\kappa$ denote the quadratic character of $\mathbf F_{q^2}^\times$. At every supersingular coordinate $u$ one has
$$
                          \kappa(u^2-1)=\kappa(u^2+1)=-1.         \tag{2}
$$
Here is a proof keeping track of the intermediate curve. The coordinate $z^2$ on $X_0(4)$ obtained by forgetting the last step from $X_0(8)$ is a Legendre parameter up to permutation of $0,1,\infty$. Indeed the midpoint of a cyclic four-isogeny has an ordered pair of distinct two-lines and conversely this pair recovers the four-isogeny. This identifies $X_0(4)$ with $X(2)$, and the squaring formula follows from the two branch cusps of $X_0(8)\to X_0(4)$. Apply this after forgetting the **first** step from $X_0(16)$. The Legendre curve
$$
         E:\ y^2=x(x-1)(x-\lambda),\qquad
           \lambda=1-(z')^2=\left(\frac{u^2-1}{u^2+1}\right)^2
$$
is therefore supersingular. Both $\lambda$ and $1-\lambda$ are squares, and $-1$ is a square over $\mathbf F_{q^2}$. The curve has full rational four-torsion, by the elementary halving criterion for rational two-torsion. Its Frobenius over this field is $[\pm q]$: compared over the algebraic closure with the model of Frobenius $[-q]$ the difference is a geometric automorphism acting as a sign on four-torsion, necessarily that sign. Indeed the difference of the automorphism and the sign has degree at most four and kills all four-torsion. The scalar is $1\bmod4$, hence $5\bmod8$ under the hypothesis on $q$.

Take a point $P$ with $2P=(0,0)$ and $x(P)=(u^2-1)/(u^2+1)$. For a half $Q$ of $P$, Frobenius sends $Q$ to $Q+(0,0)$. Thus $x(P)$ is a square but $x(P)-1$ is a nonsquare. Explicitly with $Q=(r,s)$, the duplication formulas give square roots
$$
             \frac{r^2-\lambda}{2s},\qquad
             \frac{r^2-2r+\lambda}{2s}
$$
of $x(P)$ and $x(P)-1$. Translation by $(0,0)$ sends $(r,s)$ to $(\lambda/r,-\lambda s/r^2)$ and fixes the first root while negating the second. Since $x(P)-1=-2/(u^2+1)$ and $\mathbf F_q^\times$ consists of squares in $\mathbf F_{q^2}^\times$, this proves (2).

## 2. One bit per step

Index the maximal-order CM curves of $K$ by $c\in C$ with a fixed CM type. At $c$ take the marked cyclic $\mathfrak p^4$-isogeny and write $u_c\in H$ for its coordinate. As in the theorem at three, these coordinates form one class group orbit and $u_c-1$ is a $2$-unit. Fix a prime of $H$ above $q$, of residue degree two over $\mathbf Q$ since $q$ is inert in $K$ and its ideal in $K$ is principal. Write $u_j$ for the reduction of $u_{ct^j}$ there, and define $v:C\to\mathbf F_2$ by
$$
                        (-1)^{v(ct^j)}=\kappa(u_j-1).
$$
The overlapping paths give
$$
                 u_{j+1}^2=\frac{2u_j}{u_j^2+1},\qquad
                 u_{j+1}^2+1=\frac{(u_j+1)^2}{u_j^2+1}.
$$
Put $\xi_j=(u_j^2+1)^{(q^2-1)/4}$. By (2) its square is $-1$. It follows that
$$
                   \frac{\xi_{j+1}}{\xi_j}
                        =-\kappa(u_j+1)=\kappa(u_j-1).           \tag{3}
$$
Every periodic word along a $t$-orbit therefore has even sum. Thus $v$ has zero Fourier coefficients at all characters trivial on $t$.

The number of ideal classes giving any one infinite word $(v(ct^j))_{j\ge0}$ is at most $(q-1)/2$. In fact:

* The possible initial supersingular coordinates lie in pairs $\{u,-u\}$. The two signs $\kappa(u-1)$ and $\kappa(-u-1)$ are opposite by (2). Thus a prescribed initial bit leaves $q-1$ possibilities. They form conjugate pairs over $\mathbf F_q$, since (2) excludes $u\in\mathbf F_q$.
* Given one coordinate $u_j$, the two square roots for $u_{j+1}$ are opposite and the next bit distinguishes them by the same argument. Consequently an initial coordinate up to Frobenius and the word determine every coordinate up to one simultaneous Frobenius.
* At most one CM ideal class gives the resulting sequence up to Frobenius. We recall the orientation argument. Equality of all length-four windows after a possible simultaneous Frobenius gives isomorphic infinite paths: on each length-three overlap the isomorphism is unique up to signs, so one can glue along every finite initial segment. The resulting initial-curve identifications agree on the cyclic kernels, since already the first length-four marking has only sign automorphisms. Hence the two CM embeddings in the identified special curve act identically on a common two-adic eigenline, the inverse limit of the $\mathfrak p^n$-kernels. The component of $\mathcal O_K\otimes\mathbf Z_2$ acting there is fixed, because the same $\mathfrak p$ is used. A nonzero difference of endomorphisms is invertible in the rational quaternion algebra, so the embeddings are equal. Transport by the $q$-Frobenius would change the fixed CM differential embedding $\mathcal O_K/q\to\mathbf F_{q^2}$ to its conjugate, which is distinct. Thus there was no such transport. Uniqueness of the CM lift with this unramified action at $q$ now gives the same ideal class. One may see uniqueness by lifting a prime-to-$q$ endomorphism with residue outside $\mathbf F_q$: the quotient deformation has tangent multiplier given up to inversion by its residue squared divided by the norm, different from one.

## 3. The subgroup bound

The full ray splitting hypothesis implies that every nonzero Fourier coefficient of $v$ with $\chi(a)\ne1$ has $\chi\in\mathcal B_a$. Indeed the Kummer characters of $u_c-1$ as $c$ varies are translates, and evaluation at the chosen prime over $q$ is the bit defining $v$. Their character components nontrivial on $t$ factor through the ray modulus $4p$ by the local calculation of the full ray theorem. Applying idempotents before evaluation therefore kills all the directions with $\chi(a)\ne1$, $\chi(t)\ne1$ and $\mathcal S(\chi)=0$. The directions trivial on $t$ are absent by (3).

Every surviving character is trivial on $A_a$. Translation by $A_a$ preserves $v$, and hence preserves its entire word at each class. The word multiplicity bound gives (1). The order and strict-rank assertions follow as at three, since the characters of $\mathcal B_a$ restrict faithfully to the quotient of $\langle a\rangle$ by $A_a$ and occur in complete coefficient-Frobenius orbits.
