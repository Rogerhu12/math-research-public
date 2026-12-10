# The two-dimensional ordinary ray bound from the two conjugate translation lattices

Let $E_1=\mathbf C/\Omega_\infty\mathcal O_K$, $\delta=\sqrt{-3}$ with positive imaginary part, and use $S=C=s_{225}$ or $S=V=a_{5625}/a_{5625}(0)$ with the actual reduced degree $d=90$ frame. Suppose $p=\pi\bar\pi$ is a sufficiently large good ordinary split prime, $h\ge2$ and $N=p^h$. For a native tame-trivial primitive character $\chi$ of conductor $N$, the physical multiplicative Fourier evaluation satisfies the uniform bound
$$
           |\widehat A_{\pi,S}(\chi)|
             \ll p^{s/2}+p^{(h-s)/4},\qquad 1\le s<h.               \tag{1}
$$
The implicit constant depends only on the finite set of original complex sections. In particular at the first wild layer $h=2$ the bound is $O(\sqrt p)$. For $h\ge3$ take $s=\lfloor h/3\rfloor$, giving $O(p^{(h\bmod3)/12}N^{1/6})$. The exponent $1/6$ has an absolute implicit constant when $3\mid h$. The same bounds hold at all complex embeddings.

For fixed $p$, the [cyclic interval and higher primitive estimates](2026-12-10-a-power-saving-for-every-cyclic-interval-and-higher-primitive-of-the-original-ordinary-ray.md) improve to
$$
  O_p(N^{1/6}\log(2N)) \quad\text{for cyclic intervals after the mean
  and for the first zero-mean primitive},\qquad
  O_{p,r}(N^{r-1+1/6})\quad(r\ge2)                                  \tag{2}
$$
for the actual zero-mean $r$th primitive of $A_{h,C}$. These estimates bound the unmodified numerator and the reference separately. They do not bound the reciprocal of an individual reference eigenvalue.

## The correlation with its actual frequency

By the [opposite-ray Weyl identity](2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md), the absolute value to be bounded is $N^{-1/2}$ times the complete multiplicative twist of the original physical theta values on a cyclic CM ray of length $N$. Relabel its generator if necessary; this costs one character of absolute value one. In this proof denote the generator of the ray ideal by $\rho$, equal to either $\pi^h$ or $\bar\pi^h$ according to the marking, and write $\rho=\varpi^h$. Parameterize the torus in units of $\Omega_\infty$, with lattice $\mathcal O_K$ and $A_0=\sqrt3/(2\pi_{\mathbf R})$. Denote $S^*(\Omega_\infty z)$ by $V(z)$ just in the proof of the correlation (the letter here denotes the normalized smooth form of whichever physical section was chosen). Its quasi-period is
$$
           V(z+\lambda)
            = \exp\{d(\bar\lambda z-\lambda\bar z)/(2A_0)\}\,V(z)
                    \quad(\lambda\in\mathcal O_K)
$$
since $d$ is even. On the original cyclic group the actual values are
$$
 U_x=e_N(c_h x^2)V(x/\rho),\qquad
                2c_h\equiv-d/\delta\pmod\rho,\qquad x\in\mathbf Z/N .
                                                                    \tag{3}
$$
For either ray this follows from the sigma multiplier with $b\equiv1\bmod\rho$, $\bar b\equiv0\bmod\rho$; reversing the chosen complex orientation reverses the corresponding pairing throughout. The product in (3) is a function on the finite group. Individual complex lifts in it need not be bounded.

For a class $t\in\mathbf Z/N$ choose the unique $R_t$ in a fixed half-open fundamental parallelogram for $\rho\mathcal O_K$ with $R_t\equiv t\bmod\rho$. Thus $t/\rho=z_t+\lambda_t$ with $z_t=R_t/\rho$ in a fixed compact set and $\lambda_t=(t-R_t)/\rho\in\mathcal O_K$. Define a genuine smooth periodic kernel on the torus by
$$
          J_{z_t}(z)=
             e^{-d(\bar z z_t-z\bar z_t)/(2A_0)}V(z+z_t)\overline{V(z)} .
$$
The quasi-periods cancel exactly. For its Fourier modes use $e_m(z)=\exp((\bar m z-m\bar z)/A_0)$, $m\in\mathcal O_K$; these give the full dual lattice by the principal alternating form. If $c_m(z_t)$ are the Fourier coefficients, there is a fixed summable majorant $b_m$ for $|c_m(z_t)|$, uniformly in the shifts. This follows by integration by parts in two torus variables with any fixed number greater than two of bounded derivatives, since $z_t$ remains in a compact set.

Substituting (3) and this Fourier expansion into $U_{x+t}\overline{U_x}$ gives, up to a common factor of absolute value one independent of $x$, the modes $c_m(z_t)e_N(k_{t,m}x)$, where
$$
 k_{t,m}=2c_ht
          +\frac{d(\bar\lambda_t\bar\rho-\lambda_t\rho)
                         +\bar m\bar\rho-m\rho}{\delta}\pmod N .
$$
In fact the phases linear in $x$ contributed by the two smooth frame shifts add to $d(\bar\lambda_t/\rho-\lambda_t/\bar\rho)x/A_0$. The remaining $2c_htx$ comes from the coherent torsion factor. Reducing modulo $\rho$ and using $\bar\lambda_t\bar\rho=t-\bar R_t$ gives
$$
                         \delta k_{t,m}\equiv
                                   \bar m\bar\rho-d\bar R_t\pmod\rho. \tag{4}
$$
In particular the frequency uses the opposite conjugate of the small representative $R_t$.

## Averaging all shifts in a CM subgroup

Let $f(x)=\chi(x)U_x$, with $\chi$ extended by zero off the units, and $H=p^s\mathbf Z/N$. Cauchy–Schwarz applied after averaging all translations in $H$ gives
$$
 \left|\frac1N\sum_x f(x)\right|^2
  \le \frac1{|H|}\sum_{t\in H}\frac1N\sum_x
                                       f(x+t)\overline{f(x)} .
$$
The $t=0$ term before division by $|H|$ is bounded absolutely, since $|V|$ is periodic and bounded. For $t\ne0$ put $v=v_p(t)$ and $e=h-v$. The multiplier $\chi(x+t)\bar\chi(x)$ on a unit $x$ is $\chi(1+t/x)$ and depends only on $x\bmod p^e$. The corresponding complete sum twisted by $e_N(kx)$ vanishes unless $p^v\mid k$. If this holds and $e\ge2$, the normalized sum has absolute value at most $2p^{-e/2}$. Indeed in modulus $p^e$ its phase is
$$
 \lambda p^{-v}\log(1+t/x)+(k/p^v)x,\qquad \lambda\in\mathbf Z_p^\times.
$$
On each unit class its second derivative is a unit, and its first derivative modulo $p$ has at most two zeros since it is a constant minus a nonzero scalar over $x^2$. The even and odd stationary-phase sums, including the last quadratic Gauss sum in odd modulus exponent, are given in the [one-dimensional interval proof](2026-12-10-a-power-saving-for-every-cyclic-interval-and-higher-primitive-of-the-original-ordinary-ray.md). For $e=1$ the bound one suffices here.

Fix a smooth Fourier mode $m$ and a value of $v\ge s$. For a surviving correlation (4) implies
$$
             R_t\equiv0\bmod\varpi^v,\qquad
                  dR_t\equiv\rho m\bmod\bar\varpi^v .                 \tag{5}
$$
The first congruence uses $R_t\equiv t\bmod\rho$ and $p^v\mid t$. For the second one, the *integer* $k_{t,m}$ is divisible by $p^v$ if and only if it is zero modulo $\varpi^v$; use (4) and conjugate. As the two ideals are relatively prime and $p\nmid d$, (5) specifies one coset of $p^v\mathcal O_K$. Inside the parallelogram of diameter $O(\sqrt N)$ it has at most $O(1+p^{h-2v})$ points. The map $t\mapsto R_t$ is injective because $\mathbf Z/N\simeq\mathcal O_K/\rho$. This simultaneous geometric count uses both CM directions and is uniform in the mode, the prime and the angular label.

Sum the absolute bounds using $\sum b_m<\infty$. For $e=1$, the number per mode is $O(1)$ since $v=h-1$ and $h\ge2$. For all other $v$ the contribution before division by $|H|$ is bounded by a constant times
$$
       \sum_{v=s}^{h-2}(1+p^{h-2v})p^{-(h-v)/2}
                  \ll 1+p^{h/2-3s/2}.
$$
The constant is absolute by summing two geometric progressions. Hence
$$
 \left|N^{-1}\sum_x f(x)\right|^2
          \ll p^{-(h-s)}+p^{-(h+s)/2}.
$$
Multiplying the resulting upper bound by $\sqrt N$, as required for the original normalized toric evaluation, proves (1). A character of smaller conductor at a larger level pushes down to its exact conductor by the true trace law, and the trivial character is the fixed mass. The cyclic interval indicator and the inverse difference of order $r$ have the Fourier multipliers in the interval proof. Inserting (1) there gives (2), including every starting point and every cyclic generator. No estimate here supplies a positive lower bound for the native linear moment.
