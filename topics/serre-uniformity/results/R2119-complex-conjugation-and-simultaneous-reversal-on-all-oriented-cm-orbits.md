# Complex conjugation and simultaneous reversal on all oriented CM orbits

**Theorem (proved).** Let $n>1$ be odd. At every $\ell^r\parallel n$ take an unramified nonsplit Cartan of full units, and let $X$ be the modular curve over $\mathbf Q$ for the product of these Cartans. Let $w$ reverse the orientations **simultaneously** at all the primes. Take a finite Galois field $k/\mathbf Q$ satisfying either condition:

* complex conjugation $c$ is central in its Galois group and $k$ is unramified at all primes of $n$,
* $k$ is abelian and every inertia group at a prime of $n$ has odd order.

On the group of divisors over $k$ supported on CM points and cusps of $X$ one has
$$
                                  c=w .                            \tag{1}
$$
There is no restriction on the CM order, even at the level primes. The equality is on closed-point orbits. It need not identify complex conjugation and reversal on individual geometric CM points.

Let $K$ be imaginary quadratic unramified at $n$ with character $\varepsilon$, and let $Y=X^{w,\varepsilon}$ be the twist by simultaneous reversal. On the corresponding divisors on $Y$ one has $c=1$. In particular the residue field of every CM point on $Y$ contains **no CM subfield unramified above $n$**, and likewise for cusps. Here CM subfields need not be abelian.

For a rational function $f\in k(X)^\times$ with divisor supported on the indicated set and $c$ nontrivial on $k$, a constant normalization gives $f^c=w^* f$. For example take $k=K$ and any actual oriented point $P\in X(K)$ with $P^c=wP$. After normalization $f(P)\in\mathbf Q$ whenever defined. In particular the ratio $f(P)^c/f(P)$ is constant before normalization away from zeros and poles. On $X$ the rational degree-zero traces of these divisors over any totally real Galois $k$ unramified at $n$ are annihilated by $1-w$ already as divisors, hence also on the Jacobian.

## 1. Integral local conjugators

A geometric Cartan marking on an elliptic curve at $\ell^r$ is the choice on torsion of a traceless operator
$$
              T=\begin{pmatrix}a&b\\c_1&-a\end{pmatrix},
                    \qquad T^2=\nu I
$$
with fixed nonsquare unit $\nu$ modulo $\ell$, lifted as a fixed unit modulo $\ell^r$. This is one conjugacy class with the prescribed Cartan as stabilizer, since any primitive vector and its $T$-image form a basis. The bar automorphism on the unramified algebra takes $T$ to $-T$. For a coarse point the marking is taken up to automorphisms of the elliptic curve.

For **any** imaginary quadratic order $\mathcal O$, at an odd $\ell$ write
$$
       \mathcal O_\ell=\mathbf Z_\ell+\mathbf Z_\ell\theta,\qquad
                      \bar\theta=-\theta,\quad \theta^2=d .
$$
Subtract half the trace of a basis generator. The element $d$ is allowed to be a nonunit. In the basis $1,\theta$ seek a unit $x=u+v\theta$ for which $x$ times the bar involution conjugates $T$ to $-T$. Its matrix is
$$
                    \begin{pmatrix}u&-dv\\v&-u\end{pmatrix}.
$$
By the trace identity for traceless two-by-two matrices the required anticommutation is exactly
$$
                    2au+(b-dc_1)v=0\bmod\ell^r.                   \tag{2}
$$
If both coefficients are zero modulo $\ell^r$, take $x=1$. Otherwise let their common valuation (minimum) be $s<r$. Take lifts and set
$$
                    (u,v)=\ell^{-s}(b-dc_1,-2a).
$$
This is primitive and solves (2). If $d$ is nonsquare modulo $\ell$ and a unit, its norm $u^2-dv^2$ is a unit by anisotropy. If $\ell\mid d$, then $b$ is a unit by $a^2+bc_1=\nu$, and $s=0$, proving the same. If $d$ is a nonzero square modulo $\ell$, the identity
$$
                 (b-dc_1)^2-4da^2=(b+dc_1)^2-4d\nu
                             \pmod{\ell^r}
$$
shows the numerator on the left is a unit. Thus $s=0$ and the assertion holds in all cases. This includes the situation of a marking coinciding with the CM algebra to some, but not all, of the specified depth.

## 2. Realizing the conjugators while fixing the coefficients

Use the main theorem of complex multiplication in its finite-idelic form for elliptic curves with modular markings, i.e. Shimura reciprocity. Recall the precise input. The conjugates of a CM elliptic curve with order $\mathcal O$ include the principal lattice $\mathbf C/\mathcal O$. At that lattice an idele supported at a level prime and belonging there to $\mathcal O_\ell^\times$ fixes the lattice and acts on the marking by multiplication by that unit, up to inversion according to the Artin convention. We may invert the chosen idele. This statement uses **order** units at the conductor primes: they preserve the local lattice itself, so the marked version of reciprocity applies without requiring a maximal order. See [Gee, *Class invariants by Shimura's reciprocity law*](https://numdam.org/item/JTNB_1999__11_1_45_0/) for the modular function formulation. Equivalently in the adelic description the idele acts by multiplication on the finite lattice with its marking.

First move the underlying CM curve to the principal lattice. There complex conjugation acts by the bar involution. Apply the local units of §1 after this involution. They can be realized by a product of inertia lifts over the CM field at the level primes: local reciprocity on units maps to inertia in its abelianization, and the action on CM modular points over the CM field factors through that abelianization. In the first case on $k$ these lifts act trivially, since inertia over the CM field maps into the corresponding rational inertia.

In the second case let $x$ be one such local unit and let $t=N(x)\in\mathbf Z_\ell^\times$. By functoriality of Artin reciprocity its effect on $k$ is given by $t$ (or its inverse with the opposite convention). Multiplication of $x$ by a rational local unit does not change conjugation of the marking. Replace $x$ by $xt^j$, choosing $1+2j$ divisible by the odd order of the image of $t$ in the local inertia of $k$. This kills the effect on $k$. This also works at split primes, using the product norm and the two local components.

We have constructed a Galois element taking the marked point to its reverse and restricting on $k$ to complex conjugation. Conjugating the whole construction back from the principal lattice preserves the restriction to $k$ by centrality, and preserves the reversal since $w$ is rational. This proves the equality on each CM orbit.

For the cusps one can use primitive vectors in the unramified quadratic algebra and the determinant component $d_0$ of the full marking. The quotient label is $N(v)/d_0$ in $(\mathbf Z/n)^\times$: a primitive vector is a unit at every factor, and Cartan multiplication changes the component by its norm. In full-level cusp coordinates Galois with cyclotomic value $t$ acts by $(v,d_0)\mapsto(tv,td_0)$, so conjugation negates the label. The simultaneous bar operation fixes the norm and changes the determinant component by $-1$, also negating the label. This proves (1).

## 3. Consequences of descent

For the twisted curve carry out §2 with $kK$ in place of $k$, which still satisfies the corresponding hypothesis. The element constructed there reverses the original point and is nontrivial on $K$. Thus it fixes the twisted point and acts by $c$ on $k$, proving the twisted statement. If its residue field contained a CM subfield unramified at the level, take $k$ the normal closure of that subfield. This remains unramified at the level and has central nontrivial conjugation, since it is the compositum of conjugate CM fields on each of which conjugation acts intrinsically. An element fixing the point fixes its residue field pointwise, a contradiction.

Finally (1) implies $f^c/(w^*f)$ has zero divisor, hence is a constant. The constant has norm one down to the fixed field of $c$ by applying $c$ twice and using commutation. Hilbert 90 supplies the asserted scaling. If $c$ is trivial on $k$, the constant can instead be either sign, so this last normalization is only asserted for nontrivial $c$. The argument treats simultaneous reversal at this Cartan level. Additional auxiliary markings can alter its orbit calculation.
