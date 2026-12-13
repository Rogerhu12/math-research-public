# R2941 — The entire inert-zero space at level three times a squarefree product is cuspidal and dual to the even angular algebra

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-entire-inert-zero-space-at-level-three-times-a-squarefree-product-is-cuspidal-and-dual-to-the-even-angular-algebra.md)。以下保留全部证明正文。

# The entire inert-zero space at level three times a squarefree product is cuspidal and dual to the even angular algebra

Let $p>3$, $n=p^a$, $R=O/n$ for a finite unramified coefficient ring. Let $S$ be a nonempty finite set of primes $q_i\equiv1\bmod n$ split in $K=\mathbf Q(\sqrt{-3})$. Use the oriented ratios $h_i$ on generators of ideals, and put
$$
 c_{ij}=h_j(\pi_i),\qquad
 w_i=\prod_{j\ne i}(1+c_{ij}z_j)-1,\qquad
 \mathcal A=R[z_i:i\in S]/(z_i^2,z_iw_i,w_i^2:i\in S)
$$
as in [the squarefree relations](../notes/2026-12-13-the-exact-weight-one-quotient-without-mutual-splitting-and-a-simultaneous-sign-average-at-every-squarefree-level.md). Put $\mathcal A^+$ for the invariants under simultaneous inversion $z_i\mapsto-z_i$. This is well defined since $1+w_i$ then goes to its inverse.

Take **all holomorphic** Katz forms of weight one, level $\Gamma_0(3\prod q_i)$ and character $\chi_K$ over $R$. Impose
$$
                U_3=U_{q_i}=1,\qquad
          T_s=0\quad(s\ne p\text{ inert in }K).                           \tag{1}
$$
There is no localization or residual eigenvalue hypothesis. Then the entire simultaneous kernel $L$ is cuspidal. Its away Hecke algebra is precisely $\mathcal A^+$, and $L$ is the full $R$-dual of that algebra. The universal expansion is the ideal sum with coefficients $\prod_i(1+z_i h_i(\mathfrak a))$ away from the moving primes, including ideals at $3$; at all other positive indices remove their factors from $S$. Its constant term is zero. In particular at two mutually split letters (1) cuts out exactly the [two explicit sections](../notes/2026-12-13-two-explicit-torsion-cusp-forms-at-level-3qr-and-a-single-test-on-the-rank-two-curve-giving-the-whole-primary-length.md). At two arbitrary letters the second summand has length $\min(a,v_p(c_{12}),v_p(c_{21}))$. No cubic condition on the auxiliary primes is needed for these space assertions.

## The lower bound with cusps included

Use the one-sided series with trivial inducing character and average all orientations with the substitution $1+2\epsilon_i z_i$ for the corresponding group generator. The proof in the squarefree relations works with every cubic factor replaced by one. These one-sided forms include the Euler factor at $3$. As in the two explicit sections, before reduction the only noncuspidal character specialization is the trivial one, whose constant at infinity is zero after at least one stabilization. At each cusp the group-ring constant is an integral multiple of the product of the group norms, killed by our substitution. The average thus gives cuspidal sections. Conjugation of ideals fixes each coefficient under simultaneous inversion; the ideal over $3$ has trivial odd-order angle. Applying linear maps $\mathcal A^+\to R$ therefore gives elements of $L$ (extend the maps by the even projector). The Hecke recursion at good primes is that of the induced trace of the angular character, with determinant $\chi_K$.

For any pair $i\ne j$, choose a good split prime with labels one at $i,j$ and zero elsewhere by the ray sequence and Chebotarev. Its trace on the universal expansion is $2+2z_i z_j$. Thus the traces span the even algebra as an algebra, since every even monomial is a product of quadratic ones. Applying these operators and taking the first coefficient proves injectivity of $(\mathcal A^+)^\vee\to L$. This argument does not assume the even algebra free.

## A trace calculation without an irreducible residual representation

Write $T$ for the away algebra on $L$. Take the higher-weight doubling of the [one-prime calculation](../notes/2026-12-13-killing-the-inert-hecke-operators-leaves-exactly-one-cyclic-torsion-summand-of-order-the-full-p-part-of-q-minus-one.md), now on holomorphic sections. The old level three can be handled on a fixed finer cover with the descent projector of order invertible for $p>3$ (for instance add full level three). The proof of injectivity uses only Katz's theta kernel in weight one. High enough weights lift at the given tame level by Serre duality. The higher-weight trace collection includes the Eisenstein systems, i.e. sums of the two Dirichlet characters with their indicated cyclotomic powers. At every moving prime these are old: the two inducing characters would otherwise both ramify there and the exponent would exceed one. The same ordinary trace relation at $p$ holds for their ordinary summand, since the character without the positive cyclotomic power gives the unramified quotient. At $3$ the higher systems have conductor exponent one and ramified central character, so the local inducing characters are one unramified and the other with inertia character $\chi_K$. This includes the Eisenstein systems.

Thus one obtains the continuous degree-two trace $t$ over $T$, determinant $\chi_K$, with $t(\operatorname{Frob}_s)=T_s$ for the good primes away from $p$. The doubling and ordinary off-diagonal argument gives $t(h(\tau-1))=0$ at inertia over $p$ for every global element $h$, with $t$ extended linearly. This is a trace identity **before** any use of residual irreducibility. By the same high-weight operator identities at $q_i$ used for the squarefree relations we have
$$
  t(\tau_i)=t(\Phi_i)=2,\qquad
                 t(h(\Phi_i-1)(\tau_i-1))=0                              \tag{2}
$$
for inertia $\tau_i$, an arithmetic Frobenius lift $\Phi_i$, and all $h$. The Eisenstein contribution here is unramified with the same old quadratic relation for $U_{q_i}$. At inertia over $3$ inside $G_K$ the higher representations are trivial, so $t(h(\tau-1))=0$ there as well. The same identity holds at all remaining unmarked inertia.

We recall the elementary trace quotient argument to avoid semisimplifying any nilpotent information. Pass to a finite group $G$ through which the trace and determinant factor (continuity into a finite ring). In the group ring $T[G]$ divide by the two-sided trace radical
$$
                      \{x:t(hx)=0\text{ for every }h\}.
$$
It is two-sided by cyclicity. Denote the resulting algebra by $D$ and write group elements also for their images. Scalars embed since $t(1)=2$. The identities of degree-two traces from characteristic zero give, for every $u$,
$$
                          u+\chi_K(u)u^{-1}=t(u)
                               \quad\text{in }D.                         \tag{3}
$$
Indeed multiplying the asserted relation by every $h$ and taking traces gives the two-dimensional trace identity, which survives passage to the doubled space. This does not require $D$ to be a matrix ring.

For $u$ outside $G_K$ one has $t(u)=0$ by Chebotarev and (1). Hence $u^2=1$ in $D$. Fixing one such element $c$ and applying this also to $cu$ for $u\in G_K$ shows that $c$ acts by inversion on the image of $G_K$. In particular this image is **abelian**. By (2) and (3) all moving inertia generators satisfy $(\tau_i-1)^2=0$ and hence have order dividing $p^a$. All other inertia in $G_K$ is trivial by the trace radical identities. Class number one now implies that the abelian image is generated by the moving inertia, is tame, and factors through the product of the order-$p^a$ ratios by inversion under conjugation.

## No extra even terms

Write $1+x_i$ for the image in $D$ of a generator of the $i$th local quotient, using the $h_i$ convention. Then $x_i^2=0$. At $q_i$ the Frobenius image in $D$ equals $(1+w_i(x))^{\pm1}(1+d_i x_i)$ for some $d_i$ by reciprocity on the other letters. Relation (2) gives $(\Phi_i-1)x_i=0$, and (3) gives $(\Phi_i-1)^2=0$. These are precisely enough to imply $x_i w_i(x)=w_i(x)^2=0$. We therefore have a homomorphism $\mathcal A\to D$. A good split trace in $D$ is the image of the sum of a group element and its inverse by (3). Inert traces are zero, and the isolated pairs used in the lower bound show that $2+2x_ix_j$ belongs to the embedded $T$. Consequently the image of $\mathcal A^+$ in $D$ is exactly $T$.

The map $L\to T^\vee$ given by the first-coefficient Hecke pairing is injective. As before the bad operators in (1) determine all positive coefficients away from $p$ from the good ones. The kernel is zero by the weight-one theta kernel on the socle, now also ruling out forms with only a constant and powers divisible by $p$. The injections and surjection prove equality of lengths and the asserted duality. In particular the previously constructed cuspidal subspace accounts for every holomorphic solution of the equations, without a separate vanishing hypothesis at any cusp.

For two mutually split scalar cubic primes with the original regularity, this shows that a nonzero original horizontal CM functional on the whole space (1) is equivalent to a nonzero product in the two-section test. For arbitrary pairs the same equations describe exactly how much of the second section is available. The space description does not guarantee that the specified functional is nonzero.
