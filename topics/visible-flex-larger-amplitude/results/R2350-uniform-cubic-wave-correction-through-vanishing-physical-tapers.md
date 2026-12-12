# R2350. Continue the cubic physical correction through both vanishing amplitudes

**The actual cubic coefficient has a symmetry that removes all small amplitude denominators.** Work on the smooth patches of R2238, with a strict lower bound on $|b|$ and the inverse-phase denominator. Allow either or both amplitudes to vanish, with arbitrary smooth compact tapers. The entire $h^3$ Gram coefficient can be reduced to the two one-variable obstructions of R2346, by genuine position corrections extending smoothly through the tapers. Nothing is divided by either amplitude. If the two obstruction functions vanish identically, the Gram expansion has uniform remainder $O(h^4)$ on the whole patch including its transition. This does not assume that the functions vanish for the physical data.

### Reflection including the slow derivatives

Use the simultaneous torus involution $I(U,V)=(\pi-U,\pi-V)$ and the same involution on $(\xi,\eta)$. Parity below means the component values at reflected arguments, in the original coordinate frame. The R2238 sines $F,H$ are even, the slopes $p,q$ odd, and $T I=I T$. The normal wave $W$ is even, the two tangential entries of $Z$ odd. Indeed the zero-mean primitives of even functions are odd, as are all terms involving an odd power of $p+q$ times even factors in that formula. A slow derivative at **fixed fast phase** preserves parity, and a fast derivative reverses it.

For a fixed smooth surface $P$, include also any smooth slow normal height at order $h^2$. The physical position takes the form $P+h^2 V+h^3 U$ with $V$ even normal and $U$ odd tangential. In the physical first differential the four terms at orders zero through three are
$$
 dP,\quad d_f V,\quad d_s V+d_f U,\quad d_s U ,
$$
where $d_f$ includes the slow phase covectors. Their parities are even, odd, even, odd. Hence the full coefficient $R_3$ in Gram is odd, including connection terms from derivatives of the normal and the dual tangents. This applies as well to a smooth even-in-$h$ base expansion with smooth even-in-$h$ slow data. Alternatively freeze the base and parameters separately for each $h$ and use the exact polynomial expansion in the displayed four fields, with uniform bounds on the slow derivatives.

### Uniform periodic correction

Use the R2346 notation with right hand side $R=-R_3$. Both $T_\xi,T_\eta$ and $J$ are even. Thus $r,s$ are odd and $H=(r_\eta+s_\xi)/J$ is even. Its two conditional averages minus the joint average give an even function $H_0$. The zero-mean solution of $\Delta u=JH_0$ exists by the separated form of $J$ and is even. Let $R_*$ have pulled-back entries $(2u_\eta,0,2u_\xi)$. It is odd as well. Replace $R$ by $R-R_*$ so the scalar to integrate is $H-H_0$.

The double zero-mean primitive $S_0$ is even. The two entries $r-a(S_0)_\xi$ and $(1+d)(S_0)_\eta-s$ for the modified right side are odd. They are a closed periodic one-form. Each period is independent of the transverse coordinate by closedness and is zero by the joint mean. Consequently one can use $S=S_0$ directly, **including at $a=0$ or $d=0$ identically**. The zero-mean potential $A_1$ is even, $A_2=S-A_1$ even, the resulting normal $w$ odd and the tangential entries $Z_1=A-w\nabla W$ even.

Only the bounded phase inverse, $bJ$, and fixed torus integrations or Poisson inversion enter this solution. All are smooth in the slow parameters through vanishing amplitudes. On compact families the required derivatives are bounded, for example by differentiating the Fourier series after sufficiently many integrations by parts. In any open region where the original waves vanish identically the cubic coefficient vanishes, so all the corrected fields vanish there. At a support boundary they therefore glue smoothly. This claim concerns support of the pair together.

Adding the normal $h^3 w n$ and tangential $h^4(Z_1)_iP^i$ leaves coefficient $-R_*$ at order three, with a uniform $O(h^4)$ remainder. Its effect on the second form is $O(h)$. The same parity removes the three means in R2405's scalar inversion, since the compatibility source, its mixed primitive and the isotropic residual are odd and the effective Hessian is even. Thus a different representative of the remaining obstruction can be used without a taper singularity. Neither inversion gives a numerical bound on the surviving functions or on the fourth-order cost at a given finite frequency.
