# Every ring-class system and every admissible rotation at the same abundant auxiliary primes

**Proved.** Let $p\equiv3\bmod4$ be a sufficiently large exceptional prime of a non-CM $E/\mathbf Q$, with a genuine pole $q$ of $J=j(E)$. Write $-v_q J=pM$, $q\ge2p-1$, $M\ge1$, as in [the individual auxiliary direction theorem](R2119-a-genuine-auxiliary-unipotent-mordell-weil-direction-for-every-newform-at-a-pole.md). Let $k=\mathbf Q(\sqrt{-p})$, $L$ the projective $p$-field of $E$, $K$ its Cartan quadratic field, $T$ the nonsplit rotation torus in $G=\mathrm{PGL}_2(\mathbf F_p)$. Let $V$ be the canonical Gross quartic discrete-series type at $p$. Call $\chi\in\widehat T$ admissible if $V[\chi]\ne0$.

Set $X=p/2$ for $M\le10$ and $X=p^2\log(pM)$ for $M\ge11$. For all but $o(X/\log X)$ primes $d\in(X,2X]$, the actual projective image at $d$ is full, its field is disjoint from $L$, and the following holds **simultaneously**.

Use a weight-one-infinity-type canonical Gross character $\psi$ of $k$ of conductor $\sqrt{-p}\mathcal O_k$, with principal-ideal values $\pm\beta$ on $(\beta)$ prime to $p$ (the sign is the quadratic symbol on the residue). Take any character of the ring class group $\operatorname{Pic}(\mathcal O_d)$ for $\mathcal O_d=\mathbf Z+d\mathcal O_k$. Equivalently prescribe its character $\lambda$ on the kernel of the map to $\mathrm{Cl}(k)$ and any extension $\widetilde\lambda$ to the ring class group. For the weight-two theta series $f=\theta_{\psi\widetilde\lambda}$ and **any** admissible $\chi$, the corresponding complex Hecke eigenspace of $A_f(\mathbf Q(E[p],E[d]))$ has a nonzero $\chi$ component with a genuine nontrivial auxiliary unipotent direction. Here one uses the product of the two projective marking groups via their disjoint fields, and the rotation acts on the first factor. In fact the points can be taken over the compositum of the two projective fields. There is no condition on the common divisors of the orders of $\chi$ and $\lambda$. The level is $p^2d^2$ for nontrivial $\lambda$ and $p^2$ otherwise, with trivial central character by the CM conductor and central-character formulas. The finite type at $p$ stays $V$ since the added characters are unramified there.

## 1. A finite-group estimate at the selected prime

Write $u(x)=\left(\begin{smallmatrix}1&x\\0&1\end{smallmatrix}\right)$ and $U=\{u(x)\}$. For $r\ne0\bmod p$ put $e_r=p^{-1}\sum_x\zeta_p^{-rx}u(x)$ and $e_\chi=(p+1)^{-1}\sum_{s\in T}\chi(s)^{-1}s$. The dimension of $V$ is $p-1$, its character rational, its restriction to $U$ the sum of the nontrivial additive characters, and each admissible $T$ character occurs once. These follow from the discrete-series table: for the quartic parameter $\vartheta$ the regular elliptic values are $-(\vartheta+\vartheta^{-1})$, and on nonidentity split semisimple elements the character vanishes. In particular the split diagonal torus $A$ fixes a line.

Fix $n\mid p+1$ of admissible order. All characters of order $n$ are admissible by rationality. For $r\ne0$ and $\operatorname{ord}\chi=n$ put
$$
              B(r,\chi)=p(p+1)\operatorname{Tr}_V(e_r e_\chi).
$$
This is an algebraic integer by expansion and nonnegative by unitarity. The Galois group permutes the pairs transitively because $p$ and $n$ are coprime and the group character is rational. Since $\sum_{r\ne0}B(r,\chi)=p(p+1)$, every $B$ is strictly positive. The product over the index pairs is a positive rational integer.

Fix a prime above $q$. The linear algebra can be done over a splitting unramified extension there since $q\nmid |G|$. Use a stable lattice with absolutely irreducible reduction and a perfect invariant self-duality, normalizing an invariant pairing to be primitive and using irreducibility on reduction. There is an element normalizing both $U$ and $T$ and inverting their characters. For the standard nonsplit torus this is $\operatorname{diag}(-1,1)$, and one conjugates by the upper Borel for other nonsplit tori in the Tate frame. Thus $e_r e_\chi=0$ on reduction implies $e_{-r}e_{\chi^{-1}}=0$. Taking adjoints for the invariant bilinear pairing gives $e_\chi e_r=0$ as well. The converse is identical. Hence a bad pair has $v_q(B(r,\chi))\ge2$ since
$$
        \operatorname{Tr}(e_r e_\chi)
                 =\operatorname{Tr}((e_r e_\chi)(e_\chi e_r)).
$$
Let $S_n$ consist of the $r$ good for at least one $\chi$ of order $n$. Divisibility of the full rational product and AM–GM for each fixed $\chi$ give
$$
 \frac{|\mathbf F_p^\times\setminus S_n|}{p-1}
        \le\frac{\log(p(p+1)/(p-1))}{2\log q}.
$$
Thus on either square-class coset $C$ we have $|S_n\cap C|\gg p/\log p$ uniformly, since the difference between $1/2$ and the upper bound is increasing in $q$ and is $\gg1/\log p$ already at $q=2p-2$.

## 2. Short squares and selection of primes

Put $Y=\lfloor p^{9/20}\rfloor$ and $N_n(b)=\sum_{1\le j\le Y}\mathbf1_{S_n}(j^2/b)$ for $b\in\mathbf F_p^\times$. In multiplicative Fourier inversion the principal and quadratic terms together are $Y|S_n\cap C|/|C|$ for $b\in C$, hence $\gg Y/\log p$. Every other character $\rho$ contributes a short sum of $\rho^2$. D. A. Burgess, [*On character sums and L-series II* (1963)](https://doi.org/10.1112/plms/s3-13.1.524), with parameter two gives
$$
        \max_{\rho^2\ne1}\left|\sum_{j\le Y}\rho^2(j)\right|
             \ll_\epsilon Y^{1/2}p^{3/16+\epsilon}
             \ll Yp^{-3/80+\epsilon}.
$$
Plancherel bounds the sum over $b$ of squared errors by $\ll_\epsilon |S_n|Y^2p^{-3/40+\epsilon}$. Thus $N_n(b)=0$ for $O_\epsilon(p^{1-3/40+\epsilon}\log^2 p)$ classes. Taking the union over the $p^{o(1)}$ divisors of $p+1$ gives one exceptional set of size $O(p^{1-1/20})$. Outside it for every admissible order there are $j\le Y$ and a $\chi_0$ of that order with $e_{j^2/d} e_{\chi_0}\ne0$ on reduction at our selected prime, independently of $\lambda$ and the ordinary class twist.

For $M\le10$ these exceptional residues remove prime log weight $O(p^{1-1/20}\log p)$ from $(p/2,p]$. For $M\ge11$ the Brun–Titchmarsh inequality bounds their log weight by $O(Xp^{-1/20}\log X/\log(X/p))=o(X)$. Exclude also $d\mid pqM$, with log weight at most $\log(pM)+\log(2X)=o(X)$. In both ranges $j^2<d$, $4j^2<p$ and $d+j^2<q^M$ for sufficiently large $p$, using $2p^2\log(pM)+p^{9/10}<(2p-2)^M$ uniformly for $M\ge11$. The true pole gives a transvection modulo $d$ since $d\nmid pqM$. Hence the image is full by [R1](R1-exact-remaining-image.md). A common quotient with the solvable field $L$ can only be quadratic, and would require $\mathbf Q(\sqrt{d^*})=K$ since the other quadratic subfields of $L$ ramify at $p$, where $d^*=(-1/d)d$. Exclude this at most one further prime.

## 3. Matching the differential across ordinary class twists

Fix the selected $j,\chi_0$ for one order $n$ and write $r=j^2/d\bmod p$. Take $f_\nu=\theta_{\psi\widetilde\lambda\nu}$ for $\nu\in\operatorname{Cl}(k)^\vee$. Work with the full projective markings at $p,d$ including their determinant components. On differentials use the right action $\omega|g=g^*\omega$ for left deck transformations. Thus $\langle e_\chi P,\omega\rangle=\langle P,\omega|e_\chi\rangle$ in deck notation. At the chosen pole a pure $p$-translation $u(x)$ lifts by the Chinese remainder theorem to a translation divisible by $d$, congruent to $x\bmod p$. It multiplies the $t^m$ coefficient by $\zeta_p^{m d^{-1}x}$ where $t=Q^{1/(pd)}$ for the Tate parameter $Q$.

Choose a primitive $A$-invariant vector $v$ in the common right-model lattice. Since $A$ acts transitively on nonzero additive characters, $V^U=0$ and $v$ is primitive, every $v e_r$ generates its rank-one lattice. By §1 $e_{\chi_0}e_r$ is nonzero on reduction. Absolute irreducibility implies that for some $g\in G$, $v g e_{\chi_0}e_r$ is nonzero on reduction. Consequently for one $q$-adic unit $c$ we have the characteristic-zero equality
$$
                        v g e_{\chi_0}e_r=c v e_r.
$$
For each $\nu$ normalize the $p$-equivariant realization by mapping $v$ to the differential $F_\nu$ using $f_\nu(z/(pd))$, normalized to have series $\sum_{m\ge1}a_m(f_\nu)t^m\,dt/t$ at the chosen cusp. The translated newvector is fixed by the split diagonal torus since diagonal units commute with diagonal translation and fix the original newvector at trivial central character. The rank-one invariant line gives this normalization in the chosen copy. Hence the $j^2$ coefficient of $F_\nu|g e_{\chi_0}$ is exactly $c a_{j^2}(f_\nu)$ with the same unit for all $\nu$. All coefficients are integral at $q$. Indeed the original normalized expansion gives integrality on the chosen component by the expansion principle at good reduction. The determinant-changing diagonal actions at $p,d$ fix the newvector and cover all the components. Pullback by $g$ preserves integrality, as does $e_{\chi_0}$ since $q\nmid p+1$.

Write $h=|\operatorname{Cl}(k)|$. Genus theory gives odd $h$ and Minkowski with $\sum_{m\le\sqrt p}\tau(m)\ll\sqrt p\log p$ gives $h<p<q$ for sufficiently large $p$. Averaging $a_{j^2}(f_\nu)$ over the $h$ ordinary twists selects principal ideals of norm $j^2$. For such an ideal $(\alpha)$ write $\alpha=(a+b\sqrt{-p})/2$. Then $a^2+pb^2=4j^2<p$, so only the ideal $(j)$ remains. The ring-class character is trivial on it, and $\psi((j))=\pm j$. Thus
$$
         h^{-1}\sum_\nu a_{j^2}(F_\nu|g e_{\chi_0})
                     =c\,\psi((j))\in\mathcal O_{\mathfrak q}^{\times}.
$$

## 4. The auxiliary Fourier coefficient of the formal logarithm

Here the extra disjointness in §2 makes the arithmetic projector literal. The two projective fields have product group. The point $x$ of the full projective curve is defined over their compositum. Arithmetic acts on it by the corresponding change of basis (inverse if the left deck action is by inverse precomposition). The arithmetic $p$ rotations can therefore be lifted with the $d$ component equal to the identity. The subgroup $U_d$ of pure auxiliary translations similarly exists independently. Deck transformations, cyclic quotient maps and the weight-two modular projections up to rational isogeny are rational on the union of all components. Thus if the stated nontrivial auxiliary component were absent in the $\chi_0$ rotation at every one of the ordinary systems, the logarithms of the deck-projected $e_{\chi_0}(u-1)[x]$ would vanish against all those systems for every $u\in U_d$, replacing the arithmetic character by its inverse under the inverse convention. To see the class statement explicitly, subtract a cusp fixed by $U_d$ before taking the auxiliary difference. Its image is the difference of values at two translates of $x$. On moving the Galois action through the rational maps the operators on $x$ reverse order and invert the group elements under the inverse convention. The two groups commute, $u^{-1}$ still ranges over $U_d$, and the set of prescribed characters is stable under inversion.

Test against $F_\nu|g$ as in the individual auxiliary direction theorem. In the auxiliary translation variable extract the Fourier component with exponent $j^2 p^{-1}\bmod d$. Since $d\nmid j$, the identity subtraction has no contribution. For $b_{\nu,m}=a_m(F_\nu|g e_{\chi_0})$ the result after division by $t^{j^2}$ is
$$
          0=\frac{b_{\nu,j^2}}{j^2}
               +\sum_{a\ge1}\frac{b_{\nu,j^2+ad}}{j^2+ad}t^{ad}.
$$
Here $v_q(t^d)=M$. For $a\ge1$ we have $j^2+ad\le a(j^2+d)<a q^M\le q^{aM}$, so the valuation of the denominator is strictly less than $aM$. Each tail term has positive valuation and the series converges. Averaging gives a unit plus a term in the maximal ideal, impossible. For every fixed local $\lambda$, some ordinary extension therefore gives the claimed characteristic-zero component for a fixed character of order $n$ independent of $\lambda$.

## 5. Ordinary orbits and the prescribed pair

The ordinary twists form a single orbit over $\mathbf Q^{\rm ab}$. Indeed $h$ is odd and $p\nmid h$, so $k\cap\mathbf Q(\mu_h)=\mathbf Q$. Choose $\tau\in\operatorname{Gal}(\mathbf Q^{\rm ab}/k)$ acting by inversion on $\mu_h$. If $x\in\mathbf Q^{\rm ab}$ satisfies $x^h\in k^\times$, put $\xi=\tau(x)/x\in\mu_h$ and choose $\eta\in\mu_h$ with $\eta^2=\xi$. Then $y=\eta x$ is fixed by $\tau$. For every $\sigma\in\operatorname{Gal}(\mathbf Q^{\rm ab}/k)$, the quotient $\sigma(y)/y\in\mu_h$ is also fixed by $\tau$, by commutativity. Hence it is one and $x\in\mu_h k^\times$.

If $\mathfrak a^h=(\beta)$ then $\psi(\mathfrak a)^h=\pm\beta$. Thus $\psi(\mathfrak a)\in\mathbf Q^{\rm ab}$ forces $\mathfrak a$ principal by equality of the $h$th powers of ideals. The action of $\operatorname{Gal}(\overline{\mathbf Q}/\mathbf Q^{\rm ab})$ on $\psi$ gives a subgroup of $\operatorname{Cl}(k)^\vee$ by taking the ratios of conjugate characters to $\psi$. A proper subgroup would annihilate a nonprincipal class and force its value into $\mathbf Q^{\rm ab}$. This proves the full orbit, also after multiplication by any fixed finite ring-class twist.

Finally prescribe $\chi$ of the chosen order and a target $\lambda$. Since $p\nmid n$, choose $\sigma\in\operatorname{Aut}(\overline{\mathbf Q}/k)$ sending the detected character of order $n$ to $\chi$. Apply §4 with **input** kernel character $\sigma^{-1}\lambda$. The local $p$ type, prime $d$ and selected finite-group test are identical for this input. Apply $\sigma$ to the characteristic-zero Mordell–Weil conclusion. Semilinear coefficient conjugation in the rational point representation carries the Hecke embedding and rotation to their conjugates and preserves nontriviality on the rational auxiliary augmentation. The resulting system has the required $\lambda,\chi$. The full ordinary orbit moves it to the prescribed extension while fixing all finite character values. No conjugation of a residue nonvanishing statement at a fixed prime is required.

The canonical character used here can also be defined by the principal-ideal rule $\psi((\beta))=(\bar\beta/p)\beta$, where $\bar\beta$ denotes reduction modulo $\sqrt{-p}$. This is independent of the unit since $p\equiv3\bmod4$. Extend to all ideals prime to the conductor using divisibility of $\mathbf C^\times$. The usual Hecke theta construction gives the stated newforms, as in the [single-discriminant case](R2119-the-single-discriminant-gross-factor-and-the-actual-auxiliary-steinberg-representation.md).
