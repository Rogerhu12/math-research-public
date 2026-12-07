# A complete degree-26 test of the isolated rank-zero logarithm

On $y^2=x^3+1$ put $\delta=\sqrt{-3}$, $\sigma(z)=z+O(z^7)$ and $H(z)=\sigma(z)^2x(z)$, using $x=\wp$ and $\wp'^2=4(x^3+1)$. Write $\gamma=(7+\delta)/2$, of norm $13$, and $\lambda=2+\delta$, of norm $7$. The function
$$
D_{13}(z)=H(\gamma z)-H(\bar\gamma z)
$$
has zero value at the origin. On the good split ray with $H$ bounded and its unit mass nonzero, its unit Mellin transform is
$$
(\langle\gamma\rangle^s-\langle\bar\gamma\rangle^s)\int_{\mathbb Z_p^\times}\langle x\rangle^s\,d\nu_H(x).
$$
Here $p\nmid 6\cdot13$ and scalar endomorphisms are taken at the chosen $p$-adic CM embedding. The first derivative is nonzero: $\gamma/\bar\gamma$ is a $p$-adic unit and cannot be a root of unity, since its valuations at the two primes above $13$ are opposite. This note determines the complete compact-angle space in which this logarithm occurs.

## The five eigenvectors

Use the basis $e_j=\sigma^{26}x^{1+3j}$, $0\le j\le4$, of even sections of trivial $\mu_6$-weight. The R300 unnormalized isogeny trace $\mathcal M_\lambda$ has the eigenvectors below. Each row gives the eigenvalue divided by $-\lambda$ followed by the five coefficients.

| relative eigenvalue | coefficients |
|---|---|
| $1$ | $(16/7,12/7,3/7,1,0)$ |
| $1$ | $(4992/7,-7904/7,-7800/7,0,1)$ |
| $-1$ | $(-128,-32,888,64,1)$ |
| $\omega=(-1+\delta)/2$ | $(256,1120,96,-38,1)$ |
| $-\omega$ | $(-1280,-1760,-1056,154,1)$ |

There are five independent rows: the last three eigenvalues are distinct from each other and from $1$, and the first two rows have different orders at the origin. The mass (value at the origin) is the last coordinate. The three simple lines therefore all have nonzero mass. The two old vectors $H(\gamma z)$ and $H(\bar\gamma z)$ form the repeated eigenplane. Indeed the isogeny diagram commutes with $\lambda$ and $\bar\lambda$ on every sheet, as $13$ and $7$ are relatively prime. In the sigma frame the ratios $r_a(z)=\sigma(az)/\sigma(z)^{N(a)}$ obey $r_a(cz)r_c(z)^{N(a)}=r_c(az)r_a(z)^{N(c)}$. Substitution in the full fiber trace gives $\mathcal M_\lambda^{(26)} H(a z)=(\mathcal M_\lambda^{(2)} H)(a z)$ for $a=\gamma,\bar\gamma$. Direct substitution at degree two gives $\mathcal M_\lambda H=-\lambda H$. The two pullbacks have common value $1$ and different $z^6$ coefficients. Thus their difference spans the whole common kernel of evaluation and all of its iterates by the Hecke operator. In this normalization $D_{13}$ is a nonzero scalar times $\sigma^{26}x(X+1)(7X^2-4X+16)/7$, where $X=x^3$.

At $13$ the two $13$-isogeny kernels are precisely the two invariant axes of the split torus acting on $E[13]$. Their two pullback maps intertwine the torus of the degree-two line and the degree-26 line under the usual norm scaling. Equivalently they give the constant and the origin vector in the one-variable finite Schrödinger model; both have the same diagonal (Weil-splitting) character. In particular the nonzero unit logarithm of $D_{13}$ occurs on the old repeated plane. The relative compact torus action has no additional zero-mass eigenline in this block. This calculation concerns the degree-26 source; the identity of the univariate transforms does not invert multiplication by $H(2z)$ in the degree-34 arithmetic derivative.

## Reproducible fiber computation

Let $a=(2+6\delta)/7$, $V=x^3-a$, and
$$
 N_a=x^6+(28a+12)x^3+7a^2+24a,\qquad x(\lambda w)=\frac{x(w)N_a(x(w))}{\lambda^2V(x(w))^2}.
$$
These data follow either by Vélu's formula or by substituting $\lambda=2+\delta$ in the addition law. In the rigidified sigma frame $r_\lambda=\lambda V$. For fixed $x(\lambda w)=t$ write $f=xN_a-t\lambda^2 V^2$. The conjugate data give $x_b=x(\bar\lambda w)$ and $u=\bar\lambda\bar V/(\lambda V)$. The coefficient of $x^6$ in $((u^{26}x_b^{1+3j})f')\bmod f$ is the sum of the given rational expression over all seven roots. This is the elementary trace identity for the monic polynomial $f$ and uses all seven sheets. The images of $e_j$ have the same known five monomials, since $\lambda$ is prime to $26$ and its full trace preserves degree and $\mu_6$-weight. Distinct nonzero targets $t=1,\dots,6$ with distinct cubes distinguish the coefficient polynomials by the Vandermonde determinant. The accompanying standalone Node.js script checks every entry over $\mathbb Q(\delta)$; it was also executed in the JavaScript research runtime.

[Exact arithmetic script](../scripts/check_degree26_split_thirteen_theta.mjs)
