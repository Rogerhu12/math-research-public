# The actual coefficient prime in simultaneous ring classes of the imaginary mirror field

Status: **Proved**.

Let $p>37$ satisfy $p\equiv5\bmod12$ and $p\equiv2,5\bmod9$, with $j=2,1$ respectively. Suppose an original non-CM curve has this exceptional prime, integral invariant $J>1728$ in the cube class $[2p^j]_3$, and actual rotation field $K=\mathbf Q(\sqrt{-3D_0})$, where $D_0>1$ is squarefree and supported on primes $5\bmod12$. Then $D_0\equiv1\bmod8$. Set $F=\mathbf Q(\sqrt{-D_0})$. By [the original mirror class theorem](R2119-the-actual-coefficient-prime-in-the-ordinary-class-group-of-the-mirror-field.md), $p$ splits in $F$, and the classes of the two conjugate primes above $p$ are cubes in the ordinary ideal class group. Here we use additional local conditions from the original two-division field to test this *same* prime when the ordinary test is automatic.

Let $f$ be the product of any subset of the primes
$$
 \ell\ge7,\qquad \ell\equiv3\bmod4,\qquad \ell\ne p,\qquad
       \ell\text{ inert in }K,\qquad 2\sqrt\ell<p.
$$
The empty product is allowed. Put $\mathcal O_f=\mathbf Z+f\mathcal O_F$. For either prime $\mathfrak p$ above $p$, identified with its contraction to this order, one has
$$
                      [\mathfrak p]\in3\,\operatorname{Pic}(\mathcal O_f).        \tag{1}
$$
In particular $p$ splits completely in the elementary exponent-three subextension over $F$ of the ring class field of conductor $f$. The order, prime and the choice of probes use only $(p,D_0)$. A failure of (1) at one conductor excludes this original input at the first $p$ layer. Taking the product conductor imposes one simultaneous ring-class condition. No distribution of possible $D_0$ is substituted for this pointwise test.

## 1. The local two-division input

Write $d_2=[J-1728]_2=[3D_0]_2$ by [R1927, (1)](R1927-original-denominator-squareclass-law-and-integral-entanglement.md). At every indicated $\ell$, $d_2$ is a square: it is the squareclass of $K$ times $-1$, and both are nonsquare units at $\ell$. In particular $\ell\nmid 6pD_0$. The curve has potentially good reduction there. Its minimal discriminant valuation is a multiple of three because $3\mid v_\ell J$ by the cubic class. The tame inertia, of order $12/\gcd(12,v_\ell\Delta_{\rm min})$, has no factor three. It lies residually in the norm-one Cartan since $K$ is unramified there. This Cartan has order $p+1$ with $4\nmid p+1$, so the actual inertia, faithfully detected modulo $p$, has order at most two and is scalar. Therefore a local quadratic twist is good. Quadratic twisting does not alter the two-division action.

Frobenius for the good twist is in the exterior coset modulo $p$; it has integral trace zero by $2\sqrt\ell<p$. Its permutation of the three nontrivial $2$-torsion points is even, since the discriminant squareclass of the good twist is $d_2$. In $\mathrm{GL}_2(\mathbf F_2)$ a three-cycle has trace one. Thus the Frobenius permutation is the identity. The good special fibre over $\mathbf F_\ell$ has all of its $2$-torsion rational. Its invariant is nonzero. Indeed if it were zero the short equation would be $y^2=x^3+B$ with $B\ne0$. For $\ell\equiv2\bmod3$ cubing is bijective and there is just one rational two-torsion abscissa. For $\ell\equiv1\bmod3$ the $j=0$ special fibre is ordinary: the Hasse coefficient of $x^{\ell-1}$ in $(x^3+B)^{(\ell-1)/2}$ is a nonzero binomial coefficient times a unit. Its trace cannot be zero. Both possibilities contradict what was proved.

Put $d=(1728-J)/27$ and $\alpha=8+\sqrt d\in F$, as in the mirror theorem. At $\ell$ both $\alpha,\bar\alpha$ are units, since $N\alpha=J/27$ is a unit and each is integral there. We claim
$$
      \alpha\ \in\ 
        \mathbf Q_\ell^\times\,(F\otimes\mathbf Q_\ell)^{\times3}
        \qquad(\ell\mid f).                                            \tag{2}
$$
Take a good integral short model $y^2=x^3+A x+B$ over $\mathbf Q_\ell$. Its $A$ and $\Delta=-16(4A^3+27B^2)$ are units. For $w^2=-3\Delta$, choosing the square roots consistently gives $\sqrt d=c_6/(3w)$ because $J-1728=c_6^2/\Delta$. The two Cardano radicals before extracting cube roots are
$$
        \gamma_\pm=-B/2\ \pm w/72
               \ =\ w\alpha/576,\quad -w\bar\alpha/576
$$
respectively; $c_6=-864B$. This equality uses the actual good twist; changing the common square root exchanges the conclusions for the two conjugates. Reduction gives units whose product is $(-A/3)^3$.

If $x_1,x_2,x_3\in\mathbf F_\ell$ are the three distinct abscissae, the two elements
$$
  (x_1+\zeta_3 x_2+\zeta_3^2 x_3)/3,\qquad
  (x_1+\zeta_3^2 x_2+\zeta_3 x_3)/3
$$
have product $-A/3$, sum $x_1$, and cubes with sum $-B$. Thus their cubes are the reductions of $\gamma_+,\gamma_-$ in either order. If $\ell\equiv1\bmod3$, $F$ splits at $\ell$ since $[F]=[-3d_2]$. The cube roots above are in $\mathbf F_\ell$, so $\alpha/\bar\alpha=-\gamma_+/\gamma_-$ has cube residue in the split component. The ratio of the two unit components being a cube means that the pair is a rational scalar times a cube. If $\ell\equiv2\bmod3$, $F$ is unramified quadratic there. The radicals are both cubes in $\mathbf F_{\ell^2}$. Now the residue of $\alpha/\bar\alpha$ is $\alpha^{1-\ell}$, and $1-\ell$ is prime to three. Hence $\alpha$ itself has cube residue in this quadratic residue field. In both cases Hensel gives (2) because $\ell\ne3$.

## 2. The simultaneous ideal class and a residue computation

For the ring class group use ideals of $\mathcal O_F$ coprime to $f$, modulo principal ideals with a generator which is a rational unit modulo $f$ (equivalently a unit scalar modulo each $\ell\mid f$). By (2) and the Chinese remainder theorem there is $\beta\in\mathcal O_F$ unit at $f$ such that $\alpha/\beta^3$ is congruent to a unit scalar at every $\ell\mid f$. Thus the class of $(\alpha)$ is a cube in this group; the assertion also applies to fractional generators by clearing rational denominators prime to $f$. The ideal factorization from the mirror theorem has at $p$ only the chosen prime, with exponent $v_pJ\equiv j\bmod3$. The dyadic prime ramifies since $D_0\equiv1\bmod8$; its square is the scalar principal ideal $(2)$, hence its class is a cube also in the ring class group. Every remaining ideal exponent is a multiple of three, and none of these prime ideals is above $f$. It follows that $j[\mathfrak p]$ is a cube, proving (1). The other prime above $p$ gives the inverse class since $(p)$ is scalar. The splitting assertion follows from ring class reciprocity.

Here is one direct implementation when $3\nmid h(F)$, so that the ordinary mirror test imposes no restriction. Let $t$ be the ordinary order of $[\mathfrak p]$ and choose $\pi=x+y\sqrt{-D_0}$ generating $\mathfrak p^t$, with $x,y\in\mathbf Z$, $y\ne0$. Then (1) is equivalent to requiring that at **every** $\ell\mid f$ the residue of this same $\pi$ in
$$
           (\mathcal O_F/\ell)^\times /(\mathbf Z/\ell)^\times
$$
be a cube. Indeed the kernel from ring to ordinary classes is the product of these groups divided by the image of $\mathcal O_F^\times=\{\pm1\}$, which is scalar. The ordinary quotient has order prime to three, so membership of an element of the kernel in three times the full group is equivalent to divisibility by three inside the kernel. Also $3\nmid t$, so $[\mathfrak p]$ and its $t$th power give equivalent tests. For inert $\ell\equiv11\bmod12$ this becomes $\pi^{(\ell^2-1)/3}=1$ modulo $\ell$ because the rational unit group has order prime to three; for split $\ell\equiv7\bmod12$ it becomes the $(\ell-1)/3$ power test on the ratio of its two residues. These are finite calculations on a prescribed pair without an original curve or an unknown $J$. When $3\mid h(F)$ the integral ring class criterion (1) still applies; taking a generator of a possibly three-divisible order would lose information. No nontriviality or failure is asserted in every pair, and the criterion does not bound all possible $D_0$.

## 3. An explicit real cubic field and the ordinary Legendre quotient

There is also a pointwise test at the original coefficient prime, independent of the number of small probes available. Suppose first that $3\nmid h(F)$ and use $t,\pi=x+y\sqrt{-D_0}$ as above. Let $L$ be the splitting field of
$$
                      X^3-3X+2-4x^2/p^t .                               \tag{3}
$$
Then the actual two-division field $\mathbf Q(E[2])$ equals this explicit totally real $S_3$ field (up to the unique field identification inside the fixed algebraic closure). In particular set $B=L(\zeta_p,2^{1/p})$. The quotient of the **ordinary** $\operatorname{Cl}(B)$ by the classes of all primes above $2,3,p$ must admit a further quotient isomorphic to $(\mathbf Z/p)^2$. Failure of this condition excludes the pair $(p,D_0)$, although the ordinary mirror test in $F$ itself is automatic under this class-number hypothesis.

For the field identification put $\kappa=\alpha/\bar\alpha$. The valuations in the mirror theorem give
$$
              [\kappa]^t=[\pi/\bar\pi]^j \qquad
                                \text{in }F^\times/F^{\times3}.
$$
Indeed away from the two primes over $p$ all valuations of $\kappa$ are multiples of three, including at the ramified dyadic prime where the difference of the two valuations is zero. At the selected prime its valuation is $v_pJ\equiv j\bmod3$. Thus the quotient of the two sides has cube ideal. The ordinary class number assumption makes its ideal cube root principal and the units $\pm1$ are cubes. Since $3\nmid t$, the two associated nonzero Kummer lines over $F(\zeta_3)$ coincide. In this assertion changing the selected prime to its conjugate reverses both generators. The line remains nonzero, since $\pi/\bar\pi$ has valuation $t$ above $p$ in $F$ and a quadratic base change cannot kill its noncube class.

Take a rational short model of the original curve. The same identities for $\gamma_\pm$ as in §1 hold in characteristic zero, and their product is $(-A/3)^3$. As their ratio is $-\kappa$, the Kummer line of $\gamma_+$ is the line of $\kappa$. Cardano's formulas in both directions (or the two displayed Fourier sums of the three roots) then give
$$
        \mathbf Q(E[2],\zeta_3)=F(\zeta_3,\sqrt[3]{\pi/\bar\pi}).
$$
The base field on the right is indeed contained in the field on the left: $\mathbf Q(E[2])$ contains its discriminant field $\mathbf Q(\sqrt{3D_0})$ and adjoining $\sqrt{-3}$ gives $F$. Take $u^3=\pi/\bar\pi$ of complex absolute value one. The three real numbers $\zeta_3^i u+(\zeta_3^i u)^{-1}$, $i=0,1,2$, are exactly the roots of (3), since $\pi\bar\pi=p^t$. The cubic is irreducible: a rational root would put its corresponding $\zeta_3^i u$ in a quadratic extension while it has degree three over $F(\zeta_3)$. Its discriminant has squareclass $3D_0$ by $27(4-(\pi/\bar\pi+\bar\pi/\pi)^2)$, with both $x,y$ nonzero. The field on the right of the last display has degree twelve. Its fixed field of complex conjugation has degree six and contains all roots of (3), hence equals their $S_3$ splitting field. Since $J>1728$ the original discriminant is positive and all original two-torsion abscissae are real. Their field also has index two in $\mathbf Q(E[2],\zeta_3)$ and therefore is this same fixed field.

For completeness $v_2J=4$ on the chosen integral positive branch: if the other dyadic possibility $v_2J\ge13$ held, $[J-1728]_2$ locally would be $[-3]_2$, whereas $3D_0$ is $3$ times a dyadic square. These are different squareclasses. The actual $v_pJ>0$ is not divisible by three. The [ordinary Kummer quotient for all cubic contact levels](R2119-one-ordinary-kummer-quotient-for-all-cubic-contact-levels-and-original-poles.md), (1)–(4) with $N=p$, proves that $v_2J<8$ gives the full rank-two $p$ quotient and splitting of the specified primes in its extension over $B$. Here (3) supplies its required base field from $(p,D_0)$ before $E$ is given. This invokes the established Legendre theorem on its original marked curve, without assuming solubility of an associated curve for arbitrary candidate pairs.

If $3\mid h(F)$ the field can instead be drawn from a finite explicit list. First impose the ordinary mirror test. Choose one of the two primes $\mathfrak p$ above $p$ as orientation. Enumerate classes $\eta\in F^\times/F^{\times3}$ with valuations $j,-j\bmod3$ at $\mathfrak p,\bar{\mathfrak p}$ and zero modulo three everywhere else. If nonempty this is a torsor for $\operatorname{Cl}(F)[3]$: a class with cube ideal maps to the class of its ideal cube root, the map is onto the three-torsion and its kernel of unit classes is trivial. Each such $\eta$ has norm a positive rational cube. Taking a representative $\gamma$ and replacing it by $\kappa_\eta=(\gamma/\bar\gamma)^2$ preserves its class, since $[\bar\gamma]=[\gamma]^{-1}$. It gives a representative of exact norm one. Use the splitting field of the real cubic
$$
                    X^3-3X-(\kappa_\eta+\kappa_\eta^{-1})
$$
for each class. Its discriminant squareclass is again $3D_0$, and the same proof of irreducibility and of its real splitting field applies, now using the noncube valuation at $p$. Replacing $\gamma$ by another representative changes no Kummer extension over $F(\zeta_3)$ and hence no real splitting field. The orientation can always be taken so that $\alpha$ vanishes at the selected prime by choosing its conjugate if necessary. The original two-division field therefore occurs in this list of size at most $|\operatorname{Cl}(F)[3]|$. The local cube conditions of §1 can be imposed on the class $\eta$ in the form of a locally cubic ratio $\kappa_\eta$; the rank-two ordinary class condition need hold for at least one surviving candidate. This is a finite test for a proposed pair and allows many pairs to survive.

## 4. The small ordinary ideal and a single cubic Thue equation per candidate

There are at most $10\,|\operatorname{Cl}(F)[3]|$ possible original **invariants** in this integral positive branch for a given $(p,D_0)$; when $3\nmid h(F)$ the bound is ten, independent of $p,D_0$. The following construction enumerates a list of that size containing all the original invariants. Quadratic twists with the same invariant are counted once.

For each candidate splitting field in §3 choose one of its three conjugate cubic fields $T$. Use the [original Legendre marks](R2119-one-ordinary-kummer-quotient-for-all-cubic-contact-levels-and-original-poles.md): the mark attached to a nonzero two-torsion abscissa satisfies $(w-1)^3=(J/256)w$ and belongs to that abscissa field. All three marks are conjugate; thus one choice of the conjugate field $T$ suffices. Write $J=16p^j n^3$ with $n$ an odd positive integer, using $v_2J=4$. Then
$$
                  u=\frac{4(w-1)}n,\qquad
                   u^3-p^j n u-4p^j=0.                                \tag{4}
$$
In particular $u$ is an algebraic integer of trace zero and norm $4p^j$. The Newton polygon at $p$ of (4) has the sole slope $-j/3$: the intermediate coefficient has valuation at least $j$ and $j=1,2$. Thus (4) is irreducible over $\mathbf Q_p$, $u$ generates $T$, and the sole prime $\mathfrak P$ above $p$ is totally ramified with $v_{\mathfrak P}u=j$.

Modulo two the polynomial is $X(X+1)^2$. The simple even root lifts to $\mathbf Q_2$ and has valuation two by $u(u^2-p^jn)=4p^j$. The other two roots are units. Their quadratic factor is irreducible over $\mathbf Q_2$, since the discriminant squareclass of the actual cubic is $3D_0\equiv3\bmod8$ and the cross differences with the even root are units. Thus $T$ has a unique unramified degree-one factor at two, with prime $\mathfrak l$, and a ramified quadratic factor. These facts and the norm give the exact ordinary ideal
$$
                   (u)=I=\mathfrak l^2\mathfrak P^j.                  \tag{5}
$$
When testing the candidates of §3 one may discard any with different local factorizations. Equation (5) in particular requires $2[\mathfrak l]=-j[\mathfrak P]$ in $\operatorname{Cl}(T)$ and $6[\mathfrak l]=0$, since $\mathfrak P^3=(p)$. These are pointwise class conditions in a degree-three field.

The ideal $I$ has rank three and its rational span is $T$. The trace on that span is nonzero, since $\operatorname{Tr}(1)=3$, so its kernel on $I$ has rank two. Take an integral basis $v,w'$ of the trace-zero lattice $I\cap\ker(\operatorname{Tr}_{T/\mathbf Q})$ of rank two. Define the binary cubic
$$
             H(X,Y)=\frac{N_{T/\mathbf Q}(Xv+Yw')}{4p^j}.
$$
It has integral coefficients: write the multiplication map $\mathcal O_T\longrightarrow I$ in integral bases of the domain and codomain. Its entries are integral linear forms, and its determinant, up to the common orientation, is $H$. It is irreducible over $\mathbf Q$: a rational projective zero would make a nonzero element of the field have norm zero, impossible, and a reducible binary cubic has a rational linear factor. Since $N(v)\ne0$, the leading coefficient of $H(X,1)$ is nonzero; its three complex roots are distinct by irreducibility in characteristic zero. By (5) every original point provides a solution of the **one** equation $H(X,Y)=1$ in $\mathbf Z^2$, and that solution determines
$$
      u=Xv+Yw',\qquad n=\frac{\operatorname{Tr}_{T/\mathbf Q}(u^2)}{2p^j},
                    \qquad J=16p^j n^3 .
$$
Consequently different invariants cannot arise from the same solution in the same chosen field. Thus proving nonexistence of an admissible solution for every candidate $T$ excludes the pair. An arbitrary solution is only a candidate: impose the original integrality, cube and rotation-field requirements and, if desired, check the actual mod-$p$ representation. In particular negative or even $n$ do not give points in this branch.

The uniform bound for this equation is Bennett, *On the representation of unity by binary cubic forms*, Trans. Amer. Math. Soc. 353 (2001), 1507–1534, Theorem 1.4 on p. 1509: the hypothesis is that $H(X,1)$ has at least two distinct complex roots. There is no discriminant-size or primitivity restriction. [Author's published text](https://personal.math.ubc.ca/~bennett/B-Cubic.pdf). Effective determination for a given irreducible form is the classical effective Thue theorem, for example [Bilu–Hanrot, *Solving Thue equations of high degree*, Journal of Number Theory 60 (1996), 373–392](https://doi.org/10.1006/jnth.1996.0129). Applying the bound to each of the at most $|\operatorname{Cl}(F)[3]|$ fields proves the count. It neither asserts that the count is attained nor bounds the set of pairs $(p,D_0)$; it is stronger than finiteness for an individual Mordell equation in that the number per candidate field is absolute.

## 5. The coefficient prime is intrinsic to the original cubic field

The bound of ten per realized cubic field $T$ holds across the possible coefficient primes as well. Such a $T$ determines $p$ as its unique totally ramified prime at least five. Its quadratic resolvent also determines $D_0$ in this positive branch.

To prove uniqueness, suppose a rational prime $\ell\ge5$ is totally ramified in the actual two-division cubic field. The local inertia permutation of the three nonzero two-torsion points then contains a three-cycle. In the potentially multiplicative case the Tate two-division inertia has order at most two, so this case is impossible. In the potentially good case the inertia action has a factor three. The good closed fibre must have invariant zero, and the tame minimal discriminant valuation is not divisible by three. Consequently $v_\ell J>0$ and

$$
                   v_\ell J=3v_\ell c_4-v_\ell\Delta_{\min}
                             \not\equiv0\bmod3 .

$$
Since the original cube class is $[2p^j]_3$, this forces $\ell=p$. Conversely the Newton polygon in (4) proves total ramification at $p$. Thus $p$, and then $j$ from $p\bmod9$, is intrinsic to $T$; its resolvent is $\mathbf Q(\sqrt{3D_0})$. The ideal $I$ and the single equation $H=1$ are therefore fixed once a realized $T$ is fixed. The count concerns invariants, includes all rational quadratic twists, and does not bound the set of possible cubic fields.
