# Exact analytic and arithmetic ranks and finite Tate–Shafarevich groups on both sides of a binary genus character

Let $p>67$ and use the modular curve $Y$ of [the binary construction](R2119-a-shared-fundamental-eisenstein-factor-for-the-original-binary-detection-and-every-real-quadratic-unit.md). Let $f$ be any normalized newform of weight two, trivial character and exact level $2p^2$, split Steinberg at two and of primitive nonsplit cuspidal type at $p$ on this curve. Put $M=K_f$ and let $u:J_Y\to A_f$ be a nonzero Hecke projection to its simple factor, allowing isogeny and clearing denominators. This map factors through the split new quotient of [the squarefree product theorem](R2119-unconditional-rank-on-the-split-binary-quotient-for-real-twists-by-squarefree-products.md).

Take a real quadratic field $F$ and an imaginary quadratic field $D$, both unramified at $p$, such that **at least one of them is inert at two**. Write $K$ for the third quadratic field in $FD$ and $\psi$ for the nontrivial character of $FD/K$. Suppose a CM point $x$ of field of multiplication $K$ has $H=K(x)\supset FD$. Set $G=\operatorname{Gal}(H/K)$ and
$$
 Z=u\left(\sum_{s\in G}\psi(s)x^s\right).
$$
Assume that $(1+\iota)Z$ is nontorsion for complex conjugation $\iota$.

**Theorem.** For each $\sigma:M\hookrightarrow\mathbf C$,
$$
 \operatorname{ord}_{s=1}L(f^\sigma\otimes\chi_F,s)=1,\qquad
                 L(f^\sigma\otimes\chi_D,1)\ne0 .                     \tag{1}
$$
The two rational twists satisfy
$$
 \dim_M(A_f^{\chi_F}(\mathbf Q)\otimes\mathbf Q)=1,\qquad
 \dim_M(A_f^{\chi_D}(\mathbf Q)\otimes\mathbf Q)=0 .                    \tag{2}
$$
Both Tate–Shafarevich groups over $\mathbf Q$ are finite. The first Mordell–Weil space is generated over $M$ by the displayed real projection.

In particular the conclusions hold for every orbit detecting the real CM divisor in the binary construction with $D=\mathbf Q(\sqrt{-3})$, including a shared orbit with an original binary point. They also hold for every orbit detecting $X_L$ in the squarefree product theorem with $F=\mathbf Q(\sqrt{2L})$, $D=\mathbf Q(\sqrt{-L})$. The latter existence statement needs no class number hypothesis.

## 1. The actual CM orbits

Write $U\subset\mathrm{GL}_2(\widehat{\mathbf Z})$ for the level defining $Y$, with $U_2=K_0(2)$, $U_p$ the inverse image of the nonsplit normalizer, and full level group elsewhere. This level contains the scalar units and its determinant is all of $\widehat{\mathbf Z}^{\times}$. Thus the smooth compactification is geometrically connected. Quotienting by the finite idelic center makes no change since $\mathbf A_{\mathbf Q,f}^{\times}=\mathbf Q^\times\widehat{\mathbf Z}^{\times}$.

The character $\psi=\chi_F|_{G_K}=\chi_D|_{G_K}$ is trivial on rational ideles by the norm description. The field $H/K$ is abelian by CM reciprocity. The character sum defining $Z$ has degree zero before projection and is defined over $FD$. Thus $(1+\iota)Z$ is defined over $F$ and transforms by $\chi_F$. This assertion uses only the action on $FD$.

In the binary construction each lift in the chosen $G_K$-orbit is counted once, and the field of a marked lift over $K$ contains the ring class field of the source lattice by forgetting the markings. The character there is inflated from this class group. Hence $(1+\iota)Z$ is precisely the image of that construction's $Z_F$. In particular no equality of the marked field with the ring class field is needed.

In the squarefree product case $K=\mathbf Q(\Pi)$ with $\Pi^2=-2$.

Take a tuple $\mathcal D_0$ in the positive half defining $X_L$ and put $x=P_{\mathcal D_0}$. Let $\mathcal O=\mathbf Z[\Pi]$ and $\mathcal O_L=\mathbf Z+L\mathcal O$. With the CM embedding $K\subset M_2(\mathbf Q)$ from the rational lattice, the stabilizer in $\widehat K^\times$ of the finite adelic lattice with its labels is exactly $\widehat{\mathcal O}_L^\times$. Indeed the starting lattice can be taken to be $\mathcal O$ by class number one. At each $\ell\mid L$ it is enlarged by the chosen line in $\ell^{-1}\mathcal O_\ell/\mathcal O_\ell$. A stabilizer in the split algebra has unit entries, as seen by projection to the two coordinates. The entries must coincide modulo $\ell$ because the line is neither eigenspace. This is exactly the stated order-unit condition. At two the maximal-order units preserve $\ker\Pi$, and at $p$ they preserve the projective involution defined by $\Pi$. The isogeny transports these labels and is locally an isomorphism at both primes. At every other place the stabilizer is the maximal-order unit group.

CM reciprocity in [Nekovář, *The Euler system method for CM points on Shimura curves*, §§2.3–2.6](https://webusers.imj-prg.fr/~jan.nekovar/pu/euler.pdf#page=15) now identifies $K(x)$ with the ring class field $H$ of $\mathcal O_L$. Since $\mathcal O^\times=\{\pm1\}$, the group $G=\operatorname{Gal}(H/K)$ is
$$
 K^\times\backslash\widehat K^\times/\widehat{\mathcal O}_L^\times
  \simeq\prod_{\ell\mid L}
       (\mathcal O/\ell\mathcal O)^\times/\mathbf F_\ell^\times
  \simeq\prod_{\ell\mid L}\mathbf F_\ell^\times .
$$
The coordinate ratios act transitively and freely on the tuples of non-eigenlines, so each occurs once in this orbit. The sign on the tuple is the value of the nontrivial character
$$
               \psi=\chi_D|_{G_K}=\chi_F|_{G_K}.
$$
Indeed each ratio has the squareclass of the determinant and the product of the quadratic cyclotomic characters is $\chi_D$. On rational ideles $\psi$ is trivial, since the norm of such an idele is its square.

The two halves are exchanged by $w_2$ and the involution acts by minus one after projection with the fixed base point $P_\infty$. Hence $Z=2u_A(X_L)$, where $u_A$ denotes the induced map on the split new quotient. Conjugation fixes $X_L$ by the squarefree product theorem. Nonvanishing on either of the stated constructions therefore supplies exactly the hypothesis on $Z$.

## 2. Exact arithmetic ranks

We apply [Nekovář, §§3.1–3.4, Theorem 3.2](https://webusers.imj-prg.fr/~jan.nekovar/pu/euler.pdf#page=19). In that theorem the totally real base is $\mathbf Q$, the quaternion algebra is $M_2(\mathbf Q)$ with no finite ramification, and $N_U^*=Y$ by §1 above and §§1.3–1.5 of the paper. The CM embedding and field of definition are those just computed. The simple quotient has $\operatorname{End}_{\mathbf Q}^0 A_f=M$, totally real of degree $\dim A_f$, by the modular decomposition with trivial central character (loc. cit., §1.18). We can take $\operatorname{End}_{\mathbf Q} A_f=\mathcal O_M$ up to rational isogeny. For instance, map to a power of $A_f$ by a common integral multiple of a $\mathbf Z$-basis of $\mathcal O_M$ acting as rational endomorphisms. The image is isogenous to $A_f$ and stable under the integral matrices of multiplication on that basis. The induced action on the image realizes the full order. Use this quotient and $\mathcal O_M$ also as coefficient ring for the character $\psi=\psi^{-1}$. The morphism in §1.19 uses a positive multiple of the Abel map with a fixed degree correction, so its character sum is a nonzero multiple of $Z$.

The no-CM hypothesis of Theorem 3.2 holds for every imaginary quadratic subfield of $H^{\ker\psi}$. In fact the local parameter at two is Steinberg with nonzero monodromy. It stays so under finite extension, whereas CM forms are induced from characters with zero monodromy (see also §3.4 there). The theorem therefore gives
$$
 \dim_M\big(A_f(H)\otimes\mathbf Q\big)^{(\psi)}=1,\qquad
                  \#\Sha(A_f/H)^{(\psi)}<\infty,                  \tag{3}
$$
where the latter denotes the actual subgroup on which every $s\in G$ acts by $\psi(s)$.

Under the twisting isomorphisms over $H$, the two rational Mordell–Weil spaces inject into the first space in (3). Their images lie in the $FD$-rational subspace, with opposite complex conjugation eigenvalues. Since the positive space contains $(1+\iota)Z$, this proves (2). For each twist its Tate–Shafarevich group maps by restriction and the same isomorphism into the second group in (3). The kernel is killed by $[H:\mathbf Q]$ by corestriction and finite by finite descent. The conclusions pass through rational isogenies, since a reverse isogeny has composite a nonzero integer and the subgroup of $\Sha$ killed by a fixed integer is finite by finite descent.

## 3. The derivative for the actual vector

Use Yuan–Zhang–Zhang, *The Gross–Zagier Formula on Shimura Curves*, Theorem 1.2, as stated in [Tian–Yuan–Zhang, Appendix, Theorem A.8](https://web.math.princeton.edu/~shouwu/publications/cn.pdf#page=49) and [W. Zhang, §§3.5–3.8, Theorem 3.2](https://math.mit.edu/~wz2113/math/online/CDM2013%20final.pdf#page=20). We use the general formula for pure tensors. Here is the matching of the hypotheses.

The incoherent algebra in this formulation is split at all finite places and ramified at infinity. Its curve tower is the modular tower. For $x=[z,b]_U$, take the base point $[z,1]$ on the tower for the CM embedding fixing $z$, and right-translate the parametrization by $b$. The infinite embedding is into the real division algebra. The vector is $u$ with the Hodge normalization. The character is finite order with the required central restriction by §1. With probability Haar measure the toric average is $Z$ divided by $|G|$, since CM reciprocity identifies the Galois orbit with the finite torus quotient. The alternate Haar convention in Theorem A.8 multiplies it by a nonzero scalar.

The invariant line at $U$ is a tensor of lines. At two this is the Steinberg new line, at $p$ the normalizer invariant line of [the sign comparison, §3](R2119-opposite-steinberg-signs-and-the-ramification-module-at-two.md), and elsewhere the spherical line. Translation preserves purity. The nonzero toric average gives a nonzero functional on $\pi_{A_f}\otimes\psi$ invariant under the torus, by composing the point-valued average with an $M$-linear functional not killing its value. Thus Saito–Tunnell gives the required local root-number identities at every place, as explained immediately after (3.8) in W. Zhang. In particular the global sign is $-1$. This checks compatibility also where the quadratic field ramifies at the level prime two.

Pair $u$ with $\lambda u$ for a rational polarization $\lambda:A_f\to A_f^\vee$. Their modular pairing is nonzero since the quotient map composed with its polarized adjoint is an isogeny. Their CM averages pair by the $M$-linear Néron–Tate pairing, with nonzero value at **every** real embedding of $M$. Indeed Rosati is the identity on the totally real endomorphism field. The components under the real idempotents of $M\otimes\mathbf R$ are orthogonal for the ordinary positive definite height, which is the trace of the $M$-linear one. Each component of a nonzero Mordell–Weil vector over $M$ is nonzero, by extending an $M$-basis containing it. Its squared height in that component is therefore positive. By Theorem A.8 the derivative of $L(f^\sigma_K\otimes\psi,s)$ at the classical center $1$ is nonzero for each $\sigma$. Passing from completed to finite $L$-functions preserves the order there.

## 4. Separating the two factors

Induction of $\psi$ to $\mathbf Q$ is $\chi_F\oplus\chi_D$. Artin formalism for the two-dimensional parameter, including the ramified places, gives
$$
 L(f^\sigma_K\otimes\psi,s)
    =L(f^\sigma\otimes\chi_F,s)L(f^\sigma\otimes\chi_D,s).
$$
The sign of $f^\sigma$ is $-w_2w_{p^2}=+1$. Here $w_2=-1$ by split Steinberg. To check $w_{p^2}=+1$, conjugate $K_0(p^2)$ by $\operatorname{diag}(p,1)$ to the inverse image of the split Cartan. Its Fricke element becomes a reflection up to a scalar. The split Cartan invariant line in the finite cuspidal representation has dimension one by its character (dimension $p-1$ and trace zero on nonscalar split regular elements). In the reflection coset half the elements are split and half nonsplit involutions projectively. The traces are respectively zero and $-2\Theta(\delta)=2$ for the primitive parameter $\Theta$ and torus involution $\delta$, by the same finite character formula as in the sign comparison. The average is $+1$, giving the Fricke eigenvalue.

Take $\kappa$ to be the character of one of the fields inert at two. Its conductor $d$ is prime to $B=2p^2$. The coprime twist multiplies the sign by $\kappa(-B)$. Indeed the twist is the sum of $f^\sigma|T_{a/d}$ weighted by $\kappa(a)$ over units modulo $d$, divided by the Gauss sum, with $T_t$ translation by $t$. For $Bab\equiv-1\bmod d$ and $W_n=\left(\begin{smallmatrix}0&-1\\n&0\end{smallmatrix}\right)$ one has
$$
 T_{a/d} W_{Bd^2}
   =d\begin{pmatrix}(1+Bab)/d&a\\ Bb&d\end{pmatrix} W_B T_{b/d}.
$$
The middle matrix belongs to $\Gamma_0(B)$ and $\kappa(a)=\kappa(-B)\kappa(b)$. This gives the claimed sign by the weight-two Fricke equation.

For $D$ inert this gives sign $+1$ for the imaginary twist, hence even central order. For $F$ inert it gives sign $-1$ for the real twist, hence odd central order. Either calculation suffices since the orders are nonnegative and sum to one by §3. This proves (1) without using a coprime twist formula for a character ramified at two.
