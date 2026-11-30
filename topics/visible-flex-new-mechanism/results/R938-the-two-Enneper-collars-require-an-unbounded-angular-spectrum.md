# R938. The two Enneper collars require an unbounded angular spectrum

On the first R924 material bridge let $g=ds^2+D(s)^2d\phi^2$, with positive $C^2$ radius and two nonempty hard Enneper collars. Angular coefficients are taken in the fixed material coordinate $\phi$. The right collar is the prescribed scaled, rigidly tilted and translated Enneper annulus. The result applies to an exact $C^2$ isometric immersion, without a reach assumption. Write its continuous orthonormal second-form entries as $k,\omega,a$. A consistent global normal or its negative is allowed.

**Claim.** No such immersion has a common finite angular Fourier cutoff for these three entries over the entire bridge. In particular the Cartesian position of an exact immersion cannot have a common finite angular Fourier cutoff there.

The weak Gauss and Codazzi identities of a $C^2$ isometric immersion give
$$
ka-\omega^2=-D''/D,\qquad (D^2\omega)_s=D k_\phi,\qquad
(D a)_s=U k+\omega_\phi,\qquad U=D'.
$$
For example, the continuous frame $F=(X_s,X_\phi/D,N)$ is $C^1$. Compute its two weak mixed derivatives and commute them in distributions. The two connection matrices are continuous. Multiplying their distributional derivatives by a $C^1$ frame in this calculation is legitimate by one integration by parts. This gives the curvature and two Codazzi identities above. The Gauss equation is pointwise by continuity. Fourier testing of the two linear identities shows that $D^2\omega_n$ and $Da_n$ are $C^1$ in $s$ for every fixed $n$, with the displayed equations interpreted coefficientwise and $\partial_\phi$ acting by $in$. This does not assume third derivatives of $X$.

Suppose the degree is at most $n$, with $n>0$. The positive coefficient at frequency $2n$ of $ka-\omega^2$ has only one possible product in each term. The prescribed Gauss curvature is rotational, hence
$$
k_n a_n=\omega_n^2 .
$$
Put $P=D^2\omega_n$, $Q=Da_n$. Codazzi reads
$$
P'=inD k_n,\qquad Q'=U k_n+inP/D^2.
$$
It follows that $P'Q=inP^2/D^2$. On a connected component where $P\ne0$, both $Q$ and $P'$ are nonzero. With $y=Q/P$ one obtains
$$
\frac{P'}{P}=\frac{in}{D^2y},\qquad y'=\frac{U}{D^3 y},\qquad
y^2+D^{-2}=C
$$
for a complex constant $C$ on that component.

If $n>2$, both hard collars have $P=Q=k_n=0$. Any component on which $P$ is nonzero therefore has two endpoints strictly within the material interval where $P$ tends to zero. If $C-D(s_*)^{-2}\neq0$ at either endpoint $s_*$, $|y|$ stays bounded below there. The resulting bounded logarithmic derivative prevents $|P|$ from tending to zero in finite radial length. Consequently $C=D(s_*)^{-2}$ is real. Throughout the component, $y^2=C-D^{-2}$ is nonzero and real. It has one sign there. For real $y$ the modulus $|P|$ is constant. For purely imaginary $y$, $\partial_s\log|P|$ is nonzero and real of one sign. Neither alternative permits $|P|$ to vanish at both ends. Thus $P$ vanishes identically. Codazzi then gives $k_n=0$ and constant $Q=0$. Reality gives the negative frequency as well. Finite descent removes every harmonic above two.

Finally, use the positive second harmonic, which is nonzero on the left Enneper collar. With that collar's standard material normal, its coefficients are
$$
 k_2=\kappa/2,\quad \omega_2=i\kappa/2,\quad a_2=-\kappa/2,
 \qquad \kappa=\frac{2}{\lambda(1+r^2)^2},\qquad D=\lambda r(1+r^2).
$$
Simultaneous reversal of the three signs has no effect on $y=i/D$. Hence $C=0$ and the nonzero branch is $y=i/D$ everywhere it extends. On it $P'=2P/D$. Its explicit exponential solution has positive finite modulus across every finite subinterval. The connected component therefore extends all the way from the left to the right hard collar and $|P|$ strictly increases.

In the prescribed hard geometry $|P|=D^2\kappa/2=\lambda r^2$. At the left endpoint $\lambda=1$ and $r>3/4$, since the additional Enneper arclength is $1/200$. At the right endpoint $r=1/32-1/2048<1/32$ and $\lambda=(6/5)/(1/32+(1/32)^3)<192/5$. Thus the right value is below $3/80$, whereas the left value exceeds $9/16$. These values contradict strict increase. Rigid tilting and translation leave these scalar second-form data intact.

If the Cartesian position had a common finite angular degree, every material derivative through order two would also have a finite degree. In fact its angular Fourier coefficients are $C^2$ functions of $s$, obtained by integrating the $C^2$ position against each fixed trigonometric mode. The actual normal is $N=(X_s\times X_\phi)/D$ by exact isometry. It and the three entries of the second form then have a finite common degree. This proves the claimed implication.

The obstruction concerns exact isometry and a common finite degree in this material coordinate. It supplies no numerical lower bound at a specified degree and no impossibility theorem for an infinite-spectrum immersion. A sequence of finite angular measurements or approximations may still be used to resolve the numerical $10^{-6}$ target. The finite-field rigid-pose residuals, sampled row values and actual scientific costs already measured on the public workflows retain their original meaning.
