# R4275. A characteristic wave on a corrugated common reference

Here is an explicit two-phase cell for the frozen problem of R4219. The reference has only the first phase. A single additional travelling mode increases the tests on **both** null directions of an indefinite second form. This conclusion concerns the increment over the transported first phase. The first phase itself has a separate, possibly negative, contribution.

Use a fixed orthonormal material frame. At a clock write
$$
 K=\begin{pmatrix}a&b\\ b&c\end{pmatrix},\qquad d=-\det K,\qquad c\ne0.
$$
Use a subscript $0$ at the reference clock. Throughout this calculation we differentiate only the fast variables $x,y$. To use the cell at length $\ell$, take $x,y$ to be the two coordinates divided by $\ell$ and multiply the normal profile by $\ell^2$. The normal contribution to the metric at leading order is then $\ell^2 E$, where $E=-2hK+dh\otimes dh$ uses the unscaled profile. A tangential field with symmetrized derivative of the same order has scale $\ell^3$.

### Common first wave

Fix $0<e<1$ and $\beta>0$. Set
$$
 w=1+e\cos x,\quad r=\sqrt{1-e^2},\quad
 f''=\beta(r^3/w^2-1),\quad F=f/c .
$$
Choose $f$ periodic of mean zero. This is possible since $\langle1/w\rangle=1/r$ and $\langle1/w^2\rangle=1/r^3$ by the tangent half-angle substitution and differentiation in the constant term of $w$. Here and below brackets denote normalized averages. The profile $F$ is R3951 transport of $f/c_0$. Put
$$
 D(x)=-d+f''(x).
$$
The determinant of $K+D^2F$ is $D(x)$, with the same increment $f''$ at every clock.

### Second wave

Where $d+(1-r)\beta>0$, take either sign in
$$
 \kappa=\frac1{2\sqrt{d+\beta}},\qquad
 \mu=\pm\frac12\sqrt{\frac{d+(1-r)\beta}{d+\beta}},\qquad L=r\mu,
 \qquad \theta'=L/w,\quad \theta(0)=0.
$$
For a real amplitude $B$, let
$$
 W(x,p)=B\sqrt w\cos(\theta(x)+\kappa p).
$$
Then $\theta-\mu x$ is periodic. The function $A=\sqrt w\,e^{i\theta}$ satisfies
$$
 A''/A=-1/4+(r^2/4-L^2)/w^2=\kappa^2 D(x).
$$
Indeed $w\theta'$ is constant and $(\sqrt w)''/\sqrt w=-1/4+r^2/(4w^2)$. Thus $W_{xx}+D(x)W_{pp}=0$.

Require $|c B|\kappa^2\sqrt{1+e}<1$. Solve uniquely for $p$ by
$$
 p=bx+cy+cW_p(x,p)
$$
and put $h=F+W-cW_p^2/2$ at this solution. The map $p\mapsto p-cW_p$ is strictly increasing and onto. The profile is periodic in the independent physical angles $x,(\mu+\kappa b)x+\kappa c y$, since the implicit equation in the second angle has a periodic correction. The first angle stays unchanged. At the reference take $B=0$. Where the second wave is off one needs only $c\ne0$.

To check the determinant set
$$
 H(x,p)=a x^2/2+F-(p-bx)^2/(2c)+W,\qquad
 \Phi=H+yp.
$$
Here $H_p=-y$, hence $\Phi=\tfrac12K[(x,y)]+h$, $\Phi_y=p$ and $\det D^2\Phi=-H_{xx}/H_{pp}=D(x)$. This holds also for negative $c$. It follows by R4219 that $E-E_0$ can be made constant by a periodic symmetrized gradient. Indeed the reference depends only on the first angle so it belongs to each of these two-phase lattices. The same conclusion needs no division by a null-direction curvature. On compact subsets with strict parameter inequalities the lattices are uniformly nonsingular, so the Fourier primitive in R4219 is smooth in the parameters by termwise differentiation and rapid coefficient decay. The primitive is zero at time zero and reduces exactly to the one-phase primitive wherever $B=0$. A smooth cutoff of $B$ inside the strict domain therefore permits switching off the second wave.

### Exact mean

Set $P=\langle W_x^2\rangle$ and $J=\langle W_xW_p\rangle$ using uniform $x$ and uniform $\kappa p$ at fixed $x$. Then
$$
 P=\frac{B^2}{2}\left(\frac{1-r}{4}+r\mu^2\right),\qquad
 J=\frac{B^2}{2}\kappa r\mu.
$$
For $P$ use $\langle((\sqrt w)')^2\rangle=(1-r)/4$. The normalized physical mean of $E-E_0$ is
$$
 (c^{-2}-c_0^{-2})\langle (f')^2\rangle
 \begin{pmatrix}1&0\\0&0\end{pmatrix}
 +\begin{pmatrix}2P+2bJ&cJ\\cJ&0\end{pmatrix}.
$$
Indeed the physical mean uses weight $1-c W_{pp}$ in the $x,\kappa p$ variables. The mean of $h$ is $c\langle W_p^2\rangle/2$ by integration by parts. Its physical derivatives are $F'+W_x+bW_p,cW_p$. Every cubic involving only the single $p$ harmonic has zero $p$ mean. In the first diagonal entry the cross term involving $F'$ and the weight correction gives
$$
 -2c\langle F'(W_x+bW_p) W_{pp}\rangle
 =-c\langle F''W_p^2\rangle .
$$
Combining with the linear height term leaves $\langle (F')^2\rangle+P+2bJ-\langle D W_p^2\rangle$. The differential equation gives $P=-\langle D W_p^2\rangle$ by integration by parts, since the boundary terms after $p$ averaging are periodic. The other entries follow by the same weight or directly from $h_y=cW_p$.

When $d>0$, the second matrix on $(1,(-b\pm\sqrt d)/c)$ has values $2(P\pm\sqrt d J)$, both strictly positive if $B\ne0$, since $|\mu|>\kappa\sqrt d$. For unit directions divide respectively by $1+(-b\pm\sqrt d)^2/c^2$. The weaker increment before this division is exactly
$$
 B^2\big((1-r)/4+r|\mu|(|\mu|-\kappa\sqrt d)\big).
$$
This differs from the single-direction correction on a smooth reference in R4211. It uses an altered initial second form.

### Curvature test and scope

For each $x,\alpha=\theta(x)+\kappa p$ put
$$
 C=\frac c{1-cW_{pp}},\qquad T=\frac{b+cW_{xp}}{1-cW_{pp}}.
$$
The full leading second form has entries $((D+T^2)/C,T,C)$ by differentiation of $p$. Thus strict absolute curvature below $k$ is equivalent to
$$
 |C|<k,\qquad k^2+D>k|C+(D+T^2)/C|.
$$
Apply the two principal minor tests to $kI\pm D^2\Phi$. All angles are attained, so no extra bound on a phase correlation is required.

These formulas are frozen local tests. The second phase can change with the clock because its reference amplitude vanishes. The labels are fixed. To use them on an actual arc still requires integrable spatial phase gradients or estimates for their discrepancy, taper and slow derivatives, finite Gram and geometry bounds, and a single initial realization shared by the entire motion. No new whole-motion price follows here.
