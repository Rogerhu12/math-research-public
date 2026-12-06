const row=Number(process.env.R422_MOMENT||1);
if(![1,2].includes(row))throw Error("unsupported moment row");
export const fourth=row===2;
const medium=process.env.R422_MEDIUM==="1";
export const epsilon=fourth?".0000746":medium?".00045":".000575";
export const slope=fourth?".00070":medium?".0014":".00165";
