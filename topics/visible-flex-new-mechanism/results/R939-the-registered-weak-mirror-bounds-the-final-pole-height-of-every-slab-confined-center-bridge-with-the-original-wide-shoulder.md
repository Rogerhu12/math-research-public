# The registered weak mirror bounds the final pole height of every slab-confined center bridge with the original wide shoulder

**已证明。** Fix the true negative shoulder from definition `6fd6b36e98672f8184b14464a9ddf545f121216c1fd7fdaf6c6e5171dd5311c3`, ring 23, and the initial spindle with $S=1.10$, $h=0.69$, $H_0=1.30$. Use the two center-height sections of the preceding five-frame reconstruction at the archived binary64 values $z_0=0.184701580008455$, $z_1=0.7010348275316707$, with $r_0=0.2997$. Assume the actual initial body lies in $|y|\le W=0.740$. Between these sections its positive weak mirror has a positive center support $h(z)$ and outward normal with positive horizontal component. The parallel $X=C+r_0N$ has increasing physical height and continues to the true original shoulder and the true disk. At final time the same material mark of ring 23 is the strong-axis mark, with the terminal pole at $(0,0,H_1)$. The initial diameter is $D_0$.

If the actual reach is at least $D_0/10$ and the two induced metrics lie between $(1-10^{-6})g$ and $(1+10^{-6})g$ for any common positive material tensor $g$, then **$H_1<1.430918$**. At $H_1=1.465$, any common relative tolerance must exceed $0.0123231$. Alternatively the same tolerance $10^{-6}$ requires $W>0.755789$. With the additional absolute reach $0.288$, the corresponding necessary values are $H_1<1.398415$, relative tolerance above $0.0240584$ at $H_1=1.465$, or $W>0.771014$. These statements quantify over all weak-mirror shapes satisfying the hypotheses and all intermediate controls. They leave terminal heights $1.30$ and $1.36$ available to this test.

## A length upper bound for every intermediate turn of the weak mirror

On the center mirror put $q=h'/\sqrt{1+h'^2}$. Then the outward normal in the radius-height plane is $(\sqrt{1-q^2},-q)$, and the actual outer length from lower to upper section is
$$
L_X=\int_{z_0}^{z_1}(\sqrt{1-q^2}+h' q)\,dz-r_0[\arcsin q]_{z_0}^{z_1}.
$$
Indeed $C_z$ has length $(1-q^2)^{-1/2}$ and $X_z=(1-r_0q')C_z$. The magnitude of the normal curvature in this mirror is $|q'|/(1-r_0q')$. Reach at least $r$ therefore implies $q'\le B=1/(r_0+r)$. For $r\le r_0$, each inward tangent $r$-ball has center $C+(r_0-r)N$. Its positive-side support in the weak direction implies $h\le U=W-r$. Write $q_i=q(z_i)$ and $h_i=h(z_i)$. Then
$$
q_1-B(z_1-z)\le q(z)\le q_0+B(z-z_0),
$$
intersected with $[-1,1]$.

For completeness take the graph $l(z)=O_h-\sqrt{B^{-2}-(z-O_z)^2}$ of the circle of radius $1/B$ through the two ends, choosing the center above both support values $h_i$. Its normalized slope $q_*=B(z-O_z)$ has the prescribed displacement $h_1-h_0$. Since $q-q_*$ is nonincreasing and $q\mapsto q/\sqrt{1-q^2}$ is increasing, the derivative of $h-l$ changes at most once from positive to negative. Both endpoints agree, giving $h\ge\max(0,l)$. For any differentiable $\psi\ge h$, integration by parts yields
$$
L_X\le \int\max_q\{\sqrt{1-q^2}+\psi' q\}\,dz
+B\int(\psi-\max(0,l))\,dz
+[(h-\psi)q-r_0\arcsin q].
$$
The maximum is over the preceding pointwise corridor. The implementation chooses $\psi=U$. The outer hard disk segment has exact length $Sh\theta$ with $\cos\theta=(z_1-H_0+Sh)/(Sh-r_0)$, $h_1=(Sh-r_0)\sin\theta$, and $q_1=-\cos\theta$. The lower shoulder segment is the actual arclength between material ring 23 and the center cut on the weak mirror. Their sum bounds an available complete initial path from the marked ring to the pole.

## True material comparison and directed evaluation

At the final mark the world chord is $d_1=\sqrt{R_{23}^2+(H_1-Z_{23})^2}$. The common material metric gives $d_1\le\sqrt{(1+\varepsilon)/(1-\varepsilon)}\,L_{\rm initial}$. This uses the distance between the same two material points. It allows all intervening material coordinates and any positive common metric, including metrics without a rotational action. The antipodal original hard marks give $D_0\ge2R_{23}$, hence $r\ge R_{23}/5$. Lowering the required reach to the directed radius $0.27643821857450$ in this argument preserves necessity. The calculation used the slightly larger directed binary/rational lower value in the receipt.

| Assumed reach | Initial ring-to-pole path upper bound | Largest admissible $H_1$ upper bound | Necessary $\varepsilon$ at $H_1=1.465$ |
|---|---:|---:|---:|
| Forced by the original hard diameter | 1.914234 | 1.430918 | $>0.0123231$ |
| At least $0.288$ | 1.891893 | 1.398415 | $>0.0240584$ |

The native mirror enclosure propagated the original ring equations with outward-rounded order-seven time polynomials and covered the true lower center cut by 254 subcells. It bounded the true initial shoulder contribution by $0.001617$ and the true upper disk contribution by $0.922109$. The dual integrals use 2,048 outward-rounded physical-height panels. Width enters the bound linearly with positive slope $B(z_1-z_0)-q_1+q_0$, giving the displayed necessary widths. The code and archive retain even the negative signed gaps at the two lower terminal poses.

Run 47504524153, job 145625720604, commit `8c44d88cb0bf1f69c2f459758f663045435811f7`, used 8.674796216 science seconds. Artifact 15925807880 contains the 6,269-byte summary with SHA-256 `ec0ddb3feaadbf9dd71297b6d845c98133f76498793c3917a8bf3e073c8a54af`. Its 3,907-byte ZIP has SHA-256 `b37da710499a2b1fe3ef0a51c20536aac60d8a91ce6c8cb563f8e15c039961e5`.

[True shoulder chart and two rolling offsets](R939-the-original-wide-shoulder-has-two-positive-center-height-and-longitude-charts-and-fits-a-smaller-initial-diameter-budget-on-every-retained-normal.md) · [Official run](https://github.com/Rogerhu12/math-research-public/actions/runs/47504524153)
