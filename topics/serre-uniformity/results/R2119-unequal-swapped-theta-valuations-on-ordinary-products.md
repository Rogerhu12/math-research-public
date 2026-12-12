# Unequal swapped valuations on an ordinary product

Use the notation of the [exact ordinary product test](R2119-an-exact-criterion-for-every-ordinary-product-in-the-marked-threefold.md). Suppose a genuine lifted graph in the setting of the [free-orbit matching](R2119-a-half-power-matching-of-distinct-primes-on-the-free-theta-orbit-at-every-actual-curve.md) has potential good ordinary reduction at $q\nmid 2p$. Use a common primitive Hodge basis at a geometric place above $q$. In the standard dot-product labeling write $S_0$ for the last-two swap and call $(a,a,b),(a,b,a)$, with $a,b\in V=E[2]$ nonzero and distinct, the free marks. This note concerns the case where the reduction is a polarized product. Use the intermediate isogeny $F:(X,Y,Z)\mapsto(X,Y+Z,Y-Z)$, $D=\operatorname{diag}(1,1,-1)$ and the involution $\mathcal J(B)=D\overline B D$ in the source. The assertions about simultaneous vanishing are geometric and the later assertions about unequal valuations use the lift.

**Theorem (proved).** If a free mark vanishes on the product, then $\Delta$ is even and $t$ is odd for the fixed factor in the ordinary test
$$
             d(2p-dL)=|\Delta|t^2.
$$
There is a unique nonzero $N\in V$ killed by the nilradical of $\mathcal O/2\mathcal O$. The free marks vanishing are exactly the following four, in particular stable under $S_0$.

* If $d\equiv1\pmod4$ they are $(N,N,b),(N,b,N)$ for $b\ne0,N$.
* If $d\equiv3\pmod4$ they are $(b,b,N),(b,N,b)$ for $b\ne0,N$.

If a swapped pair has **unequal** valuation, then in the $1+2$ case the prime splits completely in the bitangent field. In the triple case there are positive integers $e,k$ with
$$
              2p=e^2 L+|\Delta|k^2,\qquad e,k\text{ odd},\qquad
              q\mid L/2 .
$$
Here $d=e^2$, $t=ek$. In particular $q<p$ and $(-2p/q)=1$.

## 1. The fixed elliptic plane

Write $R=\mathcal O/2\mathcal O$ and $V=E[2]$. The $R$-action on $V$ is faithful by factorization through multiplication by two, so $V$ is free of rank one over $R$. Explicitly a nonscalar matrix on a two-dimensional binary space has a cyclic vector. The three possible rings are $\mathbf F_4$, $\mathbf F_2\times\mathbf F_2$ and $\mathbf F_2[\epsilon]/\epsilon^2$, with involution the field conjugation, interchange, and identity respectively. These follow by reducing an integral quadratic generator and its trace relation. In each case the adjoint of multiplication by $z$ on $V$ is multiplication by $\overline z$, the reduction of the elliptic adjoint.

Identify $A[2]$ with $V^3$ via the odd isogeny from the intermediate cube. The principal pairing here is the elliptic pairing tensored with the nonsingular matrix $F^{-t}GF^{-1}$ modulo two, invariant under $S_0$. As in the [rational bitangent lemma](R2119-one-rational-bitangent-and-the-full-bitangent-field-on-every-actual-quartic.md), one can change the multiplicity basis over $\mathbf F_2$ to the dot product with $S_0$ still the last-two swap. Indeed a nonsingular symmetric form in dimension three has a nonisotropic characteristic vector and alternating plane complement. This gives the dot product, whose orthogonal group is the six permutations by restriction to that plane. A transposition can be conjugated to the desired one. The image of the binary subcube $E^2[2]\times0$ under $F$ is exactly $V\otimes\operatorname{Fix}(S_0)$ and is therefore unchanged as such by the basis adjustment.

In this basis reduction of the fixed projector is an $R$-linear self-adjoint projection. Its image $P$, a symplectic plane, is free of rank one over $R$. For a local ring this follows from being a direct summand of $R^3$ of binary dimension two. In the split case the two idempotent components are isotropic and perfectly paired by adjointness, so each has binary dimension one. Choose a generator $z=(z_1,z_2,z_3)^t$. The embedding $V\to V^3$ by this column has adjoint $\overline z^{\,t}$. Thus $\sum z_i\overline z_i=1$ by nondegeneracy, since each norm lies in $\mathbf F_2$. Moreover $S_0\overline z$ is also a generator of $P$, since $\mathcal J$ in these coordinates acts on matrices by $S_0\overline B S_0$. Consequently the last two components have the same norm, since every unit in $R$ has norm one. It follows that $z_1$ is a unit.

Hence the plane of any $\mathcal J$-fixed elliptic projector has a generator
$$
                   z=(1,y,\overline y)\in R^3 .
$$
Indeed normalize the unit first coordinate to one, then use $S_0\overline z=z$. The base quadratic form on $V^3$ is $Q_0(x)=\sum_i [x_i\ne0]$ modulo two. A mark $m$ gives $Q_m=Q_0+\langle m,\cdot\rangle$. An even mark vanishes on a product $1+2$ exactly when odd on the elliptic plane. On a triple it vanishes exactly when odd on two of the planes.

For $y=0,1$ the plane is the first axis or the diagonal. No free mark is odd on it. In fact $Q_0$ restricts to the unique odd form in both cases, and the pairing of a free mark with the plane is nonzero, using respectively its first coordinate or its coordinate sum. For $R=\mathbf F_4$, identify $V$ with $R$. Then $Q_0$ is the sum of norms. When $y\notin\mathbf F_2$, the free mark $(a,a,b)$ pairs trivially with the plane only if $(1+\overline y)a+yb=0$, forcing $a=b$. The swapped version gives the same conclusion. For $R=\mathbf F_2\times\mathbf F_2$, use the two idempotents as a basis of $V$. If $y\notin\mathbf F_2$, the plane contains $(v,v,0)$ and $(w,0,w)$ for two nonzero basis labels. The first vector has $Q_{(a,a,b)}=0$, and the second has $Q_{(a,b,a)}=0$. This rules out oddness in both cases.

Now suppose $\Delta$ even. Write $\gamma=\sqrt\Delta/2\in\mathcal O$, $\alpha=|\Delta|/4\bmod 2$. In the dual-number ring $R$ one has $\gamma=\alpha+\epsilon$ with $\epsilon^2=0$, $\epsilon\ne0$. Choose an $R$-basis of $V$, so the label $N$ corresponds to $\epsilon$. The plane parameter is
$$
                    y=(d-1)/2+t\epsilon\pmod2 .                  \tag{2}
$$
To see this, work initially in the original basis of the graph. Equation (1) of the ordinary test shows $L$ even, so $w_2$ is even and $w_1$ odd. Normalize the target of the row by $g^{-1}=g^*/d$ on the two-adic module. In the coordinates immediately after dividing by the two-graph the row becomes
$$
         \big(w_1,(w_2+\beta/d)/2,(w_2-\beta/d)/2\big),
                  \qquad \beta=\pm t\sqrt\Delta .
$$
Modulo two this is $(1,s,s)$, $s=w_2/2+t(\alpha+\epsilon)$. The multiplicity pairing at this stage has matrix
$$
        \begin{pmatrix}1&b&b\\ b&j&1+j\\ b&1+j&j\end{pmatrix},
                   \qquad j=(c+1)/2\pmod2 .
$$
Here $b$ denotes the original off-diagonal parameter of $M$. In the dot-product basis, the old second basis vector has first entry $j+1$ and last two entries summing to one. Indeed its swap is the old third vector, so the last two entries differ, and the norm gives the first entry. Therefore the new row $(1,y,y)$ satisfies $y=s+j+1$. For this row identification the target was normalized by an odd isogeny, which preserves the two-pairing. Finally reduce
$$
          n=d(nc w_1^2-2nb w_1w_2+a w_2^2)+|\Delta|t^2/d
$$
modulo eight. Dividing the resulting congruence by four gives $w_2/2+t\alpha=(1-dc)/2\bmod2$. This proves (2).

For $y=\epsilon$ the plane has basis $(N,0,0),(u,N,N)$ for either unit label $u$. For a free mark the first vector has value one precisely when the repeated label is $N$. In this event the second has value one as well, since $\langle N,u\rangle=\langle b,N\rangle=1$ for the other label $b$. For $y=1+\epsilon$ the basis is $(N,N,N),(u,u+N,u+N)$. The first has value one precisely when the singleton label is $N$. In this event the second also has value one, since the repeated label pairs with the sum $N$ of the first two entries and the singleton pairs with $u+N$. A quadratic refinement on a symplectic plane is odd exactly when it is one on both members of a symplectic basis. This proves the assertion for $1+2$.

## 2. Extra marks on a triple

If all three projectors are $\mathcal J$-fixed, $\Delta$ is odd. Indeed when $\Delta$ is even, $\mathcal J$ on projectors at two is conjugation by $S_0$. This swap cannot fix all three planes, since $\langle x,S_0x\rangle=0$ for every vector, whereas a nonidentity symplectic involution on a binary plane is a transvection and has a vector with pairing one. In the odd case §1 rules out all free marks.

Otherwise let the last two projectors be exchanged by $\mathcal J$, with the first one fixed. Write $m=\deg h=n-dL$ for the first row. The other two binary degree Gram matrices are equal to the same matrix $B$, so
$$
                    2B=M-dww^t,\qquad 4\det B=m.
$$
A nonzero elliptic Hom from $E$ to an isogenous curve identifies its rational Hom space with the CM field. The discriminant of the order generated by the mixed composition of the two binary maps of the second row is $-4\det B=-m$. Thus $m=|\Delta| k^2$, $k>0$. By the ordinary test $t^2=d k^2$, so $d=e^2$, $t=ek$ with $e$ odd. The degrees of both exchanged vertical maps equal $m'=(n-m)/2$, so $m$ is even. Since $g$ has odd degree, the identity $h=-w_2 g$ at two forces $w_2$ even and $h$ zero on all two-torsion. Hence $4\mid m$ and $m'$ is odd.

In fact we can identify the first elliptic factor with $E$ and take $g=[e]$, $h=\pm k\sqrt\Delta$. Since $\gcd(e,m)=1$, the isogeny $h$ is invertible on $e$-torsion. The identity $g^*h=\pm ek\sqrt\Delta$ shows that $g^*$ kills that torsion on its source. It factors through $[e]$ with the residual degree one. This gives the asserted identification.

For odd $\Delta$, we check that the exchanged elliptic planes at two are also coordinate axes. Here $k$ is even. Write $C_2$ for the pullback matrix $f_{(2)}^* f_{(2)}$ of the second elliptic factor. Its upper left block equals
$$
         B+\sigma hJ_2/2,\qquad
         J_2=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
         \qquad \sigma=\pm1 ,
$$
by the determinant-zero condition for this Hermitian block. Its joining column is
$$
         \frac e2(\sigma J_2 v-hw),\qquad v=\operatorname{adj}(M)w .
$$
Indeed $C_2G^{-1} f_{(1)}^*=0$ and $Bv=mw/2$. After passing to the intermediate cube $F$, the integral Hermitian matrix $F^{-t}C_2 F^{-1}$ has imaginary parts of its upper off-diagonal entries equal up to signs to
$$
            h(1\pm ew_1)/4,\qquad ehw_2/4 .
$$
These are integral multiples of $\sqrt\Delta$, since $k,w_2$ are even and $ew_1$ odd. Their reductions are scalar. Subtraction leaves rational algebraic integers, so the entire matrix reduces to scalars. The same holds for the third factor by $\mathcal J$, and for the first by subtraction from the polarization. In the dot-product basis the three projections therefore correspond to three orthogonal norm-one binary multiplicity vectors. The only such frame is the three axes, since the complement of $(1,1,1)$ is alternating. No free mark vanishes.

For even $\Delta$ write the three plane generators as columns of $I+\epsilon T$, reordering the columns and multiplying them by units as needed. In fact reducing the frame modulo $\epsilon$ gives the three axes by the same binary argument. The matrix $T$ is symmetric with zero diagonal by orthogonality and the choice of units. The first plane is fixed, and the swap exchanges the other two, so $T_{12}=T_{13}=t\bmod2$ by (2), since $d=e^2$. The three free-coordinate labels of a mark may be written $X_i+Y_i\epsilon$ with $X_i,Y_i\in\mathbf F_2$. Oddness on plane $i$ requires $X_i=0$ by evaluating on the vector with $N$ in slot $i$ and zeros elsewhere. Thus a free mark odd on two planes must have $N$ as its repeated label, including in slot one. It must be odd on plane one. Conversely an even mark odd on plane one is odd on exactly one other plane by parity. The classification of §1 proves the claim, including exclusion when $t$ is even.

## 3. The normal derivative of a vanishing theta-null

The following first-order fact works in any residue characteristic other than two. At a product of two principally polarized varieties, for a marked theta section odd on both factors whose restrictions have smooth zero at the origin, its theta-null has normal linear term equal, up to the common trivializations, to the tensor of the two gradients. Here the normal cotangent space of the product locus is the tensor of the two spaces of invariant differentials.

One algebraic justification is to use the Kodaira–Spencer identification with the symmetric square of the Hodge bundle on fine moduli with prime-to-residue-characteristic level a power of two. Use a symmetric principal line bundle with the indicated marking and a generator of its pushforward, locally on an étale cover. The differential of its value at zero along the product locus is intrinsic because that value is identically zero there. The mixed vertical Hessian at the origin is also intrinsic because the section and first derivatives at zero vanish there. Both give regular tensors with the same evaluation-line factor, by the mixed part of Kodaira–Spencer. Their identity, up to the Kodaira–Spencer sign convention, can be checked in characteristic zero. On the complex period chart it is the off-diagonal heat equation
$$
       \partial_{\tau_{ij}}\vartheta
              =(2\pi i)^{-1}\partial_{z_i}\partial_{z_j}\vartheta ,
                    \qquad i\ne j ,
$$
since $dz_i dz_j$ maps to $\pm d\tau_{ij}/(2\pi i)$ in the de Rham normalization. Equivalently this normalization follows by pairing the Gauss–Manin derivative of $dz_i=dx_i+\sum_j\tau_{ij}dy_j$ with $dz_j$ using the de Rham trace. A common scalar used to normalize the theta function contributes no derivative term at its zero. The product locus itself, parametrized by the two factors, is smooth over $\mathbf Z[1/2]$ after adjoining the level roots of unity, so the identity of regular tensors holds on all its fibres. This argument uses the actual theta section, prior to taking the common power used in algebraic modular forms.

At a product of an elliptic curve and an indecomposable principally polarized surface, all six vanishing theta-nulls have the same order on a trait leaving the product locus, with at most one exception of higher order. Indeed the six covectors supplied by the formula are projectively distinct. The genus-two theta divisors for the six odd labels are the translates of the smooth curve by its Weierstrass points, and the six tangent directions are the distinct canonical images of those points. The first nonzero normal vector on the trait can be killed by at most one covector. More explicitly, choose generators of the two-dimensional normal ideal on the formal chart, divide their values by the common least power of the uniformizer, and reduce. This yields a nonzero normal vector. The generic threefold is indecomposable, so the normal ideal does not map to zero. When the two valuations of a swapped pair differ, §1 shows that both vanish, so the exceptional mark is unique. The decomposition group preserves the valuations of the marked theta-nulls up to a common scaling, hence fixes this particular free mark. Its stabilizer in the bitangent group is trivial.

## 4. The ordinary triple deformation

At a product of three ordinary elliptic curves choose a generator of each étale $q$-adic Tate module. Write $1+s_{ij}$ for the symmetric Serre–Tate parameters in this basis. For the functoriality, duality and the torus coordinates see Chai–Oort, [Moduli of abelian varieties and p-divisible groups](https://cims.nyu.edu/~tschinke/books/cmi-chai-oort/chai-oort-num.pdf) (Clay Mathematics Proceedings 8, 2009), Theorem 2.19, Lemma 2.22 and Proposition 2.23. Off-diagonal coordinates equal to zero in the additive notation $s_{ij}$ cut out the relevant product deformations, by the lifting criterion for the factor projections. In particular a theta-null odd on the first two planes and even on the third belongs to both ideals $(s_{12},s_{13})$ and $(s_{12},s_{23})$, since it vanishes identically on the corresponding products. Their intersection in the formal power-series ring is $(s_{12},s_{13}s_{23})$. Its coefficient of $s_{12}$ is a unit by §3, since the elliptic even value and the two odd derivatives are nonzero. The same assertion holds after exchanging 2 and 3. Thus if $s_{12}$ and $s_{13}$ have the same finite valuation, the two groups of three theta-nulls have identical valuations. All free zeros belong to these groups by §2. The same argument applies to the powers defining the modular evaluations.

Write $c_0$ for the multiplicative Serre–Tate parameter of the single lifted elliptic curve. Transport the chosen three generators via $\pi$ back to the étale Tate module of $E^3$, writing $x_i\in\mathbf Z_q^3$ for their columns in the basis from $E$. By functoriality of the polarized pairing and the original pullback $G$,
$$
                  1+s_{ij}=c_0^{\,x_i^t G x_j}.
$$
Here we may pass to the completed strict local extension where the chosen good lifts and all labels are defined. On the étale Tate module the endomorphism ring acts by one $q$-adic embedding of the ordinary CM field. Denote $h$ also by its value in that embedding. The first column may be chosen to be $x_1=G^{-1}(ew_1,ew_2,-h)^t$. Since the fixed projection kills the other two columns, we have
$$
             x_1^t G x_j=-2h(x_j)_3,\qquad j=2,3 .                 \tag{3}
$$
Put $z_j=(x_j)_3$. Let $y_2^t$ be row two of the inverse of the matrix of the three columns. Then the second projector on this module is $x_2 y_2^t$. Its adjoint under $G$ with ordinary transpose is $G^{-1}y_2 x_2^t G$, which equals the conjugate projector because the rational CM projector is Hermitian self-adjoint under $G$. Since the third projector is its $D$-conjugate, $x_3$ generates the same rank-one lattice as $DG^{-1}y_2$. Both are primitive as $G$ is invertible at $q$. Thus
$$
              v_q(z_3)=v_q((y_2)_3),\qquad
              z_2(y_2)_3=m'/n .
$$
The last equality is the $(3,3)$ entry of the second projector. In particular
$$
              v_q(z_2)+v_q(z_3)=2v_q(e)+v_q(L/2).
$$
If $q\mid e$ then $h$ is a unit, and the first projection equation forces $e\mid z_j$ for both indices. Thus $q\nmid L/2$ implies equal valuations of the two nonzero exponents in (3). Exponents differing by a $q$-adic unit factor give the same valuation of $c_0$ to that exponent minus one, since a unit power acts by an automorphism of the formal multiplicative group with invertible linear term. These valuations are finite, since their simultaneous vanishing as elements would imply a lifted product by Serre–Tate, contrary to the generic indecomposability. Consequently unequal valuations require $q\mid L/2$. Since $L/2<p$ and $w$ is primitive, $\operatorname{adj}(M)$ is a nonsingular binary form with an isotropic vector modulo $q$, giving $(-2p/q)=1$.
