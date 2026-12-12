# Inert traces of the first lift direction force all complementary Rankin brackets to vanish under a perfect pairing

Use the notation of [the first lift direction theorem](R2119-a-splitting-on-the-first-lift-direction-and-many-independent-inert-cm-traces.md), with $p>37$, $k=\mathbf F_{p^2}$, coefficients extended to $K=\overline{\mathbf F}_p$, and write
$$
        U_f(E)=\frac{\theta(E) f(x)-\partial f(x)}{\beta_x},
                        \qquad f\in S_{p-1}.
$$
Here $x$ is a scalar-Frobenius special curve with chosen frame, $E$ a lift modulo $p^2$, $\partial$ the Serre derivative, and $w_x=|\operatorname{Aut}(x)|$ includes the central sign. For an even integer $4\le r\le p-3$ put
$$
       \mathcal E_r=-\frac{B_r}{2r}+\sum_{m\ge1}\sigma_{r-1}(m)q^m
$$
in the first-coefficient-one normalization, with $B_r$ the Bernoulli number in this formula only. All these Eisenstein series are integral at $p$. The scalar $\beta_x$ is the value of $\partial H$ at $x$, where $H$ is the Hasse invariant.

**Theorem (proved).** Suppose $U_f$ annihilates the traces over the class groups of all imaginary quadratic orders of conductor prime to $p$ at which $p$ is inert. Equivalently its Frobenius symmetrization does so. For **every** even pair $r,l\ge4$ with $r+l=p+1$ one has
$$
 \boxed{\quad \sum_{x\in\mathscr S}
        \frac{f(x)[\mathcal E_r,\mathcal E_l]_1(x)}
                                    {w_x\beta_x^2}=0 .\quad}        \tag{1}
$$
Here $[g,h]_1=r g\partial h-l h\partial g$ in weights $r,l$. The conclusion includes all irregular cases, even when both constant coefficients vanish modulo $p$. It also holds with $f$ replaced by any of its Hecke translates. The pairing in (1) between $S_{p-1}$ and $S_{p+3}$ is perfect.

## 1. Evaluation and two residue identities

For each even integer $a$ let $V_a$ consist of functions on the scalar-Frobenius framed special curves with weight $a$, so scaling the two short parameters by $u^4,u^6$ multiplies values by $u^a$, $u\in k^\times$. We use all primes to $p$ in the Hecke algebra below. A normalized quotient by a subgroup $C$ of order $n$ uses the target differential pulling back to the source one. Write $g_C$ for evaluation there and
$$
 b_C=\sum_{R\in C\setminus\{0\}}X(R),\qquad
 A_a(n)g=\sum_{|C|=n}g_C,\quad B_a(n)g=\sum_{|C|=n} b_C g_C .
$$
Use all subgroups of order $n$, including noncyclic ones. The last operator maps $V_a$ to $V_{a+2}$. We use the identities
$$
  \theta_C=n\theta-b_C,\qquad \beta_C=n\beta,\qquad
  (\partial g)_C=n\partial(g_C)+a b_C g_C                         \tag{2}
$$
for a form $g$ of weight $a$. The first two follow from [R1763](R1763-original-supersingular-Cartier-Kronecker-moments-and-four-marked-CM-Hasse-digits.md), and the last is (3) of the first lift direction theorem. These formulas hold for arbitrary degrees prime to $p$ by composition, using $b_{\psi\phi}=\deg(\psi)b_\phi+b_\psi$ with normalized successive frames, which also follows directly from the first identity. For multiplication by an integer $d$ the normalized quotient is the original curve scaled by $d$, so $b_{[d]}=0$.

For $a+a'=p+1$ there is a perfect pairing
$$
              (g,h)=\sum_x\frac{g(x)h(x)}{w_x\beta_x},
                  \qquad V_a\times V_{a'}\longrightarrow K .      \tag{3}
$$
Indeed the complementary weights allow exactly the same special points with extra automorphisms, since $\beta_x$ is nonzero there. For $2\le a\le p-1$ one has
$$
                         M_a^\perp=S_{a'}                          \tag{4}
$$
under evaluation. At weight $p-1$ the notation means the image of $M_{p-1}$, whose kernel is the Hasse line. To check orthogonality the product of the two forms divided by $H$ is a meromorphic weight-two differential with no cusp pole when one factor is cuspidal. Its residues at the supersingular points are the products divided by $\beta_x$, using $H$ as transverse parameter. The common weights $1/w_x$ are obtained by imposing full tame auxiliary level at least three of order prime to $p$, summing there and cancelling the common number of level structures. In the local trivialization along $\partial$, a weight-two form gives its ordinary differential coefficient up to a single common normalization. This follows from the Kodaira–Spencer normalization $dq/q$ on the Tate curve and the Serre derivative on modular functions. Thus the residue theorem gives orthogonality.

For dimensions, write $p-1=12t+4i+6j$ with $i,j\in\{0,1\}$. The generic supersingular count is $t$, and $0,1728$ occur respectively for $i=1,j=1$. The dimension of $V_a$ is therefore $t+i\mathbf 1_{6\mid a}+j\mathbf 1_{4\mid a}$. Using $M_*=K[E_4,E_6]$ gives this as $\dim M_a+\dim S_{a'}$ when $2\le a<p-1$, and as $\dim M_a-1$ when $a=p-1$. Evaluation is injective in weight below $p-1$ and on $S_{p-1}$ by divisibility by $H$ for forms vanishing on the special locus. This proves (4), including the weight-two endpoints.

A second residue identity, for $h\in S_{2p}$, is
$$
                    \sum_x \frac{\partial h(x)}{w_x\beta_x^2}=0 .    \tag{5}
$$
Apply the same argument to $h/H^2$ of weight two. At a framed supersingular point choose the arc of the Serre field through second order, which is legitimate by the Taylor expansion along $\partial$ since $2$ is invertible. In this arc the modular differential has the indicated weight-two coefficient. Also $H=\beta_x z+O(z^3)$ since $\partial^2 H$ vanishes on $H=0$, by (2) of [the inert trace form theorem](R2119-a-holomorphic-inert-trace-form-for-the-first-lift-direction.md) or directly by $\partial H\equiv E_2/12$ on expansions modulo $p$ and the Ramanujan identity. This gives (5).

Finally evaluation identifies $S_{p-1}$ on the nonelliptic special points with all tuples in the corresponding frames, by the first lift theorem. The analogous statement for $S_{p+3}$ follows from the polynomial presentation. In fact for $p-1=12t+4i+6j$ the weight $p+3$ is $12t$ plus one of $4,8,10,14$. The forms $\Delta^t E_4^{i+1} E_6^j P(J)$ with $\deg P<t$ span $S_{p+3}$ and give arbitrary values on those $t$ points. The first factor in (1) vanishes at all supersingular elliptic points by the frame character. This proves the perfectness assertion.

## 2. From the CM traces to a loop identity

For functions of the frame put
$$
           F=f/\beta,\qquad C_0=\partial f/\beta ,
$$
of weights $-2,0$ respectively. Multiplication operators are denoted by the same letters. For each even $a$ let
$$
   c_a(n)=\operatorname{Tr}_{V_a}(C_0 A_a(n)),\qquad
   d_a(n)=\operatorname{Tr}_{V_a}(F B_a(n)).
$$
For all $n$ prime to $p$ we claim
$$
 d_r(n)-n d_{r-2}(n)+c_{r+2}(n)-2n c_r(n)+n^2 c_{r-2}(n)=0 .        \tag{6}
$$
To verify it, write the traces as sums over special curves $x$ and endomorphisms $\alpha$ of degree $n$ on $x$, each with factor $1/w_x$. If $u$ is the multiplier of $\alpha$ on the invariant differential, a term of $A_a$ reads $u^a$, and a term of $B_a$ reads $b_{\ker\alpha}u^a$. Indeed for a kernel with quotient isomorphic to $x$ there are $w_x$ identifications, and the normalized target frame differs by the corresponding scaling $u$. At a point eliminated by the automorphism rule these weights sum to zero over the identifications, as required for the trace.

Put $t=u^{p-1}$. The dual endomorphism has multiplier $u^p$, so $n=u^{p+1}$ and the trace of $\alpha$ reduces to $u+u^p$. In fact the two multipliers are conjugate residues in the maximal order of the local division quaternion algebra. For
$D=4n-\operatorname{trd}(\alpha)^2$ we have $D=-u^2(1-t)^2$ modulo $p$. The contribution in (6) at this loop, without $1/w_x$, is
$$
             u^r\left((1-t)b_{\ker\alpha} F
                                     +u^2(1-t)^2 C_0\right).      \tag{7}
$$
It vanishes when $t=1$. Otherwise $D>0$ and $-D$ is nonsquare modulo $p$. The endomorphism has a unique CM lift with its given special identification. More explicitly the operation of quotient by its lifted prime-to-$p$ kernel with the special identification has tangent multiplier the ratio of the two distinct eigenvalues of the endomorphism on de Rham cohomology, in one order. This is different from one, so the unique fixed lift exists over $W$ by Hensel, also uniquely after any complete finite extension. This is the fixed-lift argument of §5 of [the supersingular CM vector theorem](R2119-a-supersingular-symbol-annihilating-every-inert-cm-orbit.md). On this lift $E$, the isogeny ends on the original curve scaled by its differential multiplier for the normalized frame. Thus $u^2\theta(E)=n\theta(E)-b_{\ker\alpha}$ by (2). It follows that (7) is
$$
                             u^r D U_f(E).
$$

For completeness this sum of loops groups into whole CM traces. For each characteristic polynomial with nonsquare discriminant modulo $p$, all possible characteristic-zero lifts have CM by an order containing the quadratic order generated by a root. The order has conductor prime to $p$. Conversely for each such order and each of its ideal classes, both roots as CM scalars give these lifted endomorphisms and reduce to the indicated loops, using the inert good models. The fixed-lift uniqueness gives a bijection of isomorphism classes of such marked pairs. It preserves automorphism weights, since an automorphism commuting with the special endomorphism transports its unique marked lift to itself and lifts, and specialization is injective on the tame automorphisms. Equivalently in special characteristic the centralizer of the marked endomorphism in the geometric automorphism group is the unit group of the optimally embedded quadratic order. For a fixed choice of the characteristic-zero root in the differential embedding, $u$ is constant on the class group. All class sums of $U_f$ vanish by hypothesis, so the contributions (7) sum to zero. This proves (6).

## 3. The Hecke matrices, duality and the isolated system

Consider the triangular actions on $V_{a+2}\oplus V_a$ given by
$$
         \mathcal R_a(n)=
           \begin{pmatrix}
               A_{a+2}(n)& B_a(n)\\
                 0      & n A_a(n)
           \end{pmatrix}.                                         \tag{8}
$$
They obey the Hecke relations
$$
 \mathcal R_a(m)\mathcal R_a(n)
       =\sum_{d\mid(m,n)}d^{a+3}\mathcal R_a(mn/d^2).
$$
Indeed the composed isogeny term has exactly the off-diagonal coefficient $n b_{C_m}+b_{C_n}$ in the successive frames by (2). A scalar multiplication by $d$ contributes $d^{a+2}$ on both diagonal entries and zero off the diagonal. The usual subgroup count gives the extra factor $d$ in the relation. One may verify this prime by prime by adjoining a subgroup of prime order to an order-$\ell^i$ chain. A given composite kernel of order $\ell^{i+1}$ gives one intermediate kernel when cyclic and $\ell+1$ otherwise. In the latter case the kernel contains the full $\ell$-torsion and factors through $[\ell]$, accounting for the extra $\ell$. Relatively prime orders commute by uniqueness of the intermediate kernel. This also proves the relations for all orders by induction. In particular the algebras are commutative, and $A_a(n)$ on modular forms of weight $a$ equals $n T_n$.

With paired spaces as in (3), reversing isogenies gives
$$
        A_r(n)^*=n^{r-1}A_l(n),\qquad
        B_{r-2}(n)^*=-n^{r-2}B_l(n) .                              \tag{9}
$$
For the latter, if $C^\vee$ is the reverse kernel in the normalized quotient frame then $b_{C^\vee}=-n b_C$, by the composite multiplication map. Also $\beta_C=n\beta$ and a weight-$l$ input evaluated on the original frame equals $n^{-l}$ times its value on the twice transported frame. The resulting factor is $-n^{-l}=-n^{r-2}$. The same calculation without the $b_C$ factor gives the first formula. The reciprocal automorphism weights match because duality pairs the isogeny classes with the same stabilizers. In particular $d_{r-2}(n)=-n^{r-2}d_l(n)$ by transposing the product with $F$ and cyclically exchanging factors in the trace.

Use (8) for $a=r$ together with $n^{r-1}\mathcal R_l(n)$. These are representations of the same abstract good Hecke algebra, since $l+3+2(r-1)\equiv r+3\bmod p-1$. Their lower diagonal blocks are $n A_r(n)$ and its transpose. Their upper blocks are $A_{r+2}(n)$ and the transpose of $n^2 A_{r-2}(n)$. By (9) the vanishing (6) is an identity of linear functionals on this joint Hecke image. Explicitly take the traces with $F$ of both off-diagonal blocks, add the traces with $C_0$ of the two upper blocks and subtract twice the trace with $C_0$ of the first lower block. This is zero for every $n$ and hence for the whole image by the Hecke relations.

We localize at the system $\mathfrak m$ of $n A_r(n)$ on $\mathcal E_r$, whose value at a prime $a$ different from $p$ is $a^2+a^{r+1}$. We show that it is absent from both upper blocks. It suffices to treat $A_{r+2}$ because the second is its counterpart with the complementary weights and the indicated twist. By (4), a system in $A_{r+2}$ comes either from $M_{r+2}$ with prime multiplier $a$ or from the transpose on $S_{l-2}$ with prime multiplier $a^{r+2}$. For the first possibility there would be a normalized eigenvector $g$ of weight $r+2$ with eigenvalues $a+a^r$ away from $p$. For the second, a normalized eigenvector $g$ of weight $l-2$ with eigenvalues $a^{-r}+a^{-1}$. To justify normalization, in weights $2$ through $p-1$ a form whose positive coefficients at indices prime to $p$ are zero is killed by the modular theta operator, so is zero except possibly a Hasse multiple at weight $p-1$. On $S_{p-1}$ it is zero as well. The image of $M_{p-1}$ in $V_{p-1}$ equals the image of $S_{p-1}$, so this suffices even at that endpoint. The eigenvector can be taken on the indicated space by simultaneous triangularization and passage to a common eigenline in a nonzero local factor.

Both alternatives contradict the weight argument. In the first case the coefficients of $g$ outside multiples of $p$ equal those of $\Theta\mathcal E_r$ by the prime-to-$p$ Hecke recursions. In the second case those of $\Theta g$ there equal those of $\mathcal E_l$. In either case the lower-weight form $g_0$ in the theta operation has weight $k_0\in[2,p-3]$ and is nonzero. Write $g_1$ for the form of weight $k_0+2$ on the other side. The difference
$$
       \Theta_{k_0}^{\rm mod}g_0-Hg_1,\qquad
          \Theta_{k_0}^{\rm mod}g_0=H\partial g_0+k_0\beta g_0
$$
uses $\partial H$ for $\beta$ on the framed modular locus. It has expansion supported on multiples of $p$, so is killed by the next theta operation. Its weight $k_0+p+1$ is prime to $p$, hence it vanishes on all supersingular frames. This forces $g_0$ to vanish there and hence to be divisible by $H$, impossible in weight below $p-1$. This proves the required isolation.

## 4. Rank one even at complementary irregular weights

There is an element of the localized algebra on the two lower blocks whose action on $V_r$ is
$$
              g\longmapsto (g,\mathcal E_l)\mathcal E_r .           \tag{10}
$$
Here and in the rest of the proof neither the source nor the target Eisenstein constant is assumed nonzero.

Let $A$ be the finite local image algebra at $\mathfrak m$ on the first lower block. The second lower action is its transpose with respect to (3), so has the same algebra. On either $M_l$ or $S_l$ the image of the algebra, localized at this system, has dimension equal to the dimension of the corresponding localized space. Indeed the first-coefficient functional generates the dual as a module, since $[q] T_n h=[q^n]h$ and the coefficients prime to $p$ separate all forms in weight $l<p-1$ by the theta argument of §3. The scalar twists of $T_n$ do not affect separation. First make the argument on the full module and then apply the localization idempotent. The map from the image algebra to this cyclic dual given by the generator is injective by commutativity and faithfulness, proving the dimension equality.

The quotient $M_l/S_l$ has dimension one and system $\mathfrak m$ for the second lower action, since the Hecke action on the constant term of weight $l$ is multiplication by $1+a^{l-1}$ at $a$. This applies even if $\mathcal E_l$ itself is cuspidal after reduction. Consequently the annihilator of $S_l$ in $A$ is nonzero. Choose a nonzero element of this ideal killed by the maximal ideal of $A$, using its nilpotence. Extend the element by zero outside $\mathfrak m$. Its action $T$ on $V_r$ has image in $S_l^\perp=M_r$ by (4), and that image is killed by the maximal ideal. The common eigenline in $M_r$ is exactly $K\mathcal E_r$, since the first coefficient determines an eigenvector by the prime-to-$p$ Hecke relations. Thus $T$ has rank one with this image.

To identify its left line, the map
$$
        J:V_l\longrightarrow V_r,\qquad
           (Jh)(x)=\beta_x^{r-1}h(x^\varphi)
$$
is a linear isomorphism. It has the required weight since $(p+1)(r-1)+pl\equiv r\bmod p^2-1$. Moreover $A_r(n)J=n^{r-1}J A_l(n)$ by (2) and conjugation of kernels. Thus $T J=J T^*$. By the complementary low-weight identity of R1763, §2,
$$
             (l-1)!\bar G_l^p=\beta^{l-1}\bar G_r,
           \qquad G_i=2\mathcal E_i/(i-1)!,
$$
one has $J\mathcal E_l\in K^\times\mathcal E_r$. Here the Eisenstein series have rational coefficients and $\beta^{p-1}=1$. The image of $T^*$ is therefore $K\mathcal E_l$. This proves (10) after rescaling. In particular no assertion about the full Eisenstein eigenspace dimension in $V_r$ or $V_l$ is necessary.

## 5. The off-diagonal entries and the brackets

Take the idempotent $e_{\mathfrak m}$ of the joint image in §3 corresponding to the isolated system. Its upper diagonal actions vanish by that section. For any element $a$ of the localized image, write $Y_r(a)$ for its first off-diagonal entry, $T_r(a)$ for its first lower entry. Multiplication of triangular matrices gives
$$
                   Y_r(a)=Y_r(e_{\mathfrak m})T_r(a).
$$
For $g\in M_r$, (2) on summing over all subgroups gives the intertwining formula
$$
           r B_r(n)g=A_{r+2}(n)\partial g
                                      -\partial(n A_r(n)g).         \tag{11}
$$
In the last term $A_r(n)$ acts on modular forms before taking the derivative. The right side extends linearly to the joint algebra, since $M_r$ embeds by evaluation and is Hecke stable. In particular
$$
                Y_r(e_{\mathfrak m})\mathcal E_r
                                     =-\partial\mathcal E_r/r .
$$
The same argument for $l$, including the scalar twist on its whole block, gives $Y_l(e_{\mathfrak m})\mathcal E_l=-\partial\mathcal E_l/l$.

Lift (10) to the joint localized image. Its two lower actions in the first and second blocks are the rank-one map (10) and its transpose. Inserting it into the linear functional of §3, both upper actions being zero, gives
$$
    0=\sum_x\frac{
          f(\partial\mathcal E_r)\mathcal E_l/r
          +f\mathcal E_r(\partial\mathcal E_l)/l
          +2(\partial f)\mathcal E_r\mathcal E_l
                          }{w_x\beta_x^2}.                        \tag{12}
$$
For instance the trace of the first off-diagonal entry after multiplication by $F$ is the pairing of $-F\partial\mathcal E_r/r$ with $\mathcal E_l$. This explains the ordering and the two derivative factors in (12).

Apply (5) to $h=f\mathcal E_r\mathcal E_l$ of weight $2p$. Subtracting twice (5) from (12) leaves the factors $1/r-2$ and $1/l-2$. Since $r+l\equiv1\bmod p$, the result is a nonzero scalar times (1) unless $r=l$, where the bracket is identically zero. Indeed $1-2r=0$ in the given interval occurs only at $r=(p+1)/2$. This proves (1). The assertion for every Hecke translate follows from the CM stability and the explicit isogeny law of the affine theorem.
