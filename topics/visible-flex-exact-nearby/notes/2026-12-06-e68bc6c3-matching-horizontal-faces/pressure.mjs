const row=Number(process.env.R422_MOMENT||1);
if(![1,2].includes(row))throw Error("unsupported moment row");
export const fourth=row===2;
export const epsilon=fourth?".0000746":".000575";
export const slope=fourth?".00070":".00165";
