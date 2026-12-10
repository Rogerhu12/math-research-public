# R57.406. The signed ratios glue on the short inert step, including the phase at a zero

For sufficiently large inert $p$, put $N=p+1,\ m=N/2,\ h=N/4$. Let $d=b\ell$ denote the two pairs of R401. Use the fixed signed ratios
$$
                 R^{\rm sgn}_d(j)=\frac{Y_d(j)}{\ell^{2j+1}Y_b(j)} .
$$
Their squares are the original $R_d(j)^2$ of R392; no compatibility with the particular 2-adic signs of R392 is presumed. We will prove the **exact** interpolation
$$
 \left(\frac{\ell}{p}\right)^v R^{\rm sgn}_d(hv)
        =\frac{Q_{0,d}(v/2)}{Q_{0,b}(v/2)}\qquad (v\in\mathbf Z_{\ge0}) . \tag{1}
$$
The functions $Q$ are those of R404. The right hand side is bounded and analytic on the closed unit disk, with order $m_{d,p}$ at zero. Thus the two families really combine on the short step after just the stated quadratic phase. For example, the very same signed samples for both splitting types now admit integral interpolation after the explicit corrections in R402 and (1). We cannot deduce the phase by taking the ratio at the central target value: that value vanishes for both original curves.

## 1. Polarization on one fixed grid

Fix one of the four integers $a$ and work with even periodic weights $c(l)$ on the lattice $l/(2\sqrt a)$, $l\in\mathbf Z$, with algebraic entries, period fixed independently of $p$. Use
$$
 f(ix)=\sum_l c(l)e^{-\pi x l^2/(4a)},\qquad
 F(z)=\frac{f(ix)}{C\sqrt{1+w}},\qquad z=\sqrt{2\Phi}\,w .
$$
This includes each original or reference on its own grid, multiplied by the fixed scalar $a\sqrt{\nu_a}$ in R404 as needed. We only need finitely many weights and their sums; take $p$ away from all the old levels and coefficient denominators. As in R404, define $Q^f_e(n)$ by
$$
 k![z^k]F=M_p(k) Q^f_e(n),\qquad k=Nn+e,\quad e=0,m.                  \tag{2}
$$
We first justify the analytic construction jointly for these weights.


With $H_k$ the Hermite polynomials, put $M_k^f=\sum_l c(l)e^{-\pi l^2/(4a)}H_k(\sqrt{2\pi}\,l/(2\sqrt a))$. The Mehler series
$$
         \mathcal E_f(z)=C^{-2}\sum_{j\ge0}
                          (M_j^f)^2\frac{w^j}{2^j j!}
$$
is a centered modular section of weight one. In detail, in the sum and difference variables $H,L$ the Gaussian has exponent
$-\pi(x H^2+L^2/x)/(8a)$
and the weight is periodic in both variables, including their parity constraint. Poisson summation in $L$ with an even common period $P$ gives the factor $\sqrt{8a}/(P(1+w))$ and a sum with periodic coefficients and exponent
$-\pi x(H^2+(8aY/P)^2)/(8a)$.
After clearing the fixed denominators this is a rational dilation of a weighted square-lattice theta series, with algebraic periodic coefficients (extend by zero off the sublattice). Hence $\mathcal E_f=A$ times a weight-zero algebraic function regular at the marked center, integral there away from a fixed set, as in R404. By the elementary generating identity of R399,
$$
          (2k)![z^{2k}]\mathcal E_f
                         =4^k(k![z^k]F)^2 .                            \tag{3}
$$

For use of the R397 pole calculation we need the **entire $p$-isogeny trace zero**, not merely modularity. This holds for the weighted square lattice at every large inert $p$. To see it, replace the weight on $\mathbf Z[i]$ modulo a fixed $M$ by its unit average, which does not change the series. Stratify the nonzero indices $\alpha$ by the ideal $\mathfrak g=((\alpha),(M))$; on writing $\alpha=\gamma_{\mathfrak g}\beta$ for a fixed generator, the new weight is a function on $(\mathbf Z[i]/((M)/\mathfrak g))^\times$ invariant by all Gaussian units. Expand it in characters. Thus the positive coefficients come from finite ray-character theta series of $K$, with at most old Euler factors deleted and fixed rational dilations.


By the classical Hecke theta theorem (T. Miyake, *Modular Forms*, English ed. 2006, Theorem 4.8.2), the theta series of a primitive such character $\eta$ has character $\chi_{-4}\eta|_{\mathbf Q}$. Include its modular constant when present. Its positive coefficients satisfy $U_p\theta_\eta=\eta((p))V_p\theta_\eta$ there: divisibility of an ideal norm by $p$ requires the ideal factor $(p)$ of norm $p^2$. The diamond term in $T_p$ is $-\eta((p))V_p\theta_\eta$. Thus $T_p$ is zero, including the constant, since a modular form of weight one with only constant expansion is zero. Deleting old Euler factors is a finite combination of old dilations by inclusion-exclusion. All the dilations commute with the good correspondence on a sufficiently fine marked level: a prime-to-$p$ isogeny bijects the cyclic $p$-subgroups and the two quotients commute. The positive coefficients therefore give the entire equality of modular forms, again by the constant argument. This proves trace zero for our series, since the geometric sum of pullbacks is $pT_p$ in the usual normalization. This argument works as well for $f+f'$ on the same grid, not only the original pure marks.

Consequently R397 applies to $\mathcal E_f$ at $2k=Nv$, with the common R400 coordinate, in the form
$$
 (2k)![z^{2k}]\mathcal E_f=
 \frac{(2k)!\binom{2k}{v}}{\kappa^{2k}(ps_0)^v}\,J^f(v),             \tag{4}
$$
where $J^f$ is integral and overconvergent. Indeed after the common algebraic differential normalization the old section is integral, and its trace vanishes for every lift. At the outgoing marking one can use the incoming labels with the inverse Frobenius permutation: trace zero holds for every marking. These are exactly the inputs to the residue proof of R397. The valuation of the prefactor in (4) is twice the valuation of $(2k)!/(2k-v)!$ by R397 §3. Thus (3) supplies the same bound needed in R404 (5), which proves the entire R404 interpolation for $Q^f_e$ in (2) by that proof. In particular $Q^f_e$ is constant modulo the maximal ideal on $\mathbf Z_p$. This construction is linear in $f$, by the integer values and continuity.


## 2. The transition function between the two parities

Let $\Gamma_p(1+z)=(-1)^{1+z}\prod_{1\le i\le z,\ p\nmid i}i$ at integers $z\ge0$, continued on $\mathbf Z_p$ (Morita's gamma function). Continuity here also follows directly: on adding $p^l$ with $l\ge1$ the new unit product is $-1\bmod p^l$, canceled by the sign, by inversion in the unit group. Write $g(z)=-\Gamma_p(1+2z)/\Gamma_p(1+z)^2$.

For $e=\epsilon m,\ \epsilon=0,1$, put $k=Nn+e,\ v=2n+\epsilon,\ z_0=pn+e$. Comparing (2)–(4) gives
$$
 Q^f_e(n)^2=4^{(1-p)n-e}(2z_0/s_0)^\epsilon\, g(z_0) J^f(v).           \tag{5}
$$
Indeed divide the factor in (4) by $4^k M_p(k)^2$ and apply R404 (5). After the power of 4 the quotient is
$\binom{2z_0}{z_0}\binom{2n}n^{-1}(2z_0/((2n+1)ps_0))^\epsilon$.
Omitting multiples of $p$ in the first binomial leaves $g(z_0)$, with extracted factor $p^\epsilon(2n+\epsilon)!/n!^2$. This proves (5) at integers and hence throughout $\mathbf Z_p$, since $4^{1-p}\in1+p\mathbf Z_p$.


Compare $n=v/2$ in the first sector with $n'=(v-1)/2$ in the second. The corresponding $z_0$'s are $z=pv/2$ and $z+1/2$. The ratio of powers of 4 is $1/4$: the principal square root of $4^{p-1}$ is $2^{p-1}$. Using $\Gamma_p(2+2z)=-(1+2z)\Gamma_p(1+2z)$ gives
$$
  Q^f_m((v-1)/2)^2=-s_0^{-1}D(v)^2 Q^f_0(v/2)^2,\qquad
         D(v)=(z+1/2)\frac{\Gamma_p(1+z)}{\Gamma_p(3/2+z)} .           \tag{6}
$$
Here $D(v)$ is a unit. Polarization by $f+f'$ gives the identical formula with the two squares replaced by products for $f,f'$. In particular once a single calibrating row has its phase determined, the mixed relation forces that same phase for the whole grid.


## 3. The phase at zero

Use $f_*(ix)=\theta_3(x/(4a))$ in the real convention; it belongs to this grid. Write $b_j=[z^j]F_*(z)$, so $b_0$ is a nonzero algebraic number and a unit for all large $p$. We determine $b_m/b_0\bmod p$ by a short computation with the Hasse invariant. The same computation holds for any $f$ on the grid.

Put $a_0=C^2(1+w)$ as the local weight-one frame and denote by $\mathcal H$ the Hasse invariant, of weight $p-1$ and expansion 1. Its scalar $H$ in this frame is
$$
  H=H_p(1/2+X) A(X)^{p-1},\qquad
  H_p(\lambda)=\sum_{i=0}^{(p-1)/2}\binom{(p-1)/2}{i}^2\lambda^i ,
$$
where $X$ is the centered Legendre parameter, by the Cartier coefficient of the Legendre cubic with the $\vartheta_3^2$ frame normalized at $\lambda=0$. One has $H_p(1/2)=0$ by supersingularity. Its derivative $h_0=H_p'(1/2)$ is a unit: the mod $p$ Legendre equation $((1-4X^2)y')'=y$ recursively determines the polynomial of degree less than $p$ from its first two terms. Thus $H_p(1/2+X)\equiv h_0 B(X)$ through degrees $<p$, by the recurrence. As $A^p\equiv1\bmod X^p$, this says $H\equiv h_0 z\bmod z^p$ in the truncated frame. Only jets through degree $m+1<p$ of the frame and parameter are needed; these are integral at $p$ by R389's explicit period coefficients. Use any regular local lifts of these jets. In particular no integrality of the untruncated period at a supersingular prime is implicit here.


For a weight $k$ form $f$ define the mod $p$ operator of weight increment $p+1$
$$
 \mathcal T_k f=8a\left(\mathcal H\,q\frac{d f}{dq}
                 -\frac{k}{p-1}f\,q\frac{d\mathcal H}{dq}\right).
$$
Use any modular lift of the Hasse invariant such as $E_{p-1}$ before reducing. This is the first Rankin–Cohen expression, modular also for half weight by cancellation of the derivative of the automorphy factor; the level and all multipliers are fixed and tame. It acts as $8a q\,d/dq$ on expansions. In the chosen frame the derivatives of the frame cancel for the same reason. Its scalar action on a weight $k$ coefficient function $b(z)$ is therefore
$$
                    a\big(H b'+k H'b\big)\pmod p ,
$$
since $(q\,dz/dq)/a_0^2=1/8$ by $z=\pi C^4 w/2,\ \tau=i(1-w)/(1+w)$. All these computations need only the indicated jets. As $H$ vanishes simply, the ideal $(z^{m+1})$ is stable. Thus through degree $m$ the operator acts as $a h_0(z\,d/dz+k)$.

On our grid $8a q\,d/dq$ sees only integer squares. Hence
$\mathcal T^m f=\mathcal H^m \mathcal T f$
modulo $p$: the weights agree since $(m-1)(p+1)=m(p-1)$, and the expansions agree by $l^{2m}=l^2\bmod p$. The expansion principle can be applied after multiplying by the same $\vartheta_3$ on both sides as in R402. In degree $m$, on the left the weights reduce successively to $1/2+i$, so the product of factors $m+1/2+i$ for $0\le i<m$ is $m!\bmod p$. The right side uses the constant term of $\mathcal T f$. We obtain
$$
              b_m\equiv \frac{h_0 a^{1-m}}{2m!}\,b_0\pmod p.           \tag{7}
$$


For the calibrator, $Q^*_0(0)=b_0$ is a unit and $Q^*_m(0)=\kappa^m b_m$ by (2). Both are units by (7). On the entire unit disk of rational arguments their reductions stay fixed, by R404. Also
$\Gamma_p(1)/\Gamma_p(3/2)\equiv1/m!\bmod p$
since $m$ is even and $3/2\equiv m+1\bmod p$. Therefore by (6)
$$
 \tau_{a,p}=
       \frac{Q^*_m((v-1)/2)}{D(v)Q^*_0(v/2)},\qquad
 \tau_{a,p}^2=-1/s_0,\qquad
 \tau_{a,p}\equiv\kappa^m h_0 a^{1-m}\pmod p .
$$
Indeed $D(v)\equiv1/(2m!)$ throughout. The two roots of the same unit are distinct modulo $p$; this proves independence of $v$, with **one** phase per grid. The polarized identity after (6) and the unit calibrator give
$$
            Q^f_m((v-1)/2)=\tau_{a,p}\,D(v) Q^f_0(v/2)
                         \quad(v\in\mathbf Z_p)
$$
without dividing by $Q^f_0$. The same $\kappa,h_0,s_0$ work on all grids. Thus $\tau_{d,p}/\tau_{b,p}=\left(\frac{\ell}{p}\right)$ exactly, by Euler's criterion and $1-m=-(p-1)/2$. At even $v$ equation (1) is direct from R404 (1). At odd $v$ the last two formulas give precisely (1), completing the proof. This gluing removes independent half-step signs. It does not prove a nonzero first derivative for unbounded $p$.
