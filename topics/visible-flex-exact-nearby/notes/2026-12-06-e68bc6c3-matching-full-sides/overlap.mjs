import {amended} from "./donor.mjs";

await amended("side-overlap.mjs","2cce2094bba097e2c3ec70f37b1dad985d87722585d6d8bb7c45a0ef09b1554a",[
 [
  "tags=[\"m\",\"zero\",\"p\"],rr=",
  "tags=[\"m\",\"zero\",\"p\"],k1=Y.findIndex(y=>y>=Math.max(Number(process.env.R422_FIRST_ROOT_RADIUS||.04),D.Y[0])),k2=Number(process.env.R422_LAST_ROOT_ROW||Y.length-1),base=k1-k1%10,rr="
 ],
 [
  "for(let j=240;j<=365;j+=10)",
  "for(let j=base;j<=k2;j+=10)"
 ],
 [
  "y1=Y[242],y2=Y[365]",
  "y1=Y[k1],y2=Y[k2]"
 ],
 [
  "rows[2].s.y===y1&&rows[125].s.y===y2",
  "rows[k1-base].s.y===y1&&rows[k2-base].s.y===y2"
 ],
 [
  "i=idx(Y,y)-240",
  "i=idx(Y,y)-base"
 ],
 [
  "c1=[corner(y1,2,-1),corner(y1,2,1)],c2=[corner(y2,125,-1),corner(y2,125,1)]",
  "c1=[corner(y1,k1-base,-1),corner(y1,k1-base,1)],c2=[corner(y2,k2-base,-1),corner(y2,k2-base,1)]"
 ],
 [
  "{g,T,y1,y2,pieces:X.length-1",
  "{g,T,k1,k2,y1,y2,pieces:X.length-1"
 ]
]);
