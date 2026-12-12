# No true-pole torsion in a wild supercuspidal quotient over the original marking field

**Theorem (proved).** Let $E,p,n,K$ satisfy [the doubled-depth hypotheses](R2119-the-matched-character-at-twice-the-cartan-depth-and-every-primitive-cusp-digit.md), with $m=p^n$, $L=m^2$. Let $q$ be any true pole of $J=j(E)$ and put $F=\mathbf Q(E[2L])$. Then
$$
                            \mathbf Q(\mu_q)\not\subset F.           \tag{1}
$$
For every trivial-nebentype weight-two newform $f$ of level $a p^{4n}$, $a=1,2,4$, having at $p$ the wild type of that theorem, any abelian variety $A/\mathbf Q$ isogenous over $\mathbf Q$ to a power of its modular abelian variety satisfies
$$
                                 A(F)[q]=0 .                        \tag{2}
$$
In particular this applies to the optimal quotient, even if $q$ divides an isogeny degree. No assumption on the sign of $q$ modulo $m$, on the binary sign field or on the exact order of the pole beyond the Cartan constraints is required.

## 1. The cyclotomic exclusion

The true pole has $q\ne p$ and $q\equiv\pm1\bmod m$ with $m\mid v_q(J)$ by §1 of the doubled-depth theorem and the original true-pole criterion. In particular $q\ge2m-1$. At $q$ the projective action is given by Tate uniformization; the linear action includes at most a common quadratic scalar twist. On $E[L]$ the unipotent part of inertia has upper entry divisible by $m$ and order dividing $m$. On $E[2]$ its order divides two. Thus the inertia exponent in $F$ divides $2m$. If $q\equiv-1\bmod m$ the integer $q-1$ is prime to $p$ and exceeds two, so the totally ramified cyclic extension of degree $q-1$ at $q$ cannot occur.

In the plus case we show that every abelian $p$-quotient of $\operatorname{Gal}(F/\mathbf Q)$ is unramified at $q$. Its map factors through the image on $E[L]$ because the kernel of the latter projection has order dividing six. In this image let $W$ be the kernel of reduction modulo $m$, written additively as a subgroup of $M_2(\mathbf Z/m)$ by $1+mX\mapsto X$. The conjugation action factors through the actual image modulo $m$. We claim that every trace-zero element of $W$ dies in an abelian quotient.

Indeed the actual image modulo $m$ contains a nonscalar Teichmüller multiplication $u$ with nonscalar reduction and order prime to $p$, as well as an element $v$ acting by the other normalizer coset. To obtain $u$ lift a residual multiplication generating the residue field units in the full residual image; the lift belongs to the Cartan at level $m$ since it reduces into the Cartan. Raising to a sufficiently large $p$-power removes its principal-unit part without making its reduction scalar. The lift of any residual reflection supplies $v$. Averaging over conjugations by $u$ projects matrices onto the multiplication subalgebra: its centralizer is that subalgebra, since $1,u$ form an integral basis. This averaging preserves $W$, and modulo differences of conjugates the original element equals its average, using the inverse of the order of $u$ modulo $m$. The average still has trace zero. Conjugation by $v$ is negation on trace-zero multiplications. As two is invertible on $W$, the claim follows. This proof does not require that $W$ be the full matrix space.

Squaring any inertia element at $q$ removes its possible scalar twist and gives an element of $W$ with trace-zero additive coordinate. Hence its image in an abelian $p$-quotient is trivial. But $p\mid q-1$ in the plus case, and the cyclic extension of degree $p$ inside $\mathbf Q(\mu_q)$ is totally ramified at $q$. This proves (1) in both cases.

## 2. Irreducibility at a different prime

At every coefficient place above $q$, the two-dimensional modular representation attached to $f$ is absolutely irreducible after reduction already on a decomposition group at $p$. Indeed by local compatibility and the unramified quadratic induction in §4 of the doubled-depth theorem, the two inertia characters have inverse wild restrictions of exact order $p^{2n-1}$. They remain distinct after reduction since $q\ne p$. Frobenius exchanges the two lines. One may see this on the local induced lattice, and independence of semisimplified reduction then gives the assertion for any lattice. This holds also at all conjugate embeddings of $f$.

By the weight-two modular abelian variety construction, the simple constituents of $A[q]$ over $\overline{\mathbf F}_q$ are these residual representations, with multiplicities. Explicitly, use an isogeny over $\mathbf Q$ at the rational Tate-module level, split by the coefficient embeddings over a large local field, and use independence of semisimplified reduction on the lattice. Thus no integral isogeny assertion is used. Each constituent has determinant the mod-$q$ cyclotomic character, using the covariant Tate module and the trivial nebentype.

The field $F$ is Galois. If $A(F)[q]$ were nonzero it would give a nonzero Galois submodule fixed by $G_F$. A simple constituent of this submodule would have determinant trivial on $G_F$, contradicting (1). This proves (2).
