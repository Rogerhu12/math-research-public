# Opposite inertia on the two rational bitangent contacts with and without two-gluing

**Theorem (proved).** Let $E/\mathbf Q$ be non-CM, $p>37$ exceptional, $K$ the actual Cartan sign field. Take any $q>3$ ramified in $K$ (so $q\ne p$). Use either of these rational genus-three constructions.

* The **unglued** families in [R1885, (3)](R1885-common-rational-threefold-class-number-quartics-and-unique-bitangent.md), $p\not\equiv7\bmod8$, with just the graph at $p$.
* The **glued** family for every $p$ in [the exact spectrum, (2)–(3)](R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph.md), with the graph at $2p$.

Suppose the geometric special fibre of the corresponding principally polarized threefold after potential good reduction at $q$ is indecomposable. Then the unique rational bitangent of its rational plane quartic has two distinct contacts. Their quadratic étale algebra over $\mathbf Q$ is **unramified at $q$ in the unglued case and ramified at $q$ in the glued case**. In particular the glued contact algebra is a field whenever there is one such $q$.

There are four inertia-invariant bitangents at $q$. In the unglued case only the rational one has its contacts individually fixed by inertia. In the glued case only the translate of the rational theta characteristic by $(0,T,T)$ has its contacts individually fixed. Here $T$ is the unique nonzero binary point fixed by the quartic inertia on $E[2]$, and the coordinates in the glued case are the actual product coordinates **after the two-quotient**, specified below, followed by the odd isogeny on two-torsion.

## 1. The special curve and the four stable pairs

By the outside inertia description at $q$, $E$ has potential good reduction of invariant $1728$. Indeed projective Tate inertia cannot give the ramified sign. An outside element on inertia has determinant one and square $-1$, and hence must act by an automorphism $i$ of order four on the elliptic special fibre $E_0$ since $q>3$. Inertia acts through this cyclic order-four group. The trace-zero Cartan map on $E[p]$ anticommutes with $i$. Consequently on $E_0^3$ the inertia generator acts as
$$
                         U=\operatorname{diag}(i,i,-i),
$$
preserving the graphs and their polarizations. The extra sign on the third factor is the Cartan twist. An arithmetic Torelli twist can replace $U$ by $-U$ on the Jacobian.

After finite extension the curve has good reduction. Indeed stable reduction and good reduction of its Jacobian give a compact-type curve. Its Jacobian is the polarized product over the positive-genus components, so indecomposability gives one such component, and stability excludes any rational trees attached to it. The induced curve automorphism on the special fibre has square acting by $-1$ on the Jacobian, hence its square is the hyperelliptic involution. This follows also from the canonical map: an automorphism acting by $-1$ on differentials cannot exist for a nonhyperelliptic curve, and in the hyperelliptic case it is the nontrivial deck transformation.

On the base of the hyperelliptic map the order-four automorphism is an involution. Its two fixed points must be branch points, since the square of a permutation of an unramified two-point fibre could not interchange the two points. Thus in suitable geometric coordinates the curve and action are
$$
      y^2=x(x^2-a)(x^2-b)(x^2-c),\qquad
      (x,y)\longmapsto(-x,\pm i y)
$$
where here $i$ in the coordinate formula is a primitive fourth root. Each odd theta characteristic is a unique pair of distinct Weierstrass points. Indeed the 28 such pairs square to the canonical class, are distinct with a single section since none is a hyperelliptic fibre, and exhaust the odd characteristics. The specialization of the geometric theta torsor is bijective with parity preserved in this smooth family in odd residue characteristic, and the contact divisors specialize to these pairs by uniqueness. Thus all contacts in a given pair are distinct even after specialization, and inertia acts on each stable pair exactly as on its specializations. The stable pairs consist of the fixed pair over $0,\infty$ and the three interchanged pairs over the roots of the three quadratics.

## 2. Distinguishing the fixed pair by fibre actions

Translate the theta divisor to the Jacobian using the rational odd characteristic $\kappa_0$, so the origin represents this characteristic. Denote the line bundle by $\mathcal L$. Rigidify the isomorphism $U^*\mathcal L\simeq\mathcal L$ to be the identity over zero. For a fixed two-torsion point $z$ let $h(z)$ be its scalar over $z$. It has order dividing four. For $U^2=-1$ the normalized scalar is $h(z)^2$. By the Riemann–Mumford quadratic refinement this scalar is $+1$ exactly when $\kappa_0+z$ is odd. Equivalently it is the parity of its theta multiplicity relative to that at zero. We use the theta correspondence as in [the bitangent field theorem](R2119-one-rational-bitangent-and-the-full-bitangent-field-on-every-actual-quartic.md).

Among the four stable odd translates the scalar of the fixed pair is the **unique** exceptional sign, and the other three signs are equal. To see this, the theta section is an eigenvector under the normalized action. At any of the four points the theta divisor is smooth. Its conormal line is spanned by the canonical differential vanishing on the corresponding degree-two divisor, by the differential of the Abel map on the symmetric square (the dual is restriction of differentials to the divisor). These differentials are $x\,dx/y$ at the fixed pair and $(x^2-d)\,dx/y$ for $d=a,b,c$ at the other pairs. The eigenvalues on the two types of lines are opposite. Differentiating the theta section at its zero shows that the product of the conormal eigenvalue with $h(z)$ is the same for all four points. This proves the assertion. Taking the inverse automorphism or multiplying it by $-1$ does not affect this distinction.

## 3. Computing on the product

Use the elliptic product before quotienting by the odd graph and after any two-gluing. The pullback of $\mathcal L$ is the symmetric bundle attached to the integral polarization matrix $H$ as follows. Write $H[v]$ as an integral linear combination of squares of integral linear forms $l(v)$. Use the same tensor combination of the pullbacks $l^*\mathcal O_{E_0}(0)$, allowing negative powers.

Here is why this choice has no unknown translation. It can first be made in characteristic zero. The matrix of its homomorphism to the dual is $H$ by additivity. Its symmetric line bundle class is invariant under a Galois element acting by a three-cycle on the binary points and trivially on the Cartan sign. Such an element exists by squaring a lift of the three-cycle, as in R1885. The true pullback is invariant under the same action since $\kappa_0$ is rational, and a possible Torelli sign acts trivially on symmetric classes. Two such symmetric classes differ by a point of the dual two-torsion, on which this element has no nonzero fixed point. This proves equality. The equality specializes after good reduction. The odd-degree isogeny is an isomorphism on two-torsion, intertwines $U$, and preserves the rigidified scalars at the corresponding points by pullback.

Choose the primitive fourth root $i$ equal to the eigenvalue of the elliptic order-four automorphism on local parameters at zero. On $\mathcal O_{E_0}(0)$ the normalized scalar for $i$ at the nonzero fixed point $T$ is $i$: its unique section has a simple zero at zero, hence eigenvalue $i$, and it is nonzero at $T$. For $-i$ the value is $-i$. For inversion the normalized scalar at **any** nonzero two-torsion point is $-1$. These rules and tensor multiplication suffice.

## 4. Unglued products

Here $H=P\oplus p$ as in R1885. The eight fixed points have coordinates $(v_1T,v_2T,tT)$ for $v\in\mathbf F_2^2$, $t\in\mathbf F_2$. The scalar is
$$
                             i^{P[v]-pt}.                           \tag{1}
$$
The exponent is well-defined modulo four since the integer squares of the binary inputs are well-defined modulo four.

For $p\equiv1\bmod4$, $P$ has odd determinant $p$ and cannot be even, since an even binary matrix of odd determinant has determinant $3\bmod4$. Its nonsingular nonalternating reduction is equivalent to the identity. Each of the two odd vector classes has $P[v]\equiv3\bmod4$. Indeed lift to a primitive vector of odd value $m$ prime to $p$, choosing one coordinate $1$ and varying the other by multiples of two to avoid the radical modulo $p$. The determinant gives $(-p/m)=1$ by completing the vector to a basis. The negative genus in R1885 gives $(m/p)=-1$, so quadratic reciprocity gives $m\equiv3\bmod4$. The remaining nonzero binary vector is the sum of the two mutually orthogonal odd vectors modulo two, hence has value $2\bmod4$. In (1) the real signs occur at $t=P[v]\bmod2$, and all except the origin give $-1$.

For $p\equiv3\bmod8$, $P$ is even, with determinant $p$. Writing $P[v]=2(ax^2+bxy+cy^2)$, one has $b^2-4ac=-p\equiv5\bmod8$. Thus $a,b,c$ are odd and every nonzero vector gives $2\bmod4$. Again the four real signs are $+1$ at zero and $-1$ at all three others. By §2 the rational bitangent gives the fixed pair in both cases.

## 5. Glued products

Use $M=\bigl(\begin{smallmatrix}a&2pb\\2pb&2pc\end{smallmatrix}\bigr)$, $ac-2pb^2=1$, $c$ a nonsquare modulo $p$ as in the exact spectrum. The third coefficient is $2p$. After identifying the twist geometrically, the two-quotient is the product in the basis
$$
                    e_1,\quad(e_2+e_3)/2,\quad(e_2-e_3)/2
$$
of the enlarged multiplicity lattice. In these coordinates $U$ sends $(X,Y,Z)$ to $(iX,iZ,iY)$, and the matrix has form
$$
 H[X,Y,Z]=aX^2+p(Y^2+Z^2)+\frac{p(c-1)}2(Y+Z)^2
             +pb\big((X+Y+Z)^2-X^2-(Y+Z)^2\big).
$$
The eight fixed points are $(xT,y,iy)$, $x\in\mathbf F_2$, $y\in E_0[2]$. Write $y+iy=tT$. On the swapped pair of elliptic bundles for $Y,Z$ the scalar is the normalized inversion scalar at $y$: composing the two maps around the cycle gives inversion on a single elliptic bundle. The power $p$ is odd. All other forms in the displayed expression transform by $i$. We obtain
$$
 h(xT,y,iy)=(-1)^{[y\ne0]}\,
               i^{ax+p(c-1)t/2-2pbxt}.                             \tag{2}
$$
For $y=0,T$ the real signs occur at $x=0$ and are $+1,-1$ respectively. For the other two values of $y$, $t=1$ and a real sign requires $x=(c-1)/2\bmod2$.

In fact both other real signs are $+1$. To check this, $(-2p/c)=1$ from $ac-2pb^2=1$ and $(c/p)=-1$. Quadratic reciprocity gives $c\equiv5,7\bmod8$ if $p\equiv1\bmod4$, and $c\equiv3,5\bmod8$ if $p\equiv3\bmod4$. Also $a-2pb\equiv c\bmod4$ by the same determinant identity. For $c\equiv5\bmod8$ one has $x=0$ and exponent $2\bmod4$ in (2). For $c\equiv7$ or $3\bmod8$ one has $x=1$ and $c+p(c-1)/2\equiv2\bmod4$ in the respective allowed cases. This proves the two positive signs. Thus the exceptional sign is at $(0,T,T)$, and the rational characteristic at zero corresponds to an interchanged pair. This proves the inertia assertions.
