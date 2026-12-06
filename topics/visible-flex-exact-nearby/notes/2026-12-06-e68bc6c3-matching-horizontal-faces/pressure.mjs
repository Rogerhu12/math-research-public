const row=Number(process.env.R422_MOMENT||1);
if(![1,2].includes(row))throw Error("unsupported moment row");
export const fourth=row===2;
const medium=process.env.R422_MEDIUM==="1";
const clearance=process.env.R422_HIGH_CLEARANCE==="1";
if(clearance && (!fourth||process.env.R422_FREQUENCY!=="1"))throw Error("unsupported revised pressure");
export const epsilon=clearance?".0000855":fourth?".0000746":medium?".00045":".000575";
export const slope=clearance?".00042":fourth?".00070":medium?".0014":".00165";
