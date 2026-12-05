# An enlarged round receiver and its moving nonround isometric caps preserve both hard normal orders and a diameter budget

Use $S=1.69$, $\alpha=.68$, $r=.36$, $h=.92+.08t$ and $H=1.715+.076t$ for every real $0\le t\le1$. The north pole is $(0,0,H)$. Write $b=Sh$ and $d(\eta)=\sqrt{1-h^2\sin^2\eta}$. With $E$ the incomplete elliptic integral of the second kind, put
$$
X(\eta,\psi)=\big(S E(\eta,h^2),b\cos\eta\sin(\psi/h),H-b+b\cos\eta\cos(\psi/h)\big).
$$
On the original material cap $\cos\eta\cos\psi\ge\cos\alpha$ take the component around $(0,0)$. All these cap metrics equal $S^2(d\eta^2+\cos^2\eta\,d\psi^2)$, including the complete marked boundary. At $t=1$ the material rim is a horizontal circle of radius $1.69\sin(.68)>1.0626$. The same formulas apply to the reflected lower cap. [Enlarged cap and physical collars](../scripts/r939_construct_an_enlarged_final_round_receiver_and_a_new_initial_nonround_receiver_on_the_same_intrinsic_disk_with_guarded_physical_center_collars.py)

The outer normal is $N=(h\sin\eta,d\sin(\psi/h),d\cos(\psi/h))$. Use as the retained cap a level region of its inward center $C=X-rN$. In particular the following region contains the cap and the full upper donor used through the restoration window of half-width $.00255$:
$$
 C_z\ge Z_t=H-b+(b-r)\cos(\alpha/h)-.00735,\qquad |\psi/h|<\pi/2 .
 \tag{1}
$$
Use the component containing the pole and the branch $|\eta|<\pi/2$. To verify the location of this cut, set $v=\cos\eta=\cos\alpha/\cos\psi$ on the original rim. Its center height above $H-b$ is $(bv-rd)\cos(\psi/h)$. It is nonincreasing on $0\le\psi\le\alpha$. Indeed $\tan(\psi/h)/h\ge\tan\psi/h^2$ and differentiation reduces the sufficient inequality to $bvd\ge r(1+h^2v^2)$. Here $v,d\ge\cos(.68)>.77$, so the left side exceeds $.92$ while the right side is at most $.72$. At $h=1$ the product is constant. Symmetry gives its minimum at the weak axis. The selected inward-center height is $.0048$ below this minimum. The inequalities in (1) also enclose the donor samples in the open restoration window.

For the entire region (1), the following simultaneous estimates hold:
$$
 \begin{split}
 |X|&<1.775+.022t-.00595,\qquad X_z>1.2439,\\
 |\eta|&<.72915,\qquad \min_i |\kappa_i|^{-1}>1.4674 .
 \end{split}\tag{2}
$$
At $t=0$, $|X|<1.75055$ on that full region. These are hard-cap estimates. Control of the intervening free annulus is a separate condition.

To prove (2), write $A(v)=S E(v,h^2)-rh\sin v$ and $D(v)=b\cos v-rd(v)$ for $v=|\eta|$. The former increases and the latter decreases on the strip. The allowed interval ends at the unique $v_*$ with $D(v_*)=Z_t-H+b$. At fixed $v$, the center norm is largest at $\psi=0$ because $H>b$. Its square there is $F=A^2+(H-b+D)^2$. Direct differentiation yields
$$
 F'/2=(Sd-rh\cos v)B,\qquad B=S E(v,h^2)-h\sin v(H-b+b\cos v)/d,
$$
and $d^3 B'=S(1-h^2)-h(H-b)\cos v$. The last expression is nondecreasing, $B(0)=0$, so $F$ reaches its maximum at $0$ or $v_*$. The physical norm is at most $r+\max\{H-r,\sqrt{A(v_*)^2+Z_t^2}\}$. Also
$$
 X_z\ge Z_t+rd(v_*)\frac{Z_t-H+b}{b-r}.
$$
The two principal radii are $Sd/(h\cos v)$ and $Sh\cos v/d$. The second is the smaller and decreases in $v$. All bounds remain valid with a slightly lower fixed cut in each time interval. The executable rational interval proof uses 512 closed time intervals, positive-denominator division, integer roots, Taylor bounds and 44 bisections. It uses $E(v,h^2)\le v-(h^2/2)(v/2-\sin(2v)/4)$. For the upper bound on $A$, its monotonicity permits evaluation at the right end of the root bracket. The largest fixed-point errors and output thresholds are checked in the executable using integers of scale $2^{64}$. [Directed interval verification](../scripts/r939_enclose_the_entire_moving_enlarged_spindle_caps_including_both_true_hard_collars_at_every_real_time.mjs)

For injectivity of the full normal tube, at offset $w\in[-r,r]$ replace $A,D$ by $A_w(\eta)=S E(\eta,h^2)+wh\sin\eta$ and $D_w(\eta)=b\cos\eta+wd(\eta)$. On the fixed enlarged rectangle $|\eta|\le.74$, $|\psi/h|<\pi/2$ one has $A_{w,\eta}>0$ and $D_w>0$. At fixed first coordinate $A_w$ the derivative of $D_w$ with respect to $w$ is $1/d>0$. The attainable intervals of $A_w$ on the symmetric strip expand as $w$ increases. Thus two different signed offsets cannot meet, and the remaining longitude is recovered uniquely. Together with the principal-radius bounds this gives the two-sided embedded normal tubes on the retained caps. To obtain the ordered rolling-ball inequalities also at their cut edges, observe that the slope of $D_w$ as a function of $A_w$ is $-h\sin\eta/d$ for both $w=-r$ and $w=0$. This slope decreases, so each corresponding profile is concave. Rotating its tangent support line about the first coordinate axis gives a support plane with outer normal $N_i$ at every point of either profile. For two material points $i,j$ this yields $(X_j-C_i)\cdot N_j=r+(C_j-C_i)\cdot N_j\ge r$ and $(X_i+rN_i-X_j)\cdot N_i\ge r$. Thus both complete hard-cap ball orders follow for every pair. For any retained upper shoulder with $z\le.485$, (2) gives a vertical separation greater than $.7589>2r$ from the upper cap. This excludes every ordered cross normal-ball penetration with that shoulder. Reflections give the corresponding opposite-side statements.

If a completed moving sphere has initial diameter at most $3.55$, its terminal poles already imply an unmarked Hausdorff displacement at least $(2(1.791)-3.55)/2=.016$ after every rigid motion. The conditional diameter argument uses only the two terminal poles. A bound on the initial free bridge, reach of the entire closed body, and approximation of the same metric on that bridge still require separate proofs.

The directed verification completed in [run 47504103605, job 145624400326](https://github.com/Rogerhu12/math-research-public/actions/runs/47504103605/job/145624400326). With denominator $2^{64}$, the all-time lower numerators for radial room, physical height and least principal radius are $109887830907840100$, $22946195480132811501$ and $27069681800203756342$, respectively. The initial radius upper numerator is $32291835063334456880$.
