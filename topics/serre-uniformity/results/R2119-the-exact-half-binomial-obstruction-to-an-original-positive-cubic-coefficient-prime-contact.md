# An exact half-binomial test for the tame CM companion on the equianharmonic fiber

**Proved.** For $p=3n+2>3$ prime let $\psi$ be the algebraic Hecke character of $A:y^2=x^3+1$ over $M=\mathbf Q(\sqrt{-3})$. Pass the normalized forms $h=\mathrm{AI}(\psi^{p-2})$, $g=\mathrm{AI}(\psi^3)$ to full level three by the analytic substitution $\tau/3$. Their weights are $p-1,4$ and their original level is nine: both exponents are $3\bmod6$, killing the cubic inertia at two and retaining the quadratic residue character above three. Reduce at $p$. On the full symplectic level-three curve,
$$
       h|_{j=0}\ne0\quad\Longleftrightarrow\quad
       \sum_{j=0}^{n}\binom{n+j}{j}^3\ne0\bmod p.                 \tag{1}
$$
If $h$ vanishes there, it has order exactly three at each of those tame points. Thus, by [nonvanishing of the simultaneous jet, (2)](R2119-nonvanishing-of-the-simultaneous-first-jet-scalar-on-the-true-cubic-quotient.md), every actual non-CM positive small-support point with $p>37$ and $p\mid J$ must give a **zero** sum in (1). This uses the actual quotient with its canonical marking; the order-three assertion about a tame form is not an order of vanishing on the bad-level component.

Use the Hesse pencil $x^3+y^3+z^3-3txyz=0$ on $\mathbf P^1$, with the standard cusp at $\infty$, three more at the roots of $\delta=t^3-1$, and $j=0$ at $t=0$. Its nine flex sections give the full-level moduli description. In the affine residue differential frame the Hodge bundle is $\mathcal O(1)$: the differential changes by the inverse factor when the cubic equation is rescaled, and the second chart uses the equation divided by $t$. The weight-$k$ polynomial has degree $k$ minus its order at infinity. Kodaira--Spencer sends the square of the frame to a nonzero constant times $dt/\delta$: this must be a nowhere zero affine frame for $\Omega^1(\mathrm{cusps})$ with logarithmic poles at the three finite cusps. See [M. Artebani and I. Dolgachev, *The Hesse pencil of plane cubic curves* (2009), §2](https://sites.lsa.umich.edu/idolga-new/wp-content/uploads/sites/1467/2024/08/hesse09.pdf#page=4).

The Hasse invariant $A(t)$ is, up to a unit constant, the coefficient of $(xyz)^{p-1}$ in the $(p-1)$st power of the defining cubic, by the Cartier operator on the residue differential. It retains exponents $p-1\bmod p$ in each variable, and the total degree leaves only this monomial. Thus we take
$$
 A(t)=\sum_{j=0}^{n}\frac{(p-1)!(-3t)^{p-1-3j}}{j!^3(p-1-3j)!}.
$$
In particular $A(0)=0$, $A'(0)\ne0$. In the affine frame the Katz operator on a weight-$k$ section $f$ is $c\delta(A f'+k A'f)$ with $c\ne0$. On the Igusa cover write $a^{p-1}=A$, differentiate $f/a^k$, apply inverse Kodaira--Spencer and multiply by $Aa^k$; use $-1/(p-1)=1$ in the residue field. The formula extends across the supersingular points. The nonzero weight-four cusp form $g$ is a constant times $\delta$ in this frame since it vanishes at all four cusps, and $\deg\mathcal O(4)=4$.

On ideal coefficients prime to $3p$ one has $N(\mathfrak a)^2\psi(\mathfrak a)^{p-2}=\overline{\psi(\mathfrak a)}^3\bmod p$, by inertia degree two and $\psi\bar\psi=N$. Summing over ideals removes the conjugation. Both sides have zero coefficients at multiples of three; the coefficients of $g$ at multiples of $p$ vanish modulo $p$ since $p$ is inert. The Fourier expansion principle and equality of weights give $\Theta^2 h=c'A^3g$ with $c'\ne0$ (the change of cusp variable contributes a unit). The intermediate weight is $2p$. Hence
$$
 W'=c'' A^2,\qquad W=\delta(Ah'-A'h),\qquad c''\ne0.             \tag{2}
$$

The full-level-three finite cuspidal type is the standard representation on the three partitions modulo constants, whose restriction to the special-linear side is a sum of the two cubic characters. Translation by one acts on $h(\tau/3)$ by a nontrivial cubic scalar: every nonzero Fourier coefficient has index $i=1\bmod3$ since all ideal norms prime to three have this residue. So the form spans one scalar character of $\mathrm{PSL}_2(\mathbf F_3)$, and the four points over $j=0$ have the same vanishing order. The cusp at $\infty$ has order one and $\deg h=p-2$. Its order-three stabilizer $t\mapsto\zeta_3t$ changes the affine frame by a constant (a unit on $\mathbf A^1$). Thus the exponents of $h$ are all $0\bmod3$, the residue class of its top degree. All exponents of $A$ are $1\bmod3$, so those of $W$ are $0\bmod3$. Its degree is at most $2p$; neither $p$ nor $2p$ is $0\bmod3$. Its derivative therefore determines it up to its constant. Since $W(1)=0$ and $W(0)=A'(0)h(0)$, formal antiderivation on monomials gives
$$
 A'(0)h(0)=-c''\int_0^1 A(t)^2dt.                                \tag{3}
$$
All denominators in this integral are units at $p$. If $h(0)=0$ its order is a positive multiple of three. An order of at least six would give $\operatorname{ord}_0 W'\ge5$, whereas $\operatorname{ord}_0 A^2=2$, proving the exact order assertion.

Write $A(t)=A'(0)tP(t^3)$. The ratio of adjacent coefficients of $P$ is $(i+2/3)^2/((i+1)(i+4/3))$ for $0\le i<n$. As $n=-2/3\bmod p$, $P$ is the reduction of the rational polynomial
$$
 P(x)=\sum_{i=0}^n\frac{(-n)_i^2}{(-2n)_i i!}x^i.
$$
Here $(a)_i$ is the rising factorial. The integral in (3) is a nonzero common factor times $\int_0^1P(x)^2dx$ by $x=t^3$. For $0\le k\le n$ one has
$$
 \int_0^1x^kP(x)dx=\frac{n!^2}{(2n)!}\frac{(2n+k+1)!k!}{(n+k+1)!^2}.
$$
Indeed $P(x)=\binom{2n}{n}^{-1}\sum_{i=0}^n\binom ni^2(1-x)^i$ by Vandermonde. Integrate the summands using $k!i!/(k+i+1)!$; the remaining terminating Vandermonde sum of $(-n)_i^2/((k+2)_i i!)$ equals $(k+2+n)_n/(k+2)_n$. Every factorial in the resulting moment formula has argument at most $3n+1=p-1$.

Multiply these moments by the coefficients of $P$ and sum over $k$. After removing the nonzero $k=0$ term as a common factor, this is
$$
 \sum_{k=0}^n\frac{(-n)_k^2(2n+2)_k}{(-2n)_k(n+2)_k^2}
       \equiv\sum_{k=0}^n\left(\frac{(-n)_k}{(n+2)_k}\right)^3\bmod p.
$$
The ratio equals $(-1)^k\binom{2n+1}{n-k}/\binom{2n+1}{n}$. Reverse the sum and use $2n+1=-n-1\bmod p$ to obtain (1). The complete alternating cube sum of the odd row $2n+1$ cancels by symmetry. Formula (1) uses exactly its first half.
