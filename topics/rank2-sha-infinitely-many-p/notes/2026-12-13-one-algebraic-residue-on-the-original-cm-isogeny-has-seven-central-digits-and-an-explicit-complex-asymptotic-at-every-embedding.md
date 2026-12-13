# One algebraic residue on the original CM isogeny has seven central digits and an explicit complex asymptotic at every embedding

On $E:y^2=x^3+B$, $B=225$, write $t=-x/y$, $dz=dx/(2y)$, and use the [original rational function $G$](2026-12-13-the-exact-symplectic-fourier-self-duality-of-the-original-elliptic-function-and-its-unit-at-every-nonzero-additive-frequency.md). Its flat expansion at $O$ is $G(z)=g_6 z^6+O(z^{12})$ with $g_6\ne0$. For a sufficiently large split $p=6m+1=\varpi\bar\varpi$ in $K=\mathbf Q(\sqrt{-3})$, put
$$
       H_p(\varpi)=\varpi^p\operatorname{Res}_{Z=O}
               \frac{G(Z)\,dz}{t([\varpi]Z)^p}.
$$
The residue of this algebraic differential lies in $K$. At the place $(\varpi)$ it satisfies
$$
       H_p(\varpi)\equiv \partial^{p-1}G(O)/(p-1)!
                                        \pmod{\varpi^7}.               \tag{1}
$$
A fixed integer $D>0$ makes $D^pH_p(\varpi)$ integral for all sufficiently large split $p$ and both markings. Thus $v_\varpi(H_p(\varpi))<4$ gives the [original whole-usual-primary finiteness implication](2026-12-13-one-fixed-power-series-and-its-prime-index-cubic-divisibility-test-for-the-whole-usual-primary-on-the-original-rank-two-curve.md).

There is also a relative asymptotic, including the phase. In either complex embedding apply the embedding to $g_6$ and $\varpi$ and put
$$
       z_c=\int_0^{(2B)^{-1/6}}\frac{dw}{\sqrt{1+Bw^6}} .
$$
Then
$$
 H_p(\varpi)=
   \frac{\sqrt3\,g_6 z_c^6}{2\sqrt{\pi_{\rm real}m}}\,
   \varpi^{p-7}\left(\frac{27B}{4}\right)^m(1+O_E(p^{-1})).         \tag{2}
$$
The actual residue is therefore nonzero for every sufficiently large split prime. Its valuation at $(\varpi)$ is finite, but (2) does not bound that valuation by three.

## The integral residue

In the flat coordinate $[\varpi]$ acts by $z\mapsto\varpi z$ and $t(z)/z=1+O(z^6)$ by the order-six symmetry. Write $t(z)/z=\sum a_jz^j$. Outside fixed places $(j+1)!a_j$ is integral: it is an invariant derivative of the integral parameter on the smooth formal curve. For $j\le p-1$ the factorial has valuation at most one, and for $6\le j<p-1$ it is a unit. It follows that $t(\varpi z)/(\varpi z)\equiv1\bmod\varpi^6$ through degree $p-1$. Its power $-p$ agrees with $1$ modulo $\varpi^7$ there. Since the flat coefficients of $G$ through that degree are integral at $\varpi$, taking $[z^{p-1}]$ proves (1).

In the integral Weierstrass parameter $t$ write $dz=g_0(t)dt$ with $g_0(0)=1$, and $t([\varpi]Z)=\varpi t V_\varpi(t)$. The residue is $[t^{p-1}]G(t)g_0(t)V_\varpi(t)^{-p}$. At every place away from $\varpi$ the series $V_\varpi$ is integral with constant one: $[\varpi]$ is an integral formal endomorphism, obtained by the integral Weierstrass group law from integers and the order-three coordinate automorphism. This argument works also at old places using that integral formal group. The expansion of $g_0$ is integral; the fixed algebraic rational-function expansion $G(t)$ has denominators through degree $n$ bounded by $D^{n+1}$ for one fixed integer $D$, by clearing the leading denominator in its rational expression and using the integral formal Weierstrass expansions of $x,y$. At $\varpi$ use (1). This proves the assertion about $D$.

## The six branches and their common contribution

Write $t=t(z)$ near $O$ and let $z(t)$ be its inverse. Substitution of the local parameter of the image of $[\varpi]$ gives the exact formula
$$
         H_p(\varpi)=\varpi^{p-1}[t^{6m}]\,G(z(t)/\varpi)z'(t).
$$
With $w=x^{-1/2}$ on the branch at $O$, one has $t=w/\sqrt{1+Bw^6}$ and $dz=dw/\sqrt{1+Bw^6}$. Introduce $u=Bw^6$ and $s=(27B/4)t^6$. The selected branch is determined by
$$
                 s=\frac{27u}{4(1+u)^3},\quad u(0)=0,\qquad
                 z'(t)=\frac{1+u}{1-2u}.
$$
It has a unique dominant singularity at $s=1$, reached at $u=1/2$. The other finite critical value of the rational map is zero at its infinite preimage; the selected zero branch is regular there. The selected inverse therefore continues to a disk of radius $1+\delta$ slit from $1$ along the positive real axis for a fixed small $\delta>0$. The primitive defining $z$ continues on this branch; the sixth power $z(t)^6$ is single valued, regular at zero and bounded up to both sides of a sufficiently short slit. Indeed $u=-1$ maps to infinity, $w$ stays bounded, and the integrand is regular at the limiting $u=1/2$.

Near that point,
$$
 u=\tfrac12-\tfrac{\sqrt3}{2}\sqrt{1-s}+O(1-s),\qquad
 z'(t)=\tfrac{\sqrt3}{2}(1-s)^{-1/2}+O(1).
$$
The six possible values of $z(t)$ above $s=1$ are the unit multiples of $z_c$ and $G$ is invariant under these units. The function $\varpi^6G(z(t)/\varpi)$ is bounded uniformly on a fixed indented disk about the selected branch, and its limiting value at $s=1$ is $g_6 z_c^6+O(|\varpi|^{-6})$. Its local expansion there is a convergent power series in $\sqrt{1-s}$ with uniform bounds. Multiplying by $z'(t)$ leaves the displayed inverse-square-root singularity. After subtracting that term and the regular constant, the remainder is $O(\sqrt{1-s})$ uniformly on the indented disk near $1$. Cauchy's coefficient estimate on the standard indented contour gives an $O(m^{-3/2})$ remainder; equivalently this is the square-root transfer theorem. The leading coefficient uses $[s^m](1-s)^{-1/2}=(\pi_{\rm real}m)^{-1/2}(1+O(1/m))$. Restoring the scale of $s$ and $\varpi^{p-7}$ proves (2).

More generally, any prescribed fixed precision can replace seven in (1) by choosing a fixed rational parameter $t_h(Z)=\sum_{j\le h}[t^j]z(t)\,t(Z)^j$ for $p>h+2$. It agrees with $z$ to order $h$ at the origin. The same factorial argument gives $t_h(\varpi z)/(\varpi z)\equiv1\bmod\varpi^h$ through degree $p-1$, and the power $-p$ gains a further digit. The simple ramification constants in (2) refer to the unmodified $t$.
