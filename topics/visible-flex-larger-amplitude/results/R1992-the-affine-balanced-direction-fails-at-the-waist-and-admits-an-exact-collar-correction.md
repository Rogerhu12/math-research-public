# R1992. The affine balanced direction fails at the waist and admits an exact collar correction

For the R1808 endpoints at $b=.004$, at **every** phase $0<t<1$ the R1980 affine angular-row direction fails the second Codazzi equation somewhere on the waist. No isometric immersion with this framed waist and this conjugate direction exists on a full one-sided waist neighborhood. This holds throughout the balancing bracket for $d$. A change of arbitrarily small size in the angular $C^1$ norm recovers an exact collar while keeping the affine direction outside a slightly larger collar.

### The waist value of the defect

Use the notation of R1988. At $x=0$ the actual meridian derivative $X_x$ is constant and vertical. Hence $m_i=0$, $f=0$ and $\Gamma^x_{xq}=0$ as $X_{xq}=0$. Also $z=z_q=0$. With $\Delta=h_i n_i$ one obtains
$$
 L=(h_1-h_0)(n_1-n_0)=-{\Delta(n_1-n_0)^2\over n_0n_1},\qquad
 \mathcal C(0,q)=\partial_q\,{\Delta(n_1-n_0)^2\over n_0 n_1\bar n}.
$$
Both $n_i$ and their affine interpolation $\bar n$ are strictly negative. The horizontal endpoint headings wind once and have common horizontal speed $v_w(q)>0$. With this orientation $n_i=-v_w\vartheta_i'$. The difference of the heading rates has zero mean. Thus $n_1=n_0$ somewhere and the periodic function being differentiated vanishes there.

At $q=0$ this periodic function is nonzero. To see this on the actual R1808 data, set $e=.332$, $\sigma=\sqrt{1+b^2}$, $c=\sqrt{1+b^2+d^2}$, $A=c+d$, $B=3e(c-d)$ and $p_1=P'(0)>0$ for the selected meridian profile (its linear coefficient is the positive first entry of word 0 of the R1736 source). The waist jets have $r=1$, $r'=0$, $r''=p_1/2$. The coefficient $r h_{\rm mer}$ of the cubic harmonic equals one and has second derivative $-3p_1/2$. The signed double-angle height harmonic and its second derivative vanish there. These identities follow from the meridian equations $u'=P^2-P'/2-u^2$, $r'=-ur$, $h_{\rm mer}'=-2P h_{\rm mer}$ with $u=P=0$ at zero, and $(u+P/2)'=P^2-u^2$. At angle zero the horizontal unit normal points along the positive first axis. Substitution in the boosted endpoint jets gives
$$
 n_0=-(A+B)/\sigma,\quad n_1=-(A-B)/\sigma,\quad
 h_0=p_1(A-B)/(2\sigma),\quad
 \Delta=-p_1(A^2-B^2)/(2\sigma^2).
$$
Since $d>0$ and $0<3e=.996<1$, one has $0<B<A$. Both $\Delta$ and $n_1-n_0$ are nonzero there. The mean value theorem gives $\mathcal C(0,q)\ne0$ at some angle for each interior phase. The physical Codazzi defect is $\tau\mathcal C$ with $\tau=t(1-t)>0$.

### Correction on an open waist collar

For a general direction with the same waist data, $m=-fn$ and $h=\Delta/n$ there. The second Codazzi equation forces
$$
 f_x(0,q)=-\frac{\partial_q(\Delta/n_w)+\Gamma^q_{xx}n_w-\Gamma^x_{xq}\Delta/n_w}{n_w}.
$$
A perturbation $\tau x v(q)$ at the waist changes the second Codazzi defect by $-\tau n_w v$. Thus $v=\mathcal C(0,q)/n_w$ cancels the affine direction's waist defect while preserving the physical waist position and heading.

For an entire collar take the analytic framed solution on the uniform positive width of R1968 and call its actual direction $f_{\rm loc}$. Choose $2\eta$ below that width, let $\chi=1$ on $[0,1]$, $\chi=0$ on $[2,\infty)$ with a smooth transition, and put
$$ f_\eta=f_{\rm aff}+\chi(x/\eta)(f_{\rm loc}-f_{\rm aff}). $$
The two directions and their angular derivatives agree at $x=0$ for every $t$. Smooth dependence on the compact phase and angle set gives $\|f_\eta-f_{\rm aff}\|_\infty+\|\partial_q(f_\eta-f_{\rm aff})\|_\infty=O(\eta)$. Both endpoint directions agree with the local solution by analytic Cauchy uniqueness. R1976 transport with the original waist data therefore recovers the true local tensor on $[0,\eta]$ and both true endpoint tensors throughout. The ray and tensor ODEs depend continuously on $f,\partial_q f$ on each finite ray interval where the angular chart stays strictly regular. Any strict uniform positivity and principal-curvature margins proved for that transport on a compact set persist for sufficiently small $\eta$. R1980 measured these margins on grids. Its measurements are not needed for the waist obstruction or collar construction.

The transition region and more distant shoulder still require the second Codazzi equation. Agreement of the direction after the collar does not identify the transported tensor there because its initial value at the collar exit can change. The whole cap, embedding and reach remain open.
