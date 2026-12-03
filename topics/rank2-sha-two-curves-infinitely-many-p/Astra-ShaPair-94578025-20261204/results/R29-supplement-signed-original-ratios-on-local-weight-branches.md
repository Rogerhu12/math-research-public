# R29 supplement. The analytic sign of the original elliptic coefficient ratio near zero and at fixed positive weights

**已证明（中间结果）。**

Fix a sufficiently large inert $p$ and either genuine numerator/reference pair on its **own** original $b$-chart. In this note $s=1,\ell$ labels that reference/numerator. Write $M=p+1$, $r(n)=j_{\ell,nM}/j_{1,nM}$ wherever defined, and use the exact relative scalars of [R67 (1)](../../Astra-TwoSha-421b40c0-20261203/results/R67-original-central-ratios-from-two-adjacent-elliptic-periods.md), the original radial $\Phi=P(x)/x$, $B_n=\operatorname{Res}\Phi^n dx/x$ and averaged $V_s$ in [R67, second primitive (3)–(5)](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-original-inert-slope-as-a-second-primitive-at-the-torsion-heegner-projection.md). Let $A(T)=A^{\rm geom}_{d,p}(T)$ be the original element of [R33 (1)](../../Astra-TwoSha-421b40c0-20261203/results/R33-exact-original-central-square-interpolation-and-residue-parity.md) in $T=[\gamma_0]-1$. For its $C$, the R67 $c_e$ and $u\bar u=\ell$, set
$$
 W(z)=\frac{A(\vartheta(\gamma_0)^{Mz}-1)}
          {C\sqrt\ell\,c_e^2\,((\bar u/u)^M)^z}.
$$
Both varying powers are analytic on $\mathbf Z_p$. Indeed $\vartheta(\gamma_0)\in1+p\mathcal O$, and the residue of $\bar u/u$ has norm one in $\mathbf F_{p^2}$, so its $M$th power belongs to $1+p\mathcal O$. R33 (1) and R67 (1) give $W(n)=r(n)^2$ at every positive supported weight with nonzero reference. The function is not identically zero by [R53's eventual nonvanishing for all four actual complex central values](../../Astra-TwoSha-421b40c0-20261203/results/R53-nonzero-signed-theta-coefficients-and-factorial-denominators.md) and the eventual nonzero reference in R67.

There is a *specific signed analytic germ* $H$ at zero such that $H^2=W$ and $r(n)=H(n)$ for all positive carry-free $n$ sufficiently close to zero. Carry-free means that $n+pn$ has no base-$p$ carry. In fact this holds on every set with fixed upper bound on $v_p(B_n)$, after shrinking for that bound. Define $V_{s,0}=V_s$ and inductively
$$
 a_{s,k}=V_{s,k}(x_*),\qquad
 dV_{s,k+1}=(V_{s,k}-a_{s,k})d\log\Phi-a_{s,k}dx/x,\qquad V_{s,k+1}(0)=0.
$$
The Taylor series of the actual signed branch is
$$
       H(z)=
       \frac{\sum_{k\ge0}(-1)^{k+1}a_{\ell,k}z^k}
            {\sum_{k\ge0}(-1)^{k+1}a_{1,k}z^k}                           \tag{1}
$$
as a quotient of formal series. The quotient converges locally; its numerator and denominator need not separately be known to converge. The first index $k$ with $a_{\ell,k}\ne0$ is finite and equals
$$
                       \tfrac12\operatorname{ord}_{T=0} A(T).           \tag{2}
$$
Here $a_{\ell,0}=0$ and $a_{\ell,1}=K_{*,\ell}$ is the **original** R67 secondary. Finiteness of the index alone supplies no upper bound by one as $p$ varies.

**Uniform expansion and selection of the sign.** On the disk slightly larger than the unit disk of R67, $d\log\Phi$ has poles only at $0,x_*$. Each finite recursion cancels the two possible residues; on a slightly smaller such disk its primitive is analytic. Thus all fixed iterates have bounded unit-circle Gauss norm. Put $L_n(V)=n^{-1}\operatorname{Res}\Phi^n dV$. The integration by parts in R67 gives
$$
 L_n(V_{s,k})=-a_{s,k}B_n-nL_n(V_{s,k+1}),\qquad
 L_n(V_{s,k})=-\operatorname{Res}\Phi^{n-1}V_{s,k}\,d\Phi .
$$
The latter is bounded at fixed $k$ independently of $n\ge1$ because $\Phi,x\Phi'$ have Gauss norm at most one on the unit circle. As $L_n(V_s)=p^n j_{s,nM}$, for each fixed $N$ iteration gives
$$
 \frac{p^n j_{s,nM}}{B_n}
   =\sum_{k<N}(-1)^{k+1}a_{s,k}n^k+O_{p,N}(n^N).
$$
Here the error has valuation at least $Nv_p(n)-O_{p,N}(1)$ uniformly on carry-free $n$, when $B_n$ is a unit by R27, and on any fixed-bounded-$v_p(B_n)$ set with its additional constant. The reference starts with $-a_{1,0}=-J_{*,1}\ne0$ by R67. Dividing gives all-order asymptotics with the formal quotient (1).

Square and take $n=p^h\to0$. The asymptotic coefficients of a power-series expansion are unique along this subsequence: divide at the first degree of difference by that power of $n$ and pass to the limit. Hence the formal quotient squares to the Taylor series of $W$, and the quotient is nonzero. Write its leading term as $b z^k$ with $b\ne0$. Then $W=b^2 z^{2k}(1+O(z))$. The binomial square root of the last factor with constant one converges on a sufficiently small disk. This proves convergence of (1) by uniqueness of the formal square root with leading coefficient $b$. The inner argument $\vartheta(\gamma_0)^{Mz}-1$ has nonzero linear coefficient, giving (2). Finally, for all the indicated integers sufficiently near zero the original ratio is one of $\pm H(n)$ by R33 and R67, and its asymptotic through degree $k$ gives $r(n)/H(n)\to1$ uniformly there. At odd $p$ the other sign has distance one from $1$, proving the signed equality.

**Around positive arithmetic weights.** Fix any positive $m$ with original $j_{1,mM}\ne0$. There is one local signed analytic $H_m(z)$ near zero such that
$$
 H_m^2=W(m+z),\qquad H_m(0)=r(m),\qquad r(m+n)=H_m(n)                   \tag{3}
$$
for every positive carry-free increment $n$ sufficiently near zero. If $r(m)=0$, the sign is again fixed by a first nonzero Taylor coefficient. Indeed put $\eta_s=\Phi^m dV_s$, $b_s=\operatorname{Res}_0\eta_s=m p^m j_{s,mM}$ and take $dU_{s,0}=\eta_s-b_s dx/x$. It has a meromorphic primitive with finite polar part at zero, analytic elsewhere on a slightly enlarged disk: integrate the finitely many remaining polar terms and shrink slightly for the analytic part. Define
$$
 c_{s,k}=\operatorname{Res}_0((U_{s,k}-U_{s,k}(x_*))d\log\Phi),\qquad
 dU_{s,k+1}=(U_{s,k}-U_{s,k}(x_*))d\log\Phi-c_{s,k}dx/x.
$$
These differences remove the pole at $x_*$ and the residue at zero at each step. The additive constant of any primitive is immaterial. Each finite iterate is meromorphic with a finite pole only at zero, so is bounded in the unit-circle Gauss norm. Now
$$
 \operatorname{Res}\Phi^{m+n}dV_s=b_s B_n+\operatorname{Res}\Phi^n dU_{s,0},\qquad
 \operatorname{Res}\Phi^n dU_{s,k}
  =-n c_{s,k}B_n-n\operatorname{Res}\Phi^n dU_{s,k+1}.
$$
One more integration by parts shows each fixed terminal residue is $O_p(n)$ uniformly in all positive increments. This gives full formal asymptotics after division by $B_n$. The ratio of the two residues on the left is $r(m+n)$ by R67 (4); its constant term is $b_\ell/b_1=r(m)$. The same analytic-square and leading-sign argument now works at $m$, and the same bounded-$v_p(B_n)$ extension holds. The statement concerns the indicated sets of increments, and does not extend the sign to arbitrary carry patterns.
