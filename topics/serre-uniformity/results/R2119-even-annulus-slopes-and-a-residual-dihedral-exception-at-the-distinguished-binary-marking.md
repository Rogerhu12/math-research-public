# Even annulus slopes and a residual dihedral exception at the distinguished binary marking

Use the [canonical binary annulus](R2119-the-inert-binary-disc-on-a-split-toric-quotient-and-an-explicit-two-adic-direction-test.md) for $p>67$, $p\equiv2\bmod3$. Take the split $2$-new quotient for a single weight-two trivial-character newform $f$ of level $2p^2$ with the fundamental cuspidal type of [the actual binary quotient](R2119-an-actual-nonzero-legendre-class-in-a-fundamental-eisenstein-quotient.md), §§4–5. Use the Hecke-equivariant map to the quotient, and write $m$ for its Laurent slope for $B(P)$, in the saturated cocharacter coordinate at $\lambda\mid2$ with integer ring $R$.

**Theorem.** If $m\notin2R$, then $p$ is inert in $K=\mathbf Q(\sqrt{-2})$ and
$$
       \bar\rho_{f,\lambda}\simeq
                  \operatorname{Ind}_{G_K}^{G_{\mathbf Q}}\chi          \tag{1}
$$
over the algebraic closure of the residue field. Here $\chi$ is a ray character of conductor $(p)$, of order the odd part of $p+1$, trivial on rational residues. In particular
$$
              p\equiv11,17\pmod{24}\quad\Longrightarrow\quad m\in2R.
$$
If $m$ is a **unit**, the class of $1+\sqrt{-2}$ in
$\mathbf F_{p^2}^\times/\mathbf F_p^\times$ must additionally have order **not** a power of two. Equivalently in (1) one must have $a_3(f)\not\equiv0\bmod\lambda$.

We use the residual representation at the coefficient prime above **two**, not the Eisenstein residual representation at $p$.

## 1. Fine slopes on the good deformation disc

Take $C:y^2+y=x^3$ over $\mathbf F_2$ and let $\Pi$ be its two-power Frobenius. It satisfies $\Pi^2=-2$ by point count. Let $\gamma$ be the order-three automorphism scaling $x$ by a primitive cube root. Its projective action selects the nonsplit-normalizer marking $e$ of the canonical annulus. Frobenius fixes $e$ since it inverts $\gamma$ by conjugation.

For any marking $e'$ on $C[p]$ use the good family
$$
                     y^2+a xy+y=x^3
$$
with the chosen lift of the three-point, transporting the prime-to-two tags over the strictly henselian disc. On the nonzero binary subgroup put $z=-x/y$. Then
$$
                    x=-1/z^2,\qquad a=z^2+2/z,\qquad u=-z^3.
$$
Indeed the binary equation is $2y+a x+1=0$. This is a fine annulus $0<v_2(z)<1$. Take the slope $M(e')$ of the lift of $B$ with respect to $z$, after projection to $R$. In particular $M(e)=3m$. The lift and the integral Laurent slope exist by the same argument as for the canonical annulus, now over a finite unramified extension. For integral cocharacter coordinates they are integers before projection.

Here are details ensuring that these slopes may be transported. On a deformation with the given special fiber one can choose the lifted order-three point uniquely once its special value is chosen. Moving it to the origin and its flex tangent to $y=0$ gives the Tate equation $y^2+a_1 xy+a_3 y=x^3$ with $a_3$ a unit by smoothness. Taking a cube root of that unit gives the indicated normalization with $a$ in the maximal ideal because the reduction is supersingular. The choices can all be made over the complete strict local base with prescribed special identification. The parameter $-x/y$ at the identity under such a change of good model changes by a power series with zero constant term and unit linear coefficient. The same holds under an odd-degree isogeny, since its formal derivative is a unit. Thus on the binary section the new parameter is $z$ times a unit of constant valuation zero on the annulus. This follows by substituting $a=z^2+2/z$ in the integral series; the leading coefficient reduces to a nonzero constant and the remaining terms have positive valuation at every interior radius. In particular transporting an annulus by an isogeny contributes exactly the target slope with no degree multiplier.

This argument with the identity isogeny and any special identification gives invariance under the automorphisms of $C$. Galois conjugation also preserves the slope since the target torus is split, so $M(\Pi e')=M(e')$. We identify markings under geometric special-fiber isomorphisms when using these statements. For $\ell\nmid 6p$, the Hecke identity is
$$
              a_\ell(f)M(e')=\sum_{\substack{H\subset C[\ell]\\|H|=\ell}}
                                              M((C/H,e'_H)).        \tag{2}
$$
Indeed such kernels lift étale over the disc. The divisor $3P-\pi^*\pi(P)$ commutes with the correspondence, by the bijection of binary lines under an odd isogeny. Summing and applying the quotient gives (2) by additivity of Laurent slopes. All special targets are isomorphic to $C$ over the algebraic closure. Equivalently one may compute the slope from the residue of the pulled-back invariant differential on the fine annulus.

## 2. The trace restriction and its consequences

At $e$ the lines in (2) are permuted by $\Pi$. For $\ell$ inert in $K$ there are no fixed lines, since $X^2+2$ is irreducible modulo $\ell$. The permutation is an involution. The summands of each pair agree by Galois invariance. Hence
$$
                a_\ell(f)3m\in2R\qquad(\ell\text{ inert in }K).
$$
If $m\notin2R$ then the trace is zero modulo $\lambda$ for every such $\ell\nmid6p$, including when $0<v_2(m)<1$.

Let $\bar\rho$ denote the semisimple residual representation in the theorem. Its inertia characters at $p$ are the reductions of the fundamental character $\theta$ of order $p+1$ and its inverse, by the cited type calculation. Both have order the odd part $N$ of $p+1$, and $3\mid N$. They are distinct and are interchanged by Frobenius at $p$. Thus $\bar\rho$ is absolutely irreducible, even on this decomposition group. By Chebotarev the trace vanishes on the entire coset outside $G_K$. If the restriction to $G_K$ were absolutely irreducible, its matrices would span the full matrix algebra by Burnside's theorem, contradicting the vanishing of their trace pairings with a fixed invertible matrix outside the subgroup. A stable line for $G_K$ and its conjugate are distinct by irreducibility, giving (1) directly, also in characteristic two.

Since $p$ is unramified in $K$, local irreducibility forces it to be inert. Its two possible residue classes modulo eight are $5,7$. Combining with the condition modulo three gives the stated evenness. The inducing character is unramified outside $2,p$. At two it is unramified as well: its image has odd order and the unit group of the ramified quadratic completion with residue field $\mathbf F_2$ is pro-two. At $p$ it has tame conductor one. The ring $\mathbf Z[\sqrt{-2}]$ is norm-Euclidean by rounding the two coordinates, so the ray class group modulo $(p)$ is the residue multiplicative group modulo the global units. Local inertia at $p$ therefore supplies the entire image, and the fundamental type shows that the character factors through the projective residue torus with exact order $N$. We identify it with that residue character, up to inversion, in the next calculation.

## 3. The prime of norm three

Assume that $m$ is a unit. Use $\sqrt{-2}\mapsto\Pi$ to act on $C[p]$, and let $T=\mathbf F_{p^2}^\times/\mathbf F_p^\times$ be this projective torus. Define
$$
                       F(t)=\overline{M(t e)}\qquad(t\in T).
$$
Here $t e$ denotes the transported marking, with no choice of orientation needed. Each is Frobenius-fixed since $t$ commutes with $\Pi$. We have $F(1)\ne0$.

For $\ell\nmid6p$ split in $K$ choose a generator $a$ of a prime over $\ell$. The only two lines in (2) left after pairing are the kernels of $a,\bar a$ on $C$, since these endomorphisms have degree $\ell$ and the two Frobenius eigenvalues on $C[\ell]$ are distinct. Indeed the dual of $\Pi$ is $-\Pi$ and the degree on this subring is the norm. The two targets can be identified via these endomorphisms themselves. Formula (1) for the trace now gives
$$
               F(at)+F(a^{-1}t)
                    =(\chi(a)+\chi(a)^{-1})F(t).                \tag{3}
$$
Every $a\in T$ occurs in this identity by the prime ideal theorem in ray classes (or Chebotarev in the ray class field, omitting the degree-two primes of density zero among prime ideals). Inversion of the chosen residue convention makes no difference here.

Apply (3) to a generator of $T$. The second-order recurrence has distinct characteristic roots $\chi(a)$ and $\chi(a)^{-1}$ since $N>1$ is odd. Hence
$$
                          F(t)=c\chi(t)+d\chi(t)^{-1}.
$$
There is an additional symmetry from a genuine special automorphism. Put $D=1+2\gamma$ in $\operatorname{End}(C)$, so that $D^2=-3$ and $\Pi D=-D\Pi$. Then
$$
                         \tau=(1-\Pi)D/3
$$
is integral. Indeed $D=\gamma(1-\gamma)$ and the kernel of $1-\gamma$ consists of the origin and the two rational points with $x=0$. Thus $D$ takes $C[3]$ into that subgroup and $1-\Pi$ kills it. The composite factors through multiplication by three. Its degree before division is nine, so $\tau$ is an automorphism. It conjugates $\Pi$ to $-\Pi$, and takes $e$ to $(1-\Pi)e$ since $D$ itself fixes the marking. By invariance under special automorphisms,
$$
                    F(t)=F(s/t),\qquad s=1-\sqrt{-2}\in T.
$$
Consequently $d=c\chi(s)$ and $F(1)=c(1+\chi(s))\ne0$. This is the required criterion since the two norm-three classes are inverse in $T$ and the kernel of $\chi$ is exactly its two-primary subgroup. The trace in (1) at three gives the equivalent test with $a_3(f)$.

The result restricts the applicability of the primitive slope tests. It does not assert that a residual dihedral congruence implies primitivity, or that the first regular Laurent coefficient is a unit when the slope is even.
