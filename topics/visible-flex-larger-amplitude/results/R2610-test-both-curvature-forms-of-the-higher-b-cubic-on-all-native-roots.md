# R2610. Testing the curvature forms of the higher B cubic on every native root

**Price of separating the four physical jets.** Use exactly the B higher cubic of R2546, over its entire fixed time interval and on the actual closed sphere. We tested both signed curvature forms with factor $3.02378$ on every one of the 20,736 original radial, angular and time boxes. The table gives the counts of completely positive boxes per residue of the zero-based native radial index modulo 24. Every residue has unresolved boxes. This computation does not give the missing tube estimate. It is a test of the enclosure, with no evidence of a violation of the geometric inequality from any open box.

Use the R2506 endpoint equations and the additional 13 physical fourth-layer displacements from R2530 B higher. Split each R2151 time slab in four equal pieces. In each such window, for each layer, include all four cubic Bernstein controls of each touching time piece with positive overlap. For every original radial span take the absolute control hull of each active quintic and its first and second derivatives, using the derivative support $[H_{i+k},H_{i+6}]$ in the degree-five knot vector $H$ for derivative order $k$. Sum absolute Fourier amplitudes separately in each of the fifteen scalar entries and add the four layer bounds to the two ends of the R2245 correction ranges.

**Where this loses precision.** In the disk the per-mode regular mixed and angular Hessians have amplitudes bounded by
$$
 m|rf'-f|/r^2,\qquad |rf'-m^2f|/r^2 .
$$
Let $A$ bound $|f''|$ from zero to the end of the native span. The first is at most $mA/2$ for $m>0$. For $m=1$ the second is at most $A/2$ since $rf'-f=\int_0^r v f''(v)\,dv$. For $m>1$ both $f(0)$ and $f'(0)$ vanish and the second is at most $(1+m^2/2)A$. At $m=0$ use $f'(0)=0$. The run uses the latter common bound and takes its minimum with the direct interval estimate when the left radius is positive. The sharper bound for $m\ge 2$ is
$$
 |rf'-m^2f|/r^2 \le (m^2/2-1+1/m^2) A ,
$$
by integrating $|r-m^2(r-v)|/r^2$ on $[0,r]$. The same formula is valid for $m=1$.

In the first disk span the five highest component prices, over all windows, were approximately $.00131644,.01191581,.0422468,.172660,2.41071$ in regular derivative order $r,q/r,rr,rq,qq$. At the other end of the disk the last price was only $.008412$. The issue survives an exact treatment of the vanishing lower jets. In particular if $f(r)=ar^2$ at $m=2$, the mixed and angular amplitudes are both $2|a|$. The two terms of the last entry separately give $6|a|$. Keeping the signed sum through differentiation before pricing it saves that factor of three at the pole. At the waist the corresponding five absolute prices were $.000679,.001584,.081206,.007949,.052535$, rounded upward.

Use the joint rational controls of R2245 and the shortened normal at the center of the full fifteen-coordinate enclosure. Keep all first-order terms of both forms on each joint control and pay the four added boxes by absolute gradients, retaining the quadratic remainders over their combined range. Split the native tensor along the selected axis to depth at most eight, stopping further subdivisions also at 70 tests per root. A complete root requires both signs on every leaf. Results below are the direct numerical test output. Sharpening the normal projection of the second derivatives requires retaining more of their signed angular and radial dependence.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/cf41cfd830b79f4088816c6e2acac98f7affc87d/.github/workflows/larger-6b811939-true-curvature-of-the-four-layer-whole-moving-sphere.yml) · [Public run 48951846979](https://github.com/Rogerhu12/math-research-public/actions/runs/48951846979). The program pins the source archives and the two R2245 correction hashes. SHA256 of the two physical NPZ arrays by chart, followed by residue, roots, complete roots, positive leaves, unresolved leaves and JSON SHA256.

```
0 1f07889181a57dc203bcbd61f0f724fbc435f91073b34964b8000ffbe057c7d6
1 4b3fc200849d2d1805468b632b839807b5046bd4fa3a7edbb036a7a9216649f9
0 900 690 6791 4820 ee3b608990c5ff3d364ec75ba3883cd575c3e89278fb9384e8233476190d06b3
1 900 691 6832 4779 98dce7031c91ceadcfb8b693850e82393112837fd38e889039aa7c2a08ab1e51
2 900 695 6862 4579 bde72eaa302513da4707f5cb6917626b8462330262cad391d6130af2f508ed13
3 900 702 6939 4419 7abacbf2c92db783fcf4de723df99fddc33b44bfb79097fd0a3c0e19323daf38
4 900 701 7032 4285 2f616b1c5d6dafa6f8751d1b8fc50fd394bbd1d056c169173f9419f85575aca2
5 900 706 6926 4230 bf2909203c315ce8652e000dbfb8e023df63bc544a4adf723691ef42e4ad45ee
6 900 705 6944 4257 4dc83a2569b4dbad53df268d23624b320fddd553343e6275f1f131af00148af0
7 900 705 6999 4300 87a21e86e20b8efc305fbd8e7fba7e71f04b8216adaa00d1e7ad07a85a5b2bd7
8 864 683 6655 3995 070e1fa09771ee9eca34b56e244bb4768cc3e8638dbe0b87329fc893b60caf44
9 864 682 6699 3961 f027972e0192f5afba9ba5ee7753afa5657734769c4d3487d422a985cdb56eca
10 864 687 6631 3953 ca2037ca9549c77c9e9c93bdc177f086fc5dfadb42f789b2f823ce39dc311919
11 864 689 6764 3927 7eab35e065775b2f833b9929603ff703cdf58bb35f59fa836b6187d92b3283b2
12 864 691 6801 3914 ce34b292f30ce4a2b99bf2c5a5e77bc716a6ca98fa89816869d15ee211584152
13 864 684 6855 3993 64d2b79de3230671c4a8c230c1c3738d7e5c2c0b64104d4774ea09b6cdda78c9
14 864 683 6773 4065 0221336f4b728ac931bc0da7b8952d236a725ad57c3e4ca89b53875c740dac5e
15 864 680 6751 4192 2bfa820d23bae4491ffef2a3bee444bb39184e43bccc3113c8a85c03a79acd74
16 828 662 6307 3683 958ccd781aa8bc05e460af22a5258bac2a68f5cfad75b3fad48c56c9fa0bc52f
17 828 661 6414 3674 6bf640516151b55f0989acad0c27a11e879c72fcc32de0c4aba509325e25c873
18 828 662 6359 3729 a96b48aaf4d88207f9e03138fb8f7ee2218ae1a6e61008a8dc461582d19930a6
19 828 657 6354 3765 323c4145735da86c0592906b6e9b22d670176a86e47e9f35c1c069ac2265bf88
20 828 658 6348 3795 5c28e9852c2b99f92a479fda3cccebecbe4b8738bf7e65e6280c56e8a7633329
21 828 653 6389 3784 9296968ea9699ab0c186dc2b0088074f00932badcf9807c9d4fa4ae5a67b0735
22 828 656 6362 3809 ccee9238a7e62a259121165b29f31196755ea9dc278c1ca409ca239ad49d3755
23 828 652 6329 3859 986185b5c0b67ff1f85c83799a81b61d2c4bc65bc35049ccc0899c5f5cca1896
```
