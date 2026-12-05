# R39. Two fixed Katz samplings give a nonzero determinant for the original two characters

**Proved intermediate calculation.** At every sufficiently large good Gaussian split study prime $p$, two fixed weights $2,4$ give a genuinely nonsingular characteristic-zero matrix for the **same** measure normalization on $E_{137}$ and $E_{219}$. Each complex absolute value of its algebraic determinant is comparable to $p^3$. At the original local place the determinant has valuation at least $5$ unconditionally, at least $7$ if both original two-digit CLS tests fail, and at least $9$ if both usual primary groups are infinite. The difference between archimedean and local sizes does not prove the required horizontal nonvanishing.

Use [053b R6 (2),(6),(7)](../../Astra-ShaPair-053b0974-20261205/results/R6-first-division-moment-formula.md), with $p=\pi\bar\pi$, $\pi$ connected, $m=p-1$, a **common** formal isomorphism and period $\Omega$ on $E_1$, its $T=\iota(\xi-1)$, the same primitive root $\xi$, and the Teichmüller character $\omega$. For fixed $j\ge2$, $j<m$, let
$$
 B_{j,d}=\Omega^{-j} M_{j,d}
       =\frac{\mathcal G_j}{p}\sum_{t\ne0}\omega(t)^j
                 (\partial^j f_d)([t]T),\qquad
 \mathcal G_j=\sum_{a\ne0}\omega(a)^{-j}\xi^{-a}.
$$
The source is the full signed Robert logarithmic derivative and $M_{j,d}$ is the unit-disk moment $\int(x/\omega(\bar x))^j\,d\mu_d$. R6 (2) follows for every such $j$ by the same additive Fourier indicator for each residue disk; $j<m$ is enough for the $t=0$ term to vanish. This extends its stated range to $j=4,5$ without changing any local data.

### The fixed-weight cross ratio at every complex embedding

At a chosen complex embedding write $T=\beta u/\pi$ as in R6, with real lattice period $\beta$ and fixed $\lambda=(1+i)^3$. Differentiating the full even sum in R6 (6) combines its two orientations with factor $-4(-1)^j j!$ since $(a,t)\mapsto(-a,-t)$ contributes the other parity sign. The same CRT as in R6 (7), independently for each old conductor, gives exactly
$$
 B_{j,d}=-4(-1)^j j!\frac{\mathcal G_j}{p}
       \left(\frac{d\bar\lambda\pi}{\beta}\right)^{j+1}
       \left(\frac pd\right)\omega(d\bar\lambda u)^{-j} L_{j,d},
 \quad
 L_{j,d}=\sum_{\substack{a\ {\rm primary}\\(a,d\pi)=1}}
             (Na/d)\,\omega(a\bmod\pi)^j a^{-(j+1)} .
$$
Here $(Na/d)$ is the Jacobi symbol. Since $j+1>2$, this is an absolutely convergent Gaussian ideal Euler product, including the omission of the dyadic prime implicit in the primary representatives. The absolute value of a local term inside each Euler denominator is at most $(N\mathfrak q)^{-(j+1)/2}$. Thus
$$
 U_j^{-1}\le |L_{j,d}|\le U_j,\qquad
 U_j=(1-2^{-(j+1)/2})\zeta((j+1)/2)L((j+1)/2,\chi_{-4}).
$$
The lower bound uses $(1+x)^{-1}\ge1-x$. The same bounds hold at every complex embedding, which may change the faithful character, the chosen Gaussian prime and the old signs as in R6. In particular $|B_{j,d}|\asymp_{d,j}p^{j/2}$ because $|\mathcal G_j|=\sqrt p$.

For $j=2,k=4$ define
$$
 R_{j,k}=\frac{B_{j,137}B_{k,219}}{B_{k,137}B_{j,219}},\qquad
 D_{j,k}=B_{j,137}B_{k,219}-B_{k,137}B_{j,219}.
$$
The displayed Euler formula gives
$$
 R_{j,k}=(219/137)^{k-j}\omega(137/219)^{k-j}
           \frac{L_{j,137}L_{k,219}}{L_{k,137}L_{j,219}} .
$$
The differential period, both Gauss sums, factorials, $\bar\lambda,\pi,u$ and both old quadratic signs cancel. The power comes from the actual conductors $d^{j+1}$. Consequently
$$
     |\sigma R_{2,4}|\ge \frac{(219/137)^2}{(U_2U_4)^2}
          >\left(\frac{21900}{21783}\right)^2>1
$$
at every complex embedding $\sigma$. The same lower bound separates the sizes of the two terms in the determinant uniformly, proving $|\sigma D_{2,4}|\asymp p^3$ and in particular $D_{2,4}\ne0$.

Here is a rational certification of the constants. For $s=h+1/2$ with $h=1,2$, bound $\zeta(s)$ above by its first eight terms plus $8^{1-s}/(s-1)$, and its alternating beta factor above by its first five terms through $9^{-s}$. In the following exact arithmetic bounds $a(n)\le n^{-s}<b(n)$ follow by integer squaring, including $n=1$. The list entries are $\lfloor10^6/\sqrt n\rfloor$.
~~~python
from fractions import Fraction as Q
lo = [0,1000000,707106,577350,500000,447213,408248,377964,353553,333333]
for n in range(1,10):
    assert n*lo[n]**2 <= 10**12 < n*(lo[n]+1)**2
for h, bound in [(1,Q(3,2)), (2,Q(53,50))]:
    def a(n): return Q(lo[n], 10**6*n**h)
    def b(n): return Q(lo[n]+1, 10**6*n**h)
    z = sum(b(n) for n in range(1,9)) + Q(16,2*h-1)*b(8)
    beta = b(1)-a(3)+b(5)-a(7)+b(9)
    assert (1-a(2))*z*beta < bound
~~~
Thus $U_2U_4<(3/2)(53/50)=159/100<219/137$. Alternatively $j=3,k=5$ gives a determinant of size $\asymp p^4$ with simpler bounds: $U_3<5/4$, $U_5<35/32$ by $\zeta(2)<5/3$, $\zeta(3)<5/4$ and $L(s,\chi_{-4})<1$.

### Three different hypotheses at the same selected place

Normalize $v_\pi(\pi)=v_\pi(p)=1$; the period $\Omega$ is a unit in the unramified coefficient ring. Let $I_{h,d}=\int_{\mathbf Z_p^\times}(\log_p x)^h\,d\mu_d$. Then $I_{h,d}\in p^h\mathcal O$ and $I_{0,d}=I_{1,d}=0$ by R6 (5). For the fixed weights $j,k$ the uniform logarithmic expansion gives the following.

* **Unconditionally**, $M_{j,d}\equiv j^2 I_{2,d}/2\bmod p^3$. The determinant of the two leading columns is zero. Since all entries lie in $p^2$, $v_\pi(D_{j,k})\ge5$.
* **If both original CLS tests fail**, $v_p(c_p(d))\ge4$ for both curves, hence $M_{m,d}\equiv0\bmod p^4$ by R6 (4). Eliminating $I_{2,d}$ from $M_{l,d}\equiv l^2 I_{2,d}/2+l^3 I_{3,d}/6\bmod p^4$, for $l=j,k,m$, gives the same polynomial $l^2(l-m)/6$ times $I_{3,d}$ in both rows. Each entry is in $p^3$, and the leading determinant vanishes. Hence $v_\pi(D_{j,k})\ge7$.
* **If both actual usual primary groups are infinite**, the first four logarithmic moments through $I_{3,d}$ vanish exactly for each row by [93e R24, final section](../../Astra-ShaPair-93e06dda-20261205/results/R24-uniform-complex-sizes-and-degree-of-the-original-centered-trace.md). Then $M_{j,d}\equiv j^4 I_{4,d}/24\bmod p^5$. Each entry is in $p^4$, again with proportional leading columns. This gives $v_\pi(D_{j,k})\ge9$.

These estimates allow higher vanishing and require no division by an unknown moment. The determinant of the $M$-matrix is exactly $\Omega^{j+k}D_{j,k}$. In the middle case if both $I_{3,d}$ have valuation exactly $3$, the actual $R_{2,4}$ is a unit congruent to $1$ modulo $\pi$. Its complex separation from $1$ still holds.

For completeness the field of the even-weight ratio is contained in $K(\mu_{m/2})$, $K=\mathbf Q(i)$. One can first keep the full fixed old field as in R6 (10). An automorphism over $K$ acts on $E[d\bar\lambda]$ by a CM scalar which is $1\bmod\bar\lambda$: $E[\bar\lambda]$ is rational over $K$ (the four two-torsion points and the four points with $x=\pm i$ and coordinates in $K$ give its eight points; the latter four double to $(0,0)$, which is killed by $1+i$). Thus on each complete old row the automorphism only multiplies $f_d$ by its own norm-Jacobi sign. On the division frame and $\xi$ it sends $T\mapsto[a]T$, $\xi\mapsto\xi^b$; if it fixes $\mu_{m/2}$, the weights $2,4$ are fixed and reindexing multiplies $B_{l,d}$ by this old sign times $\omega(b/a)^l$. Both cancel in $R_{2,4}$. This removes the old and first-division fields, not the remaining character field. The selected $p$ splits completely in the latter cyclotomic extension. The valuation statement above concerns its one embedding giving the **actual** Teichmüller character, whereas another embedding changes the multiplicative weight at that place. The fixed-weight cross determinant gives a nontrivial genuine two-character constraint and no uniform upper valuation bound at the selected place.
