# A complete position shoulder with certified curvature and inward normal support

**Status: proved on one fixed annulus and on both complete R1876 disks.** Put $r=.331$ and $W=\operatorname{diag}(1.5,1.5,1)$. There is one explicit strongly spatially $C^2$ annulus at every time. Its absolute principal curvatures are below $2.720$, its initial radius is below $1.64218$, its material area factor exceeds $.2512$, and
$$
 W(X-rN)\cdot N>.103.
$$
Both complete R1876 disks in their original placements satisfy the same last inequality. This statement does not yet identify the annular boundary jets with either physical cut.

Use the unshifted first Cartesian word with the actual finite boost of R1892. Freeze the output integer array of section 4 of the interval producer cited below. At $x_i=i/15$, $0\le i\le48$, it specifies each component of position, first and second meridian derivative. Each is a cosine polynomial of degree 24 in $\arccos(1-2t)$ and a real trigonometric polynomial of degree 48 in $q$, with integer coefficients divided by $2^{48}$. Join adjacent triples by degree-five Hermite interpolation. These common endpoint jets make the annulus spatially $C^2$. In Bernstein coordinates of one interval, the first three controls are $X,X+U/75,X+2U/75+H/4500$. The last three are the reflected construction with the sign of $U$ reversed. All control differences and angular derivatives are formed as integers before floating evaluation.

The eight directed sections cover $128\times768\times768$ closed cells in temporal cosine angle, material angle and meridian. On each of six Cartesian jets $X,U,V,H,J,Q$ enclose the eight vertex values and add the tensor linear interpolation remainder. Each coordinate remainder is its squared mesh width times the supremum second derivative divided by eight. Harmonic squared frequencies and second Bernstein differences give those suprema by absolute coefficient sums. Arb encloses every trigonometric table entry within $2\,10^{-15}$ of its binary value. The separable contractions have lengths at most 97,25,6. Conversion and contraction errors are bounded by $2\,10^{-10}(1+\sum|c|)$, with the largest Bernstein row sum used per component.

For midpoint columns $U,V$, write $u=|U|$, $z=U\cdot V/u^2$, $b=|V\times U|/u$. The frame $(U/u,(V-zU)/b)$ is orthonormal there. If $d_u,d_v$ bound the column errors, its true least singular value is at least $1-\sqrt{(d_u/u)^2+((d_v+|z|d_u)/b)^2}$. Orient $N$ by $V\times U$. For cross-product midpoint length $w$ and error $e<w$, the normal error is at most $e/\sqrt{w(w-e)}$ by expanding the squared vector difference. Apply these bounds to $H/u^2,(J-zH)/(ub),(Q-2zJ+z^2H)/b^2$, then add the operator-norm error of their scalar normal components and divide by the squared least singular value. The program separately encloses $W(X-rN)\cdot N$ and initial norm. There were zero unresolved curvature cells. For error control in these scalar operations the midpoint divisors satisfy $u>.12,b>.30,w-e>.065$ and the least singular value exceeds $.55$. The verified component coefficient sums give $|U|<.622,|V|<2.317$ and total Hessian norm below $4.1$.

Sections $0,3,7$ rounded a different integer array. Direct exact Bernstein differences between its array and section 4 give position differences below $6\,10^{-14}$, first derivative differences below $7\,10^{-12}$ and all second derivative differences below $5\,10^{-10}$ in norm. The area and column bounds give least material singular value $>.104$. The induced normal difference is below $10^{-10}$, so the change in absolute principal curvature is below $10^{-6}$. The preceding rounded conclusions refer to the section-4 input throughout.

For the northern disk, integrate the certified radial derivative of R1884 from its original pole position. A degree $(24,61,48)$ retained polynomial for height is bounded by its $80\times160\times256$ cosine and angular grid, the same second-derivative interpolation estimate, the omitted radial derivative bound and the stated arithmetic allowance. This gives $Z<1.535170$ everywhere. By R1916, $X\cdot N\ge .404|N_{xy}|+.92226N_z$ with $N_z>0$. Thus $WX\cdot N=1.5X\cdot N-.5ZN_z\ge .606$ and $rWN\cdot N\le .4965$. Central inversion gives the southern assertion.

The immutable source is `.github/workflows/larger-6b811939-osc-frozen-metric.yml` at commits `786ff156eb50ea57d50fe14bfd98ebb5e9486ed6` and `9ef4c0070dedc063321811eca9c29619e36eb6a1`. Run 48811414480 has sections 0–7, in order, with out-of-tree ZIP SHA256
  
`e2b104d8c54e81a85e05cdc9d8f870deff6dd5665481fcfb5c6bf1a92a598e47`  
`ada2cb507226b9e3a6bbfec2abe1226d5680bf812fccbedf099dd1f364cb156d`  
`b882dd5372c00b83588ea6830210015eea62d26e3f910bd4485c0ab09b0618c7`  
`e820ba9dc5ba6d2881f06617755d826f3f2bafc5522383600bc5a0aebe2e53fd`  
`c639d25a1b698a0d7e42843f194cf2d78ae0a0802e7ef135b34b921db480e286`  
`1c9fe6b554059cb37cb49054053fd839c615c6386d8c15711a58ba68a3360502`  
`44ac56a67f1f3aa816eb6cea6de010f3b84db5b93a7746abdb332ab0512c2ea4`  
`d48d550161028912a4a07a5f84a1d42a0396740789e918c43691e27287c92210`. Run 48812403103 compares the two stored arrays and reconstructs the actual disk boundary from the exact binary R1872 inputs by $2^{110}$-scaled integer products. Its ZIP SHA256 is `f7be50da764dfbd27fc007339fa7dbb1520f2292c83ea0460f5694b946c774f2`.
