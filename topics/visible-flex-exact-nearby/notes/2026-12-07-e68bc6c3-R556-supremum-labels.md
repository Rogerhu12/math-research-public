# The normalized true labels at the R556 solution in the uniform norm

Use the solution of [R556](../results/R556-the-prescribed-physical-rotation-at-a-nonlinear-four-mode-radial-zero.md) with $|x|<3.25\,10^{-6}$ and product energy less than $2.135727\,10^{-9}$. Compare the two actual feet to the R516 feet in the odd endpoint transports of the [projected rotation estimate](2026-12-07-e68bc6c3-R549-projected-rotation-drift.md). The output material coordinate has derivative $Q_{N,b+q_3}$ in physical $\theta$. The two signs obey the same absolute bound by reflection. In this coordinate the displacement of either foot, at any real input, is less than
$$
1.004\sqrt{7.675846^2+(13.192431/16)^2}\,(2.135727\,10^{-9})
+.006783503\,(3.25\,10^{-6})+2.634925\,10^{-10}
<3.887\,10^{-8}.
$$
The first summand comes from the two true meridional volume terms, integrated along the scalar and metric segment. The second is the uniform physical foot derivative on the smooth shell segment. The last is the shell-free starting-foot correction. Use the derivative of the *fixed* R516 north label, at most $3(1.089)/.7415$ from this meridional output coordinate to the normalized angle of period $2\pi$. Thus each adjusted foot in the two fixed R516 labels differs from the corresponding translation by less than $1.714\,10^{-7}$. In these coordinates $F_\pm(u)=u\pm\pi\alpha+e_\pm(u)$; inversion of $F_-$ itself gives $|F_-^{-1}(v)-(v+\pi\alpha)|\le\|e_-\|_\infty$. The north return $P=F_+ F_-^{-1}$ satisfies
$$ \|P-\operatorname{Id}-2\pi\alpha\|_\infty<3.428\,10^{-7}. $$

Let $h$ be the conjugacy of this actual north return, with $h(0)=0$ and $h$ increasing. Its existence follows from the true rotation in R556 and the smooth-circle conjugacy theorem used in R493. The odd endpoint identifications and the two reflected feet allow this normalization. For all integers $|n|\le3693$, both forward and backward lifts satisfy
$$|P^n(0)-2\pi n\alpha|\le3693\,(3.428\,10^{-7}),\qquad h(P^n(0))=2\pi n\alpha .$$
The residues of $-4838 n$ modulo $7387$ form a complete grid for this consecutive range. Every irrational grid point is within $2\pi(3693)|-\alpha-4838/7387|$ of the corresponding rational one. Hence the largest circular gap of the irrational grid is at most $2\pi(1/7387+7387|-\alpha-4838/7387|)<.00093243$. Bracketing any argument between two consecutive points of the true orbit in their invariant circular order yields
$$ \|h-\operatorname{Id}\|_\infty<.002199. $$
For the south label normalized with the prescribed half shift, $h_S(u)=h(F_+(u))-\pi\alpha$, whence $\|h_S-\operatorname{Id}\|_\infty<.002200$. These are true normalized-label differences **after** the odd physical endpoint identifications from the projected rotation estimate. They are uniform-norm estimates. Sobolev half-density transport also requires derivative estimates.
