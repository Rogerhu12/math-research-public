# R1290. Uniform finite escape of each real negative-curvature characteristic branch of the ten-wave reference tube

This note is a pure proof for the actual ten-wave reference used in R1286 and the Run165 scientific input. It does not execute a numerical calculation, change a metric, select a fitted state, or impose a new scientific admission test. Its new conclusion is the uniform escape statement in Section 4. The proof uses the exact input and elementary inequalities throughout; no angular truncation or computed trajectory is used.

## 1. The actual center and a globally periodic parallel frame

Set
$$
\epsilon=\frac1{200},\qquad n=10,\qquad \rho=\frac25,\qquad
C(q)=(\cos q,\sin q,\epsilon\sin nq),\quad q\in\mathbb R/(2\pi\mathbb Z).
$$
Write
$$
p(q)=n\epsilon\cos nq,\quad W(q)=\sqrt{1+p(q)^2},\quad
s(q)=\int_0^q W(r)\,dr,\quad L=s(2\pi).
$$
Thus $s$ is the actual center arclength. Let $e_r=(\cos q,\sin q,0)$, $e_\theta=(-\sin q,\cos q,0)$, and
$$
T=\frac{e_\theta+p e_z}{W},\qquad E=-e_r,\qquad
D=T\times E=\frac{e_z-p e_\theta}{W}.
$$
Use
$$
P(q)=\frac1n\arcsin\!\left(\frac{n\epsilon\sin nq}{\sqrt{1+n^2\epsilon^2}}\right),\qquad
U=E\cos P-D\sin P,\quad V=E\sin P+D\cos P.
$$
These are actual periodic vector fields, with $U\times V=T$. Direct differentiation gives
$$
P_q=\frac pW,\qquad
T_s=\frac E{W^2}+\frac{p'}{W^3}D .
$$
For completeness, $E_q=-e_\theta$ and the normal component of $D_q$ is $-(p/W)E$. Consequently the normal components in the derivatives of $U,V$ cancel exactly when $P_q=p/W$. Thus
$$
T_s=K_1U+K_2V,\qquad U_s=-K_1T,\quad V_s=-K_2T.
\tag{1}
$$
There is no independently reset normal frame or period in (1). In particular the true parallel frame is already periodic in the material variable.

Define the continuous curvature angle $\beta$ by
$$
K_1+iK_2
=e^{iP}\left(\frac1{W^2}+i\frac{p'}{W^3}\right)
=\kappa e^{i\beta},\qquad
\beta(q)=P(q)+\arctan\frac{p'(q)}{W(q)}.
\tag{2}
$$
The real part before multiplication by $e^{iP}$ is strictly positive, so the displayed arctangent chooses a single real periodic angle without a branch-cut identification. In particular
$$
\kappa=\frac{\sqrt{W^2+(p')^2}}{W^3}>0.
\tag{3}
$$
Differentiating (2), using $p''=-n^2p$ and $W'=pp'/W$, gives
$$
\beta_q=\frac{(1-n^2)pW}{W^2+(p')^2},\qquad
\beta_s=\tau=\frac{(1-n^2)p}{W^2+(p')^2}.
\tag{4}
$$
This also verifies the actual Frenet torsion, rather than assigning its sign from a separate reference.

The functions $\kappa$ and $W$ have period $\pi/n$ in $q$, while $\beta$ has period $2\pi/n$ and changes sign under $q\mapsto q+\pi/n$. Its corresponding arclength period is
$$
\ell=\frac Ln.
$$
At $q=0,\pi/n$ the angle is zero. Its only extrema in a full $\beta$ period occur at $q=\pi/(2n),3\pi/(2n)$. Therefore
$$
-B\le\beta\le B,\qquad
B=\arctan(n^2\epsilon)-\frac1n\arctan(n\epsilon)
=\arctan\frac12-\frac1{10}\arctan\frac1{20}.
\tag{5}
$$
In the arclength circle of length $\ell$, the two zeroes and the two extrema alternate. The torsion changes sign and vanishes. In particular a theorem that assumes a strictly one-signed torsion cannot simply be transferred to this center.

## 2. Exact reference metric and actual asymptotic directions

For $\phi\in\mathbb R/(2\pi\mathbb Z)$ put
$$
N=U\cos\phi+V\sin\phi,\qquad
A=-U\sin\phi+V\cos\phi,\qquad
F(s,\phi)=C(s)+\rho N(s,\phi).
$$
Set
$$
k_c=\kappa\cos(\phi-\beta),\qquad H=1-\rho k_c.
$$
Equation (1) gives the exact world derivatives
$$
F_s=HT,\qquad F_\phi=\rho A.
$$
With the outward normal $N$ and the convention $\mathrm{II}_{ij}=\langle F_{ij},N\rangle$, the two forms are
$$
g=H^2ds^2+\rho^2d\phi^2,\qquad
\mathrm{II}=k_cH\,ds^2-\rho\,d\phi^2.
\tag{6}
$$
The mixed second-form entry is zero. It follows that
$$
K=-\frac{k_c}{\rho H}.
$$
There is no material twist omitted from (6); it has already been included in the actual periodic parallel frame.

We use the elementary bounds
$$
\kappa\ge\frac1{1+n^2\epsilon^2}=\frac{400}{401}>\frac{99}{100},\qquad
\kappa\le\sqrt{1+n^4\epsilon^2}=\frac{\sqrt5}{2}.
\tag{7}
$$
For the upper estimate, $W^2+(p')^2\le W^2(1+n^4\epsilon^2)$ in (3) and $W\ge1$. Hence
$$
H\ge 1-\frac{\sqrt5}{5}>\frac{11}{20}>0.
\tag{8}
$$
On a chosen lift of the closed negative-curvature band,
$$
-\frac\pi2\le\phi(s)-\beta(s)\le\frac\pi2,
\tag{9}
$$
every nonzero asymptotic direction has nonzero $s$ component: if $ds=0$, (6) would force $d\phi=0$. It can thus be parametrized by actual $s$. Its two real branches satisfy
$$
\phi_s=\pm f(s,\phi),\qquad
f(s,\phi)=
\sqrt{\frac{\kappa(s)}{\rho}\cos(\phi-\beta(s))
      \left[1-\rho\kappa(s)\cos(\phi-\beta(s))\right]}.
\tag{10}
$$
A continuous branch cannot change its sign at an interior point of the negative band. Formula (10) is used only on that band, including its continuous value zero on its boundary.

At a fold, the relative angle $v=\phi-\beta$ has derivative $v_s=-\tau$. Thus the actual folds have glancing points wherever $\tau=0$. Neither an arbitrary Cauchy inverse at such a point nor uniqueness for arbitrary fold initial data is asserted here.

## 3. A full-period lower bound for the monotone angular advance

The proof uses the actual curvature angle, not a constant-sign torsion surrogate. First,
$$
\frac9{20}<B<\frac12,\qquad |\beta_s|<5.
\tag{11}
$$
For the lower bound on $B$, $\arctan x>x-x^3/3$ at $x=1/2$, while $\arctan(1/20)<1/20$, gives
$$
B>\frac12-\frac1{24}-\frac1{200}
=\frac{34}{75}>\frac9{20}.
$$
The upper bound follows from $\arctan(1/2)<1/2$ and positivity of the subtracted term. Equation (4) gives
$$
|\beta_s|\le(n^2-1)n\epsilon=\frac{99}{20}<5 .
$$

Consider a plus-branch solution of (10) that stays in (9) on any full interval $I=[a,a+\ell]$. Let
$$
\Delta=\phi(a+\ell)-\phi(a)\ge0.
$$
If $\Delta\ge B/2$, then in particular $\Delta>27/800$. Suppose instead that $\Delta\le B/2$. The interval $I$ contains a maximum $\beta=B$ and a minimum $\beta=-B$. At the maximum, (9) requires $\phi\ge B-\pi/2$; at the minimum it requires $\phi\le\pi/2-B$. Since the full variation of the monotone function $\phi$ on $I$ is at most $B/2$, this proves on all of $I$ that
$$
-\frac\pi2+\frac B2\le\phi(s)\le\frac\pi2-\frac B2.
\tag{12}
$$
Consequently wherever $|\beta(s)|\le B/4$ one has
$$
\cos(\phi-\beta)\ge\sin(B/4)>\frac{11}{100}.
\tag{13}
$$
For the last strict bound, $9/80<B/4<1/8$, sine is increasing on this interval, and
$\sin(9/80)\ge9/80-(9/80)^3/6>11/100$.

The two zeroes of $\beta$ in the arclength period each have a circular neighborhood of radius $B/20$ on which $|\beta|\le B/4$, by the Lipschitz estimate in (11). These two neighborhoods are disjoint. Indeed each arc between the zeroes contains an extremum of magnitude $B$, so its length is at least $2B/5$, larger than the sum $B/10$ of these two neighborhood radii. Thus on every interval of length $\ell$,
$$
\big|\{s:|\beta(s)|\le B/4\}\big|\ge\frac B5.
\tag{14}
$$
Periodicity handles intervals whose endpoints cut one of the neighborhoods.

On the set in (14), equations (7), (8) and (13) imply
$$
f(s,\phi)^2>
\frac{(99/100)(11/20)(11/100)}{2/5}
>\left(\frac38\right)^2.
$$
Integrating the actual plus-branch equation gives
$$
\Delta>\frac38\,\frac B5>\frac{27}{800}.
\tag{15}
$$
This contradicts no asserted smallness; it is the lower bound in the remaining case. Together with the first case, (15) holds for every whole curvature-angle period on which the plus branch remains in the closed band. No exit, entrance, or reflection map was used in its proof.

The minus branch satisfies the same estimate for its decrease. To see this set $\widehat\phi=-\phi$, $\widehat\beta=-\beta$. It then obeys the plus equation with the same $\kappa,\rho$, since the cosine is even. All bounds and the two-zero argument hold unchanged for $-\beta$.

## 4. Uniform finite escape theorem

**Theorem.** For the actual reference (1)–(8), neither real asymptotic branch can stay in one closed negative-curvature band for an $s$ interval of length $123L/10$. In particular there is no complete forward, complete backward, or periodically winding single-branch asymptotic curve lying in that closed band.

**Proof.** On one chosen band lift, (5) and (9) place every value of $\phi$ in the fixed interval
$$
-\frac\pi2-B\le\phi\le\frac\pi2+B,
$$
whose length is $\pi+2B<\pi+1<29/7$. A plus branch existing in the band for $123\ell$ would, by applying (15) successively on its $123$ complete periods, satisfy
$$
\phi(a+123\ell)-\phi(a)>
123\frac{27}{800}=\frac{3321}{800}>\frac{29}{7}.
$$
The last comparison is exact: $3321\cdot7=23247>23200=29\cdot800$. This is impossible. Apply the same reasoning to $-\phi$ for the minus branch. The argument applies to any $C^1$ solution of the continuous branch equation in the closed band, and therefore does not assume or require a uniqueness theorem for arbitrary initial data at a glancing point. A periodically winding curve within the band could be continued for arbitrarily many such periods, contradicting the same bound. Reversing $s$ proves the backward statement. $\square$

The number $123$ is a deliberately elementary bound. It comes entirely from the displayed exact input and rational inequalities. It is not a measured numerical transit time or the result of a truncated angular calculation.

## 5. Precise limitation of the new conclusion

Each single real branch reaches a fold in bounded length. This does not identify which fold it meets, make every entrance point transverse, construct a smooth scattering diffeomorphism across glancing points, or determine transport of an infinitesimal bending amplitude.

A broken ray can change branches at a fold. The monotonicity used in this proof does not persist through that change. Thus the theorem does not exclude closed broken rays, does not provide their amplitude matching, and does not solve either elliptic Cauchy compatibility or the complete world-return equations of an isometric bending. Those statements cannot be inserted as consequences of finite escape.

In particular this proof does not establish a nonrigid infinitesimal mode, a nonlinear isometric branch, or rigidity at the fixed value $\rho=2/5$. It supplies a definite global fact about the actual negative-region principal directions that is valid despite the sign changes and zeroes of the actual torsion.
