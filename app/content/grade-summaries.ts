import type { Grade } from "./types";

export const gradeSummaries = [
  {id:6,title:"6. razred",accent:"#4f73d9",description:"Celi i racionalni brojevi, koordinate, proporcionalnost, konstrukcije i površine."},
  {id:7,title:"7. razred",accent:"#5b32d6",description:"Realni brojevi, proporcionalnost, Pitagorina teorema, stepeni, mnogougao, polinomi, krug i podaci."},
  {id:8,title:"8. razred",accent:"#197764",description:"Sličnost, geometrija prostora, jednačine, nejednačine, prostorna tela, funkcije, sistemi i priprema za završni ispit."},
] as const satisfies readonly Omit<Grade,"areas">[];
