# The divided CM Frobenius of the fixed square-root coordinate in the ordinary residue

Let $p=6k+1>5$ be a good split prime. The fixed oscillator curve here is $E_1:y^2=x^3+1$, with $w=x^{-1/2}=z+\cdots$ at its origin and $\omega=dz=dw/Y$ on $Y^2=1+w^6$, $Y(0)=1$. Write $t=w^6$, $d_i=\binom{-1/2}{i}$ and $H=\bar d_k\in\mathbf F_p^\times$. The original coefficient-$225$ residue in [the rational quotient, (1)–(3)](2026-12-10-the-complete-second-cartier-image-on-the-rational-quotient-of-the-native-ordinary-residue.md) uses
$$
 Q_p(t)=\sum_{\substack{0\le j\le3k\\j\ne k}}\binom{3k}{j}\frac{t^j}{6j+1},
 \qquad B=Y^{-p}Q_p(t).
$$
There is an exact description of this **whole polynomial** by the canonical CM Frobenius on $E_1$. Choose the CM generator $\pi$ inducing the $p$-power Frobenius on the reduction of $E_1$ in the marked ordinary place; $\pi\bar\pi=p$. The generator belongs to this coordinate curve. The usual primary group tested by the residue still belongs to $E_{225}$.

On the generic point of the good reduction of the double cover, take the lift $w_\pi$ modulo $\pi^2$ satisfying $w_\pi^2=x([\pi]P)^{-1}$ and $w_\pi\equiv w^p\bmod\pi$. This is unique there by étaleness of extracting this unit square root. Its divided difference is a rational function in characteristic $p$. We prove
$$
 \frac{w_\pi-w^p}{\pi}\ \bmod\pi
      =wQ_p(w^6)+\kappa_p w^p,\qquad
       \kappa_p=\frac{d_k-\bar\pi}{p}\bmod\pi .                     \tag{1}
$$
In the definition of $\kappa_p$, $d_k$ is the original rational binomial coefficient, before reduction. In particular $B$ in the native test is $Y^{-p}/w$ times the divided CM Frobenius after subtracting the one displayed term.

## Global degree and the differential

Work over the valuation ring of the marked split completion. The isogeny $[\pi]$ on the good elliptic model induces a degree-$p$ morphism on its quotient by $[-1]$, the projective line with coordinate $x$. Choose integral homogeneous degree-$p$ polynomials representing this morphism, whose resultant is a unit; this follows from the morphism on the good projective line and its degree-$p$ special fiber. After dehomogenizing they give $x([\pi]P)=A(x)/D(x)$. The reduced map is $x\mapsto x^p$, so after constant scaling $\bar A=x^p$ and $\bar D=1$. One may normalize $D(0)=1$. The poles at finite $x$ in characteristic zero are exactly the nonzero kernel pairs modulo sign, each with multiplicity two, and $x=0$ is not among them since it corresponds to nonzero three-torsion. Therefore $D=S(x)^2$, where $\deg S=(p-1)/2$, $S(0)=1$. The set of pairs is Galois invariant, so the polynomial with this normalization belongs to the base field. It is integral by multiplicativity of Gauss valuation applied to its square. Its reduction is identically one. It follows that
$$
 \Delta x=\frac{x([\pi]P)-x^p}{\pi}\bmod\pi
       =\overline{\frac{A-x^p}{\pi}}
                -2x^p\overline{\frac{S-1}{\pi}}
$$
is a polynomial of degree at most $(3p-1)/2$. Its constant term is zero: the two points with $x=0$ are permuted by $[\pi]$ and the scalar reduction has the same property. Linearizing the inverse square root on the double cover gives
$$
              \Delta w=\frac{w_\pi-w^p}{\pi}\bmod\pi
                         =-\tfrac12 w^{3p}\Delta x .
$$
Consequently $\Delta w\in\mathbf F_p[w]$, with exponents between $1$ and $3p-2$. It has rotation weight one: $[\pi]$ commutes with each sixth-root rotation, and $p\equiv1\bmod6$.

The identity $[\pi]^*\omega=\pi\omega$ gives $dw_\pi/\pi=(Y_\pi/Y)dw$, where $Y_\pi$ reduces to $Y^p$. Hence
$$
         d\Delta w=\big(Y^{p-1}-\overline{\bar\pi}\,w^{p-1}\big)\,dw
                   =\big((1+w^6)^{3k}-H w^{p-1}\big)\,dw .
$$
Here $\overline{\bar\pi}=H$: the Verschiebung on the invariant differential is the ordinary Hasse invariant, which is $d_k$ for this Néron frame. It also follows by taking the $w^{p-1}$ coefficient in this polynomial derivative. The right side is precisely $d(wQ_p(w^6))$. A polynomial of degree at most $3p-2$ that has derivative zero and rotation weight one must be a scalar multiple of $w^p$, since its only other possible exponents divisible by $p$ have the wrong rotation weight. This already determines the difference in (1) up to the one scalar.

## The coefficient at the missing degree

Use the origin branch of the characteristic-zero formal map; it reduces to the same $w^p$ and has $z(w_\pi)=\pi z(w)$, where $z(w)=\sum_{i\ge0}d_iw^{6i+1}/(6i+1)$. The coefficients of $z$ and its inverse below degree $p$ are integral, from invertibility of its linear term. Their degree-$p$ coefficients have valuation at least $-1$. In $w_\pi=z^{-1}(\pi z(w))$, only the linear term of the inverse contributes to the degree-$p$ coefficient modulo $\pi^2$. In a higher power $(\pi z)^j$, $2\le j<p$, the coefficient of degree $p$ cannot use the nonintegral degree-$p$ coefficient of $z$ since each remaining factor has positive degree. The term $j=p$ is divisible by $\pi^{p-1}$ even after the possible inverse-series denominator. Therefore
$$
               [w^p]w_\pi\equiv \pi d_k/p \pmod{\pi^2}.
$$
This comparison uses the formal coordinate of the actual good morphism at $O$. Its reduction is the Frobenius on the formal disk. It agrees with the generic inverse-square-root calculation on the punctured disk, where the sign is determined by $w_\pi\equiv w^p$. Subtracting $1$ from the last displayed coefficient and dividing by $\pi$ gives the stated integral $\kappa_p$, proving (1).

This identifies the ordinary primitive in the native trace as a canonical divided operation on fixed elliptic coordinates, including the constant needed to impose the missing angular coefficient. It does not remove the second, logarithmic operation in that trace, or prove nonvanishing of its complete residue at infinitely many primes.
