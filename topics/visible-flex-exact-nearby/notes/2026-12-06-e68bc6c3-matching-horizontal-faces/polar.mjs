import {amended} from "./donor.mjs";

await amended("side-ann-polar.mjs","9ca83e25c8c2f3a23512e71ac3e8c5e1b409c504c1e399e5d0631582ffa1d922",[
 [".385*.0078125**3*bound",".385*((G.knots[2]-G.knots[0])/2)**3*bound"],
 [
  "if(String(G.knots)!==\"0.4375,0.4453125,0.453125\"||G.coordinate!==\"fixed\"||String(v.knots)!==\"0.4375,0.453125,0.46875\")throw Error(\"atlas\");",
  "if(G.coordinate!==\"fixed\"||G.knots.length!==3||v.knots.length!==3||G.knots[0]<v.knots[0]||G.knots[2]>v.knots[2]||G.knots[0]+G.knots[2]!==2*G.knots[1]||v.knots[0]+v.knots[2]!==2*v.knots[1])throw Error(\"atlas\");\nconst target=Number(process.env.R422_POLAR_RADIUS||1.31);"
 ],
 [
  "Y.find(y=>y>=1.31)",
  "Y.find(y=>y>=target)"
 ],
 [
  "W[start]>1.315||W[end]<1.482||W[end]>1.49",
  "W[start]>target+.03||W[end]<1.42||W[end]>1.4900001"
 ],
 [
  "k[0]<I(\".85\")[0]||k[1]>I(\".88\")[1]",
  "k[0]<I(\".75\")[0]||k[1]>I(\"1.1\")[1]"
 ],
 [
  "ah>.48",
  "ah>.50"
 ],
 [
  "(.26+2*ah",
  "(.36+2*ah"
 ],
 [
  "+.14*dk",
  "+.15*dk"
 ]
]);
