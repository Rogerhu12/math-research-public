# Centered ideal character sums in quartic CM fields with an imaginary quadratic subfield

Let $k$ be an imaginary quadratic field and let $L/k$ be quadratic with $L$ a quartic CM field. A fixed finite set of primes, including those ramified in $L/k$, may have bounded conductor exponents. At every other prime, allow a squarefree **ideal** conductor; it need not be extended from $k$ and its local characters need not have the same order. Write $Q=N_{L/\mathbf Q}\mathfrak f$ for the actual primitive conductor of a finite-order nonprincipal Hecke character $\xi$ of $L$. For every smooth compactly supported $h$ on $(0,\infty)$ and $\epsilon>0$, effectively,
$$
 \sum_{\mathfrak a}\xi(\mathfrak a)h(N\mathfrak a/X)
       \ll_{k,L,h,\epsilon} X^{1-\eta(\epsilon)}
       \qquad(X\ge Q^{1/4+\epsilon},\quad X\ge2).                \tag{1}
$$
The bound remains valid for arbitrary orders of the tame local characters. The constants include the fixed bound on the exceptional conductor part. For fixed $k$, the field dependence is effectively uniform in an upper bound for $N_{k/\mathbf Q}\mathfrak d_{L/k}$. An enumeration giving this dependence is specified below. For a conductor supported at both primes or at just one prime of $L$ over a split prime of $k$, (1) uses the norm of the conductor that occurs.

For $L=\mathbf Q(\zeta_{12})$ both $k=\mathbf Q(i)$ and $k=\mathbf Q(\sqrt{-3})$ work. Ordinary class number one of this quartic field also follows from the Minkowski bound $(4/\pi)^2\,4!\sqrt{144}/4^4<2$. The analogous degree-two statement over $\mathbf Q$, with rational shifts and Gaussian or Eisenstein variables, is the [centered quadratic-field proof and its Gaussian contact application](R2119-centered-gaussian-character-sums-and-the-full-external-contact-radical.md). The examples in (1) concern genuine finite-order characters of ideals. A function assigning roots of unity independently at different Frobenius places would not meet this hypothesis.

## Ideal classes, units and a centered weight

Choose one integral ideal $\mathfrak b$ representing the inverse of each ordinary ideal class. Write $n_{\mathfrak b}=N\mathfrak b$. An integral ideal of the associated class is $(z)\mathfrak b^{-1}$ for $0\ne z\in\mathfrak b$, uniquely up to units. With $\sigma_1,\sigma_2$ the two complex embeddings up to conjugation, the log ratio $t(z)=\log|\sigma_1 z/\sigma_2 z|$ on units has image a nonzero one-dimensional lattice $\lambda\mathbf Z$. Choose $f\in C_c^\infty(\mathbf R)$ with $\sum_{j\in\mathbf Z}f(t+j\lambda)=1$; for example smooth and normalize a bump positive on an interval of length $\lambda$. Dividing by the number of roots of unity, the integral-ideal weight is represented by
$$
 w_X(z)=h\!\left(\frac{|\sigma_1z\sigma_2z|^2}{X n_{\mathfrak b}}\right)f(t(z)).
$$
It is the dilation by $(X n_{\mathfrak b})^{1/4}$ of a fixed smooth compactly supported weight on $\mathbf R^4$, supported away from both coordinate hyperplanes. Both complex absolute values there are comparable, with field-dependent constants.

The ideal $\mathfrak b$ can be fixed independently of $\mathfrak f$, even when they meet. Choose $v\in\mathfrak b$ that generates $\mathfrak b$ locally at every prime of $\mathfrak f$, by the Chinese remainder theorem on $\mathfrak b$. The finite free rank-one module $\mathfrak b/\mathfrak f\mathfrak b$ is identified with $\mathcal O_L/\mathfrak f$ by $z\mapsto z/v$ locally. On integral ideals in this class the character equals
$$
 \xi\big((v)\mathfrak b^{-1}\big)\ \xi_{\mathfrak f}(z/v),
$$
with a consistent convention for the primitive multiplicative residue character $\xi_{\mathfrak f}$, extended by zero on nonunits. The point $v$ is used only in the finite module. Its Archimedean height plays no role. All estimates below sum over finitely many fixed $\mathfrak b$.

We record two lattice facts with effective field constants. Each fractional ideal $\mathfrak d$ has a basis matrix in the Minkowski embedding whose singular values are all comparable to $(N\mathfrak d)^{1/4}$. Indeed take a fixed basis of an ideal in the same class, multiply it by a generator of their quotient, and balance the two absolute values of this generator by a unit. The dual lattice has the reciprocal bounds. Hence in an expanding fixed smooth region of four-dimensional radius $R$, a lattice of that shape has its volume main term and an error $O_L((1+R/(N\mathfrak d)^{1/4})^3)$. One can prove this by covering the boundary with fundamental parallelotopes. For the corresponding two-dimensional ideal lattices of $k$, a disk of squared radius $B$ contains $O_k(1+B/N\mathfrak e)$ points in any given coset modulo the integral ideal $\mathfrak e$.

For $\mathfrak f\ne1$, the complete additive twists of the primitive residue character vanish on nonprimitive additive frequencies and have size $\sqrt Q$ on primitive ones. To see this, multiply by units congruent to one modulo the conductor of a nonprimitive additive character, and use finite Parseval for the orbit of the primitive additive frequencies. The additive character module of this finite ideal quotient is free of rank one over the quotient ring, as is seen at each prime power. Poisson summation for residue classes in $\mathfrak b$ now bounds the weighted sum in that class by $O_{L,h}(\sqrt Q)$: the transform contributes $O_{L,h}(X/Q)$ times a rapidly decreasing sum over the nonzero dual frequencies, of total weight $O_{L,h}(Q/X)$ by the dual lattice bound. If $\mathfrak f=1$ and the class character is nonprincipal, the zero modes have equal volume independent of $\mathfrak b$, times their character values. They cancel upon summing over classes and the remaining modes decay rapidly. These observations handle bounded $Q$ and the completion range.

## Denominators in four dimensions, shifts in two

Fix $0<\kappa<\min(\epsilon/4,1/16)$ and an integer $r$ sufficiently large in terms of $\epsilon$. Completion suffices if $X\ge Q^{1/2+\kappa/2}$. Otherwise set
$$
               A=Q^{1/2+\kappa}/X,\qquad B=Q^{1/(2r)} .
$$
Choose denominators $a\in\mathfrak b$ from a fixed dilated region where both $|\sigma_j a|\asymp_L(A n_{\mathfrak b})^{1/4}$, requiring $a/v$ to be a unit at the conductor. There are $\gg_{L,\tau} A Q^{-\tau}$ such denominators for every fixed $\tau>0$ and sufficiently large $Q$. Inclusion-exclusion has main term $\asymp_L A\prod_{\mathfrak l\mid\mathfrak f}(1-1/N\mathfrak l)$ and error $O_L((1+A^{3/4})Q^{o(1)})$ by the lattice estimate. Here $A\ge Q^{\kappa/2}$. Use as shifts the $b\in\mathcal O_k$ in a disk of squared radius $B$, so there are $\asymp_k B$ shifts and every embedding in $L$ has $|\sigma_j b|\le\sqrt B$. All $ab$ lie in $\mathfrak b$. The cost of averaging a translation of the character argument by $ab$ is
$$
                  O_{L,h}\big(X(AB^2/X)^{1/4}\big),
$$
using the gradient of the scaled smooth weight and its enlarged support. Since $X\ge Q^{1/4+\epsilon}$, taking $\kappa+1/r<2\epsilon$ makes this a power saving.

The residue $u=z/a$ is defined locally at the conductor. Let $\nu(u)$ count the contributing pairs in the support region. Then
$$
                  \sum\nu\ll_L XA,\qquad
                  \sum\nu^2\ll_{L,h,\tau} XA Q^\tau.
$$
Indeed a collision gives $z_1a_2-z_2a_1\in\mathfrak f\mathfrak b^2$. Its absolute norm is at most $C_{L,h}XA n_{\mathfrak b}^2<Qn_{\mathfrak b}^2$ for large $Q$, so the difference is zero. The common nonzero product $z_1a_2$ is in a region containing $O_{L,h}(XA)$ lattice points of $\mathfrak b^2$. Each ideal factorization of its principal ideal has only $O_{L,h}(1)$ choices of the generator $z_1$ in the fixed ratio band, since units have discrete log ratios and finite torsion. The number of ideal divisors of a fixed nonzero ideal is $O_{L,\tau}((N\mathfrak a)^\tau)$, for instance by bounding it by a fixed power of the rational divisor function of its norm. This proves the collision bound without unique factorization of elements.

Write $\mathcal B$ for the disk of shifts. As in the quadratic proof, the complete moment is
$$
 \sum_{u\bmod\mathfrak f}\left|\sum_{b\in\mathcal B}\xi_{\mathfrak f}(u+b)\right|^{2r}
     \ll_{k,L,r,\tau}Q^\tau(Q B^r+\sqrt Q B^{2r}).              \tag{2}
$$
Tuples with no singleton as elements of $k$ give $O_r(QB^r)$. Otherwise fix a singleton $b_i$. At a prime $\mathfrak l$ of $k$ under the varying conductor, call it bad if $b_i\equiv b_j\bmod\mathfrak l$ for some $j\ne i$. Else, at each conductor prime $\mathfrak L$ above $\mathfrak l$, the local product is a multiplicative character of a polynomial with a root of multiplicity $1$ or $m_{\mathfrak L}-1$ at $-b_i$, where $m_{\mathfrak L}>1$ is its exact order. It is not an $m_{\mathfrak L}$-th power and has at most $2r$ distinct roots. The finite-field multiplicative Weil bound is $O_r(\sqrt{N\mathfrak L})$ independently of $m_{\mathfrak L}$. On bad primes the additional cost of using the trivial bound is at most
$$
                \prod_{\mathfrak L\mid\mathfrak l,\
                             \mathfrak L\mid\mathfrak f}
                         (N\mathfrak L)^{1/2}
                     \le N\mathfrak l
$$
by $[L:k]=2$ and squarefreeness outside the bounded part. The latter part costs a fixed factor. Multiplying local constants costs $Q^{o(1)}$.

For any squarefree ideal $\mathfrak d$ in $k$ composed of bad primes, assign each prime to a collision partner $j$. The product $\mathfrak d_j$ assigned to a partner divides the nonzero $(b_i-b_j)$, so $N\mathfrak d_j\le4B$. For fixed $b_i$ the disk-coset bound gives $O_k(B/N\mathfrak d_j)$ choices for $b_j$. Thus the number of tuples is $\ll_{k,r}(2r)^{\omega(\mathfrak d)}B^{2r}/N\mathfrak d$. Summing over the divisors of the product of conductor primes contracted to $k$ costs $Q^{o(1)}$ after multiplication by $N\mathfrak d$. This proves (2), including conductor ideals with partial support over $k$.

After $\xi_{\mathfrak f}((z+ab)/v)=\xi_{\mathfrak f}(a/v)\xi_{\mathfrak f}(u+b)$, Hölder with the first and second collision moments and (2), divided by the numbers of denominators and shifts, gives
$$
             \ll_{k,L,r,h,\tau} X Q^\tau
                    \left(\frac{\sqrt Q}{XA}\right)^{1/(2r)}
                = O_{k,L,r,h,\tau}(XQ^{\tau-\kappa/(2r)}).
$$
Choose $\tau<\kappa/(4r)$ and restore the translation error. Together with completion this proves (1).

## Tracking the base-field dependence

This proof has an effective uniform interpretation even when the CM field ranges over a bounded relative discriminant. Put $H=|\operatorname{disc}k|^2N_{k/\mathbf Q}\mathfrak d_{L/k}=|\operatorname{disc}L|$. Every such $L$ is the compositum $kF$ with its real quadratic subfield $F$. The tower discriminant formula for $L/F$ gives $|\operatorname{disc}F|^2\le H$. One may therefore enumerate the positive fundamental discriminants at most $\sqrt H$, take these composita, and maximize the constants over them. A fully effective list of the geometry entering this maximization consists of integral bases and their inverses under the complex embeddings, Minkowski ordinary class representatives, and a real quadratic unit larger than one in each $F$ (found by continued fractions). It is enough to use the ratio-period of that real unit in the construction of $f$ and divide by the finite unit index in place of using the fundamental CM period. The full index is computable by enumerating algebraic integers of norm one with both absolute values in the bounded ratio band of that real unit. Class representatives and bases are computable by Minkowski's bound and ideal arithmetic; alternatively one can allow the full finite list of integral ideals up to that bound when taking the maximum. These data give explicit comparison constants for the scaled primal and dual lattice estimates, the derivatives of the chosen unit weight, and the threshold $C_{L,h}XA<Q$. Taking the maximum gives a computable function of $k,H,h,\epsilon$ and the bounded exceptional conductor part. No field-uniform polynomial growth in $H$ is needed for (1).

For multiplicative applications, an ideal divisibility condition in the sum over ideals changes $X$ to $X/N\mathfrak d$ and gives the scalar $\xi(\mathfrak d)$. If a field-valued collection of local phases is known to come from a finite Hecke character, then any product and quotient of these characters has primitive conductor obtained by cancelling the local factors first. Equation (1) applies to that resulting conductor, including cases of partial support, and its constants are independent of the order of the remaining local phases. A concrete example is the two products $\beta_i\beta_j$ and $\beta_i\beta_j^{-1}$ of genuine cubic characters. At any tame place where both local unit characters are nontrivial and the unit character group has a unique subgroup of order three, precisely one product is ramified. Thus the two tame conductor ideals partition the common squarefree support. This is the multiplicative cancellation used in the [two-cubic-kernel Gaussian bounds](R2119-separating-two-cubic-kernels-on-slowly-growing-gaussian-levels.md); the same calculation applies locally over $L$ and needs no identification of unrelated Frobenius lifts.
