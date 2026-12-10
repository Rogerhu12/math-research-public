# A power saving for every cyclic interval and higher primitive of the original ordinary ray

Fix a good ordinary split prime $p>3$ in the physical degree-ninety comparison, $p=\pi\bar\pi$. For $N=p^h$ put $\rho=\pi^h$, $G_h=(\mathbf Z/N)^\times/\mu_{p-1}$ and $n=|G_h|=p^{h-1}$. Denote by $A_{h,S}$ the actual group row of [the opposite-ray normal basis](2026-12-10-the-integral-opposite-ray-normal-basis-and-the-exact-dual-fourier-law-for-the-physical-ordinary-ratio.md), with $S=C=s_{225}$ or $V=a_{5625}/a_{5625}(0)$. We prove at every complex embedding, uniformly in the initial point, chosen generator of $G_h$, and length at most $n$,
$$
 \left|\sum_{j\text{ in a cyclic interval}}
       \left(A_{h,S}(g^j)-\frac{\nu_{\pi,S}(1)}n\right)\right|
        \ll_p N^{5/12}(\log(2N))^{3/2}.                             \tag{1}
$$
Constants can depend on the fixed curve and old sections. The mean being removed is exactly zero for $C$. For the unique zero-mean solution $X_{h,r}$ of $(g-1)^rX=A_{h,C}$ on the cyclic row over characteristic zero, the sup norm satisfies
$$
 \|X_{h,1}\|_\infty\ll_p N^{5/12}(\log(2N))^{3/2},\qquad
 \|X_{h,r}\|_\infty\ll_{p,r} N^{r-1+5/12}(\log(2N))^{1/2}
                                      \quad (r\ge2).                 \tag{2}
$$
These are archimedean estimates on the unmodified rows, independent of the value of the central logarithmic derivative.

## The primitive sum on the opposite two-dimensional lattice

It suffices first to bound a primitive multiplicative Fourier evaluation $\widehat A_{\pi,S}(\chi)$ of conductor $N$ and $\chi$ tame-trivial. From [the exact opposite-ray transform](2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md), it is a scalar of absolute value $N^{-1/2}$ times the full primitive sum of the actual $S_{\bar\pi}$ values on $E_1[\bar\rho]$, with character $\chi$ in its original scalar index. Changing a generator introduces a factor of absolute value one. We work on this opposite line; switching the two markings gives the same proof. Write $\Lambda=\Omega_\infty\mathcal O_K$, $\mathcal O_K=\mathbf Z[\omega]$ with $\omega^2+\omega+1=0$. Use the lifts $\Omega_\infty z/\bar\rho$ for $z\in\mathcal O_K$ in a fixed fundamental parallelogram multiplied by $\bar\rho$. Each residue class modulo $\bar\rho$ occurs once, taking the parallelogram half-open. The torsion phase for these lifts is
$$
 S_{\bar\pi}(\Omega_\infty z/\bar\rho)
       =e_N(c\,Nz)\,S^*(\Omega_\infty z/\bar\rho),\qquad
 S^*(v)=e^{-90|v|^2/(2A_\Lambda)}S(v),                              \tag{3}
$$
where $Nz=z\bar z$ in the argument of $e_N(x)=\exp(2\pi_{\mathbf R}ix/N)$ denotes the norm of the lattice element, and $c$ is an integer modulo $N$ independent of $z$. Indeed the exponent in the sigma multiplier for a CM endomorphism fixing the whole torsion line is proportional to $|\Omega_\infty z/\bar\rho|^2$, with sign killed by $90$ and exponent prime to $N$ as in the Fourier comparison. Thus its formula for integer lifts extends with the quadratic norm $z\bar z$ to these particular lifts. The smooth function $S^*$ and its first real derivatives are bounded where its argument ranges. This use of a compact fundamental parallelogram does not require $S^*$ itself to be a scalar periodic function.

For $z=x+y\omega$, the multiplicative character has the form $\chi(x+\lambda_h y)$ with $\lambda_h$ the reduction of $\omega$ under $\mathcal O_K/\bar\rho\simeq\mathbf Z/N$; extend it by zero on nonunits. The norm in (3) is $x^2-xy+y^2$. The parallelogram has $O(\sqrt N)$ integer $y$ rows. For fixed $y$, the allowed $x$ form a consecutive interval of length at most $C_0\sqrt N$. On it the smooth weight in (3) has bounded sup norm and total variation bounded by a fixed constant, because a step in $x$ has length $|\Omega_\infty|/\sqrt N$ in the argument. Partial summation reduces every such row to the unweighted interval estimate below, including all prefixes. Global conjugacy changes the old section among finitely many choices, the generator by a unit and, if necessary, interchanges the two CM places. This leaves these bounds uniform in the embedding.

## One differencing step and a complete stationary-phase estimate

Let $I$ be any interval of length at most $C_0\sqrt N$, $b\in\mathbf Z_p$ arbitrary, and $F(x)$ an integral polynomial of degree at most two. Uniformly for primitive $\chi$ modulo $N$ we claim
$$
       \left|\sum_{x\in I}\chi(x+b)e_N(F(x))\right|
                         \ll_{p,C_0}N^{5/12}\sqrt{\log(2N)}.          \tag{4}
$$
The finitely many small $h$ can be absorbed in the fixed-$p$ constant. Put $s=\lfloor h/3\rfloor$ and take $H\asymp_p p^{h/6}$ so $H p^s\le p^{h/2}/p^2$ for large $h$. Apply van der Corput by the shifts $j p^s$, $1\le j\le H$. More explicitly extend the sequence by zero, average these translations and use Cauchy–Schwarz on the union of the translated intervals, of length $O_{C_0}(\sqrt N)$. Writing $L=C_1\sqrt N$ with fixed $C_1$ gives
$$
 |S_I|^2\ll_{C_0} L^2/H+
          (L/H)\sum_{j=1}^{H}
          \left|\sum_{x\in I\cap(I-jp^s)} a_{x+jp^s}\bar a_x\right|.
                                                                    \tag{5}
$$
For $d_0=jp^s$, let $v=v_p(d_0)$, $e=h-v$ and $q=p^e$. The permitted shifts give $e\ge h/2+1$ for large $h$. The difference of the two quadratic phases is linear with its nonconstant coefficient divisible by $d_0$. Its exponential hence has modulus $q$. On the unit classes put $X=x+b$; both factors are zero off these classes. Write $\chi(1+w)=e_N(\lambda\log(1+w))$ on $p\mathbf Z_p$, $\lambda\in\mathbf Z_p^\times$ since $\chi$ is primitive for $h\ge2$. Up to constants, the complete additive twists of the differenced sequence are sums modulo $q$ of
$$
      e_q\big(f(X)\big),\qquad
      f(X)=\lambda p^{-v}\log(1+d_0/X)+kX,\qquad X\in\mathbf Z_p^\times
$$
for varying integral $k$. The derivatives on each unit residue class give
$$
 f'(X)=k-\frac{\lambda(d_0/p^v)}{X(X+d_0)},\qquad
 f''(X)=\frac{\lambda(d_0/p^v)(2X+d_0)}{X^2(X+d_0)^2}.
$$
The second derivative is a unit. The first derivative has at most two roots modulo $p$ on the unit classes, and they lift uniquely to any higher precision. Taylor expansions about unit representatives have integral coefficients here: the original logarithm divided by $p^v$ has terms with coefficients $d_0^j/(jp^v)$ on the negative powers of $X$, all integral, and expansions of these powers are integral.

Each complete sum has absolute value at most $2\sqrt q$. For $e=2l$, sum first on $X=a+p^l y$. Additive orthogonality kills every $a\bmod p^l$ except the roots of $f'(a)=0\bmod p^l$, each of which contributes at most $p^l$. For $e=2l+1$, $l\ge1$, the analogous expansion first kills the classes except these same roots by summing the higher digits of $y$. The remaining last digit gives a quadratic Gauss sum with nonzero quadratic coefficient $f''(a)/2\bmod p$. The bound per root is $p^l\sqrt p$. This works for all the additive twists, including $k=0$. Finite Fourier completion of an interval modulo $q$ costs $O(\log(2q))$ by the geometric-sum bound for its Fourier coefficients. The length here is $O_{C_0}(q)$; any complete periods in it obey the same estimate. Consequently each correlation in (5) has size $\ll_{C_0}p^{(h-s)/2}\log(2N)$. The right side of (5) is $\ll_{p,C_0}N^{5/6}\log(2N)$, which proves (4).

Summing the rows, restoring the smooth weight and dividing by the actual Fourier factor $\sqrt N$ proves
$$
        |\widehat A_{\pi,S}(\chi)|
                        \ll_p N^{5/12}\sqrt{\log(2N)}                \tag{6}
$$
for the entire primitive character orbit. For a character of conductor $p^c$ with $2\le c<h$ its evaluation at level $h$ is exactly the evaluation at level $c$ by pushforward of the same physical row. Its bound in (6) may therefore be used with $p^c$ in place of $N$.

## Inverting on the true cyclic group

The additive Fourier coefficients of an indicator of an interval on a cyclic group of order $n$ have absolute-value sum $O(n\log(2n))$ in counting normalization. Finite Fourier inversion and (6) prove (1), with the trivial-character contribution precisely the removed mean. For (2) the multiplier on a nontrivial character indexed by $1\le j<n$ has absolute value $|e_n(j)-1|^{-r}$. The sum of these sizes is $O(n\log(2n))$ for $r=1$ and $O_r(n^r)$ for $r>1$. Division by $n$ in Fourier inversion and the same bound (6) give (2). These estimates concern the physical numerator or reference before convolution division; they place no lower bound on the complex size of a reference eigenvalue.
