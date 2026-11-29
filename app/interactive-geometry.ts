export type Point=readonly [number,number];
export const point=(x:number,y:number):Point=>[x,y];
export const add=(a:Point,b:Point):Point=>point(a[0]+b[0],a[1]+b[1]);
export const subtract=(a:Point,b:Point):Point=>point(a[0]-b[0],a[1]-b[1]);
export const scale=(a:Point,k:number):Point=>point(a[0]*k,a[1]*k);
export const distance=(a:Point,b:Point)=>Math.hypot(...subtract(a,b));
export const middle=(a:Point,b:Point)=>scale(add(a,b),0.5);
const radians=(angle:number)=>angle*Math.PI/180;

export function triangleFromAngles(alpha:number,beta:number){
  const A=point(0,0),B=point(10,0);
  const leg=10*Math.sin(radians(beta))/Math.sin(radians(alpha+beta));
  return {vertices:[A,B,point(leg*Math.cos(radians(alpha)),-leg*Math.sin(radians(alpha)))] as const,angles:[alpha,beta,180-alpha-beta] as const};
}

export function exteriorSquare(a:Point,b:Point,other:Point){
  const [dx,dy]=subtract(b,a);
  let normal=point(-dy,dx);
  const fromA=subtract(other,a);
  if(normal[0]*fromA[0]+normal[1]*fromA[1]>0)normal=scale(normal,-1);
  return {corners:[a,b,add(b,normal),add(a,normal)] as const,center:add(middle(a,b),scale(normal,0.5))};
}

export function pythagorasModel(a:number,b:number){
  const R=point(0,0),A=point(a,0),B=point(0,-b);
  return {vertices:[R,A,B] as const,squares:[exteriorSquare(R,A,B),exteriorSquare(B,R,A),exteriorSquare(A,B,R)],total:a*a+b*b};
}

export function talesModel(tenths:number){
  const A=point(0,0),B=point(15,0),C=point(6,-8);
  const ratio=tenths/10;
  return {A,B,C,M:scale(B,ratio),N:scale(C,ratio),ratio};
}
