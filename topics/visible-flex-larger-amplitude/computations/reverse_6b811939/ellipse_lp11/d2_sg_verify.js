'use strict';
const J=require('./d2_sg_closed'),D=require('./ellipse_closed_xyz'),S=require('./d2_sg_lightcone'),fs=require('fs');
const user=JSON.parse(process.argv[2]),x=JSON.parse(fs.readFileSync(process.argv[3])).x,opt=J.makeProvider(user,S.ellipseControls());
const audit=D.verify({x,opt},user.auditN??540,user.auditQ??144);console.log(JSON.stringify(audit));
