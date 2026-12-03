# R64 supplement. The global divided Frobenius companion and its Wronskian at the original center

Use the preceding R64 supplement's $H,\mathcal D,P(t)$ and horizontal determinant generator $e=d(t)e_1\wedge e_2$, with $e_1=\omega,\ e_2=\nabla_{\partial_t}\omega$, $d(t)=1-ct^2$. Use the original $t$-coordinate Frobenius lift $\sigma(t)=t^p$, and simultaneous Witt lifts for the finite coefficient field of the marking. Let $U$ be the smooth affine $t$-line with $d(t)\ne0$. The coefficients of the original elliptic family and $c$ are rational. All assertions are for sufficiently large inert $p$. This supplies a global geometric substitute for the companion Taylor truncation.

Write the basepoint matrix on $\mathcal D=H^\vee\otimes\det H$ as
$$
 A=\Phi_{\mathcal D}(0)=\begin{pmatrix}0&pw\\u&0\end{pmatrix},
 \quad u,w\in W^\times,\qquad
      {\cal M}=\Phi_{\mathcal D}(t)A^{-1}.
$$
This uses the signed units in the preceding supplement; their names here include their signs. The identification $\lambda\otimes e\mapsto\iota_\lambda e$ sends the second evaluation-coordinate vector to $-d(t)e_1$, a Hodge section on all $U$, and the first to $d(t)e_2$. The original de Rham integral lattice and this basis extend over $U$ after omitting finitely many primes: in the usual basis $\omega,x\omega$ the connection entries have denominator the cubic discriminant, and the change of basis has determinant a fixed unit times $1/d(t)$. This last identity follows from horizontality of $d(t)e_1\wedge e_2$ and the constant cup pairing in the usual basis (or from Lauder, Proposition 8.5).

The integral relative degree-one Frobenius reduced modulo $p$ is de Rham pullback by the special-fiber relative Frobenius. This kills the Hodge differential on all $U$; the same divisibility on the specific column is verified directly below. Consequently ${\cal M}$ has integral columns on the $p$-adic base and reduction
$$
       \overline{\cal M}=\begin{pmatrix}B_{\rm Fr}&h\\C_{\rm Fr}&h'\end{pmatrix}
                   \qquad\text{on }U.                                  \tag{1}
$$
In particular $B_{\rm Fr}$ is the **global** first evaluation-coordinate of the single divided Hodge Frobenius column, normalized by its original unit at $O$.

For the identification of the second column, the first evaluation-coordinate of $v\in H$ under contraction is determined by $\omega\wedge v/e$, so it only uses the quotient $H/\omega$. Its basis $d(t)e_2$ has constant nonzero Serre pairing with $\omega$. De Rham Frobenius induces coherent Frobenius on $H^1(\mathcal O_E)$; its scalar on the Serre-dual basis to $\omega$ is the Hasse polynomial $H_p=[x^{p-1}] f^{(p-1)/2}$, $f=x^3-b^2x+t$. Indeed in relative Cartier, $\omega=f^{(p-1)/2}dx/(2y^p)$, and the numerator has $x$-degree $<2p-1$, leaving only its $x^{p-1}$ coefficient. Changing to the indicated constant unit pairing alters the scalar only by a constant Frobenius ratio. The normalized second column of ${\cal M}$ therefore has first coordinate proportional to $H_p$, with derivative 1 at $O$ by the preceding supplement's low-jet identity. It equals $h=H_p/H'_p(0)$ on $U$. Its second coordinate is $h'$ by the differential equation below.

### Uniform pole bound for the actual extra column

We give the pole estimate in the algebraic basis, before passage to the marked fine curve. In the hyperelliptic Monsky–Washnitzer construction use $x\mapsto x^p$. Set $G=f(x^p,t^p)-f(x,t)^p\in p\mathbf Z_p[t,x]$. The divided pullback is represented by
$$
 p^{-1}\operatorname{Fr}^*\omega
   =\sum_{j\ge0}\binom{-1/2}{j}\frac{x^{p-1}G^j dx}{2y^{(2j+1)p}}.
                                                                         \tag{2}
$$
The usual lift takes the square root with residue $y^p$; this is exactly (2) on the affine chart with $y$ inverted. Its odd reduced cohomology is the proper degree-one part, with basis $\omega,x\omega$. The binomial coefficients are $p$-integral. For the reduction denominator bound we use K. Kedlaya, *Counting points on hyperelliptic curves using Monsky–Washnitzer cohomology*, Lemma 2: for $\deg A\le2$, reduction of $A(x)dx/y^{2l+1}$ loses at most $\lfloor\log_p(2l+1)\rfloor$. The paper also derives (2) with the undivided prefactor. [Primary text, Lemma 2 and the Frobenius expansion](https://arxiv.org/pdf/math/0105031)

Expand the numerator $x^{p-1}(G/p)^j$ in powers of the monic $f$ with coefficients in $W[t,x]$ of $x$-degree at most two. Its degree in $x$ is at most $3pj+p-1$, so its largest $f$-power is at most $pj+\lfloor(p-1)/3\rfloor$, strictly below $pj+(p-1)/2$. Every term therefore has $1\le l\le((2j+1)p-1)/2$, with no polynomial tail at infinity. The total $p$-adic valuation of the reduced $j$-th term is at least
$$
                       j-\lfloor\log_p((2j+1)p)\rfloor .
$$
For $j\ge2,\ p\ge7$, this is at least one and tends to infinity with $j$. The bound works in the base ring $W[t,1/d]$: the algebraic reductions initially have only powers of the discriminant and powers of $p$ as possible denominators in this ring. On specializing at Teichmüller lifts of every smooth residue parameter in every finite extension, Kedlaya's fiberwise bound applies. If the claimed divisibility failed in the base ring, the nonzero first reduction of a numerator could be detected at such a parameter, a contradiction.

For the remaining terms $j=0,1$ the reductions are integral individually. A reduction step writes $A=Vf'+Qf$, with $\deg V\le2,\ \deg Q\le1$, and replaces $A\,dx/y^{2l+1}$ by $(Q+2V'/(2l-1))dx/y^{2l-1}$, modulo an exact form. One inverse to the multiplication-by-$f'$ matrix modulo $f$ suffices and has denominator dividing $\operatorname{disc}(f)$, a fixed unit times $d(t)$. For $j=0$ no $2l-1$ is divisible by $p$. For $j=1$ they are odd and at most $3p-2$, so only $p$ can occur, at most once on each path; the prefactor $G$ pays for it. The number of steps on a path is $<3p/2$. The $\mathbf Z_p[t]$-degrees in the two initial monic divisions are $O(p)$: the numerator has $t$-degree at most $p$, and each ordinary long-division step uses a coefficient of the fixed polynomial $f$ of bounded $t$-degree, for at most $O(p)$ steps. Each subsequent vertical-reduction map in degree $\le2$ is a fixed-size matrix of rational functions with denominator $d(t)$ and numerator degrees bounded independently of $l,p$ (the $l$-dependence is only in a scalar). Taking a common denominator $d(t)^{\lceil3p/2\rceil}$ retains numerator degree $O(p)$. Thus the two coefficients of (2) modulo $p$ have poles only at the two discriminant points and at infinity, of order $O(p)$. Passing to the fixed period frames multiplies by fixed rational functions and the Frobenius pullback of $d(t)$, of degree $2p$, and the normalization at $O$ is a unit. This proves the same pole bound for $B_{\rm Fr}$. No truncation of an unidentified analytic continuation is used.

### A global Wronskian and the marked double trace

Put $N(t)=\left(\begin{smallmatrix}0&1\\5c/(36d)&2ct/d\end{smallmatrix}\right)$, so $P'=NP$. Differentiating the geometric Frobenius identity of the preceding supplement gives
$$
 {\cal M}'=N{\cal M}-pt^{p-1}{\cal M} A N^\sigma(t^p) A^{-1}.
$$
Because of the displayed off-diagonal shape of $A$, $p A N^\sigma(t^p) A^{-1}\bmod p=(\bar u/\bar w)E_{21}$. Moreover $\det{\cal M}=d^\sigma(t^p)/d(t)$, reducing to $d^{p-1}$. It follows that the second column is horizontal and
$$
       (B_{\rm Fr}/h)'=-\frac{d(t)^{p-1}}{h^2}
                       -(\bar u/\bar w)t^{p-1}.                         \tag{3}
$$
All quantities and their frames in (3) are defined on the whole smooth open, as rational functions. In particular the coefficient of the companion in the following double trace is now made from the actual relative Frobenius, with no global choice of a representative for a Taylor polynomial:
$$
 \Xi_{p,F}=\mathcal C^2\left(t^{p^2-2p}\bar F B_{\rm Fr} h^{p-2}
                                      \frac{dt}{d(t)}\right),\qquad
       \left((\Xi_{p,F}/dt)(O)\right)^{p^2}=\bar\kappa_{F,p+1}.          \tag{4}
$$
The equality uses the preceding supplement's low-jet normalization $B_{\rm Fr}\equiv b_<$ through degree $p-3$ and $\bar F=O(t^4)$. After pullback to the fixed fine curve the total input pole orders at infinity are $O(p^2)$; at the other fixed poles they are $O(p)$ plus those of the fixed algebraic section and $dt/d(t)$. Hence the output again lies in $H^0(\bar X_k,\Omega^1(D_k))$ for a fixed effective divisor, by the same double-Cartier pole estimate. Its support can be chosen on the fixed infinity, discriminant and marking/frame poles. The semilinear conventions are exactly those of the preceding supplement.

One can also reduce the Hasse pole in the single-Cartier central test to first order. By (3) and $d^{-p}$ having zero derivative in characteristic $p$, the rational differential $ \bar F B_{\rm Fr}dt/(d h^2)$ is congruent, modulo an exact rational differential, to
$$
 d^{-p}\frac{B_{\rm Fr}}h\,d(\bar F B_{\rm Fr})
       -(\bar u/\bar w)d^{-p}t^{p-1}\bar F B_{\rm Fr}\,dt .
$$
The last term has zero central Cartier evaluation because $F$ vanishes at $O$; the factor $d^{-p}$ becomes $d^{-1}$ after Cartier and has central value one. Thus (4) is also the $t^{2p-1}$-coefficient of $h^{p-1}B_{\rm Fr}(\bar F B_{\rm Fr})'$ for $\bar\kappa_{F,p+1}$: use $\mathcal C(h^{p-1}\beta)=h\mathcal C(\beta/h)$, $h(0)=0,\ h'(0)=1$, and compare the linear coefficient after Cartier. This last operation explicitly records the new central derivative created by the vanishing Hasse section.

This is a relative elliptic Frobenius calculation followed by Cartier on the fixed base curve. It identifies the output in (4) with the original R27/R64 first digit at $O$. No equality with a matrix coefficient of the absolute Frobenius on a fixed surface cohomology group, or horizontal nonvanishing of this scalar, is deduced.


### The normalization of the Wronskian correction

Let $\lambda=\bar u/\bar w$ in (3) and $s^2=1/c$. Applying absolute Cartier to (3), over a perfect extension containing $s$, gives
$$
 \lambda^{1/p}=2C_p^{1/p}/s,\qquad
 \lambda=-1/(c s^{p+1}h(s)^2)=-H_p'(0)^2 .
$$
Indeed $\mathcal C(d^{p-1}dt/h^2)=d\mathcal C(dt/(d h^2))$. R64's global partial fractions, $\mathcal C(dR)=0$ and $\mathcal C(d\log g)=d\log g$ make this $-2C_p^{1/p}dt/s$; the other summand contributes $\lambda^{1/p}dt$. For the last equality choose $r=b/\sqrt3,\ s=2r^3$. At the nodal cusp $f(x,s)=(x-r)^2(x+2r)$. Its $(p-1)/2$-power has degree $3(p-1)/2<2p-1$; translation in $x$ preserves the coefficient of $x^{p-1}$ in this range, by $\binom{p-1+j}{p-1}=0\bmod p$ for $1\le j<p$. Translating to the double root gives $H_p(s)=(3r)^{(p-1)/2}$. Now $s^{p-1}=(3r)^{p-1}=(3/p)$ and $cs^2=1$. Consequently $c s^{p+1}H_p(s)^2=1$, as required. All identities are unaffected by replacing $s$ by $-s$.

This also checks the CM matrix directly. The Serre pairing of $\omega,d(t)e_2$ is a fixed nonzero rational number (the family and its basis are rational), whose reduction is Frobenius-fixed. Hence the *unnormalized* upper-left entry $\overline{\Phi_{\mathcal D}^{11}}$ is exactly $H_p$ in the chosen rational period coordinates, by the coherent Frobenius computation above. The upper-right normalized column is $H_p/\bar u$, with derivative 1 at zero, so $\bar u=H_p'(0)$. The horizontal determinant/polarization frame is rational at $O$, hence $\det A=p$ and $u w=-1$; this gives the same $\lambda=-H_p'(0)^2$.
