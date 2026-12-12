# The full unpolarized isogeny class and a single fixed Gaussian base

**Theorem (proved).** Fix $F=\mathbf Q(i)$ once and for all. Take a non-CM $E/\mathbf Q$, any imaginary quadratic $K\ne F$ and the quartic twist $W/F$ of $E^2$ with quadratic subfield $FK$ from the [principally polarized classification](R2119-the-entire-large-prime-principally-polarized-isogeny-class-over-two-fixed-fields.md). Let $N_U$ denote the product of the true exceptional powers above $37$ with sign field $U$. The $F$-isomorphism classes of **all** abelian surfaces receiving an $F$-isogeny from $W$ of degree supported above $37$ are parametrized by
$$
          n\mid N_K,\qquad m\mid N_F,
$$
together with one point of a torsor for $\operatorname{Pic}(\mathbf Z+ni\mathbf Z)$ and one of two signs independently at each prime of $m$. The first torsor is a singleton for $n=1$. The two integers are coprime. For each surface $A$ so obtained:

* $\operatorname{End}_F(A)=\mathbf Z+ni\mathbf Z$ inside the Gaussian rational algebra.
* The primitive polarization over $F$ has type $(1,m^2)$. Every polarization over $F$ is a positive integer multiple of it as a homomorphism.
* The least degree of its primitive polarization restricted to a geometric elliptic subvariety is $nm^2$. The natural geometric evaluation isogeny
$$
           E\otimes_{\mathbf Z}\operatorname{Hom}_{\overline F}(E,A)
                  \longrightarrow A
$$
  has degree $(nm)^2$, and its kernel is abstractly $(\mathbf Z/nm)^2$. The tensor here means a product of copies of $E$ indexed by a lattice basis, with the evaluation map independent of that choice.

In particular, **over the single fixed field $F$**, Serre uniformity is equivalent to an absolute bound for the prime divisors of the least elliptic restriction degrees in this family. Equivalently one may bound the prime divisors of the evaluation degrees. There is no principal polarizability hypothesis.

## 1. Kernel reduction without a polarization

Start from $f:W\to A$ and divide out any $W[p]$ in its kernel by factoring $[p]$ on the source. For a remaining $p$, let $p^r$ be the exponent of the primary kernel $H_p$. An element of order $p^r$ projects to one of that order in at least one factor. As in §1 of the principally polarized classification, irreducibility over $FK$ gives surjectivity to that factor by Nakayama, and the odd power of $J$ gives surjectivity to both. A nonzero kernel of one projection would contain the other entire axis of order-$p$ torsion by irreducibility. Its conjugate would give the first axis also, violating the removal of $W[p]$. Thus $H_p$ is the graph of an invertible $a_p$ at level $p^r$. These conclusions have used no size assumption on the kernel.

As before $a_p$ commutes with $G_{FK}$ and satisfies
$$
                     g a_p g^{-1}=-a_p^{-1}
          \quad(g\in G_F\setminus G_{FK})                       \tag{1}
$$
in the original representation. A scalar reduction $c$ therefore has $c^2=-1$, so the same Gaussian factor of norm $p$ can be removed. Restart whenever necessary, decreasing the degree strictly.

At nonscalar reduction the centralizer proof of §2 of that classification applies without isotropy. The actual normalizer sign field at $p^r$ must be $K$ or $F$. These fields are distinguished already modulo $p$ since the large rotation subgroup determines the Cartan (a projective element of order greater than two lies in the rotations of any such normalizer and determines the quadratic algebra). The possibilities are exactly

1. sign $K$, in which case (1) gives $a_p\bar a_p=-1$,
2. sign $F$, in which case (1) gives $a_p^2=-1$.

In the second case $p$ is inert in $F$. Here is a local verification of the fact needed for the converse. For an actual exceptional prime with sign $F=\mathbf Q(i)$ the sign is unramified at $p>37$. If $p$ split, the whole residual local image would lie in the abelian nonsplit Cartan. Wild inertia is trivial there and Frobenius forces tame inertia to have exponent dividing $p-1$, making it scalar, contrary to the cyclotomic determinant. Thus $p\equiv3\bmod4$. There are precisely two square roots of $-1$ in the unramified quadratic algebra modulo $p^r$ by Hensel, and both are nonscalar on reduction and have norm $+1$.

Taking the products of the respective powers gives $n,m$ as stated. Conversely all such parameters give stable graphs by (1), so the classification does not require the target to carry a prescribed polarization. Write $k=nm$, $a=(a_p)_{p\mid k}$ and $\pi_a:W\to A_a$ for the resulting quotient.

## 2. Morphisms and parameter identifications

The primitive-column argument of §3 of the principally polarized classification still applies: no nonzero graph intersection with a primitive column can occur at any residual prime. Thus $\operatorname{Hom}_{\overline F}(E,A_a)=\pi_a\mathbf Z^2$, which proves the evaluation statement. An $F$-isomorphism between two such targets induces a Gaussian unit on these lattices. The evaluation therefore identifies their graph kernels via that unit. In particular $k$ is fixed, and its prime factors have their intrinsic signs, fixing $n$ and $m$. The action of $J$ conjugates the parameters in case 1 simultaneously and fixes each in case 2. The first parameters modulo this action have exactly the Gaussian class torsor computed in §4 of the principally polarized classification. The second parameters are independent binary choices.

An $F$-endomorphism corresponds to an integral $x+yJ$ with $y(1+a_p^2)=0$ at every primary level. This requires precisely $n\mid y$, since in case 1 the second factor is a unit and in case 2 it vanishes. This proves the endomorphism assertion, including when $n=1$.

## 3. The integral polarization type

The symmetric space over $F$ has rational dimension one. A polarization of the target pulls back to $s$ times the product polarization on $W$ for an integer $s>0$. It is necessary that $k\mid s$ since the graph has exponent $k$. For such $s$ the exact further condition is isotropy for the commutator pairing, equivalently
$$
          (s/k)(1+\det a_p)=0\bmod p^r
                 \qquad (p^r\parallel k).
$$
Indeed restricting the product commutator of level $s$ to level $k$ raises the level-$k$ pairing to $s/k$. Isotropy is sufficient for geometric descent and the polarization homomorphism is defined over $F$ by uniqueness of the rational pullback preimage. This gives the least possible $s=nm^2$ and all its multiples.

To see the type, at a prime of $n$ the graph is maximal isotropic for the local part of this least pairing, giving a perfect integral form on the quotient lattice. At $p^r\parallel m$ let $\Lambda$ be the product Tate lattice. The graph modulo $p^r$ is a **nondegenerate** plane for the original symplectic form, since $1+\det a_p=2$. Lift its basis to $\Lambda$. The resulting span $U$ is unimodular and gives an orthogonal decomposition $\Lambda=U\oplus U^\perp$ with both summands unimodular. Under the rational identification by $\pi_a$, the target lattice is $p^{-r}U\oplus U^\perp$. The scaled product form of valuation $2r$ thus has elementary divisors $1,p^{2r}$. Elsewhere away from $k$ the form is unimodular. This proves the global type $(1,m^2)$. The geometric elliptic curves are isomorphic images of primitive columns $(x,y)$, of restriction degree $nm^2(x^2+y^2)$, yielding the minimum.

If a given actual sign is different from $F$, choose it for $K$ and take $n=p,m=1$. If it equals $F$, take for example $K=\mathbf Q(\sqrt{-2})$ and $n=1,m=p$. Hence every actual prime above $37$ occurs on the one fixed base. Conversely every prime of the two degree invariants is actual by §1. This proves both equivalences. It remains necessary to control the indicated degrees as the source and its quartic character vary.
