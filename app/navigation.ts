import { months, type Month, type GradeId } from "./content/types";

export type Route = { kind:"home" } | {kind:"grade"; gradeId:GradeId} | {kind:"area"; gradeId:GradeId; areaId:string; month?:Month} | {kind:"lesson";gradeId:GradeId;areaId:string;lessonId:string} | {kind:"smart";gradeId:GradeId;areaId:string} | {kind:"focus";gradeId:GradeId;lessonId:string;skill?:string} | {kind:"test";gradeId:GradeId;areaId:string};
export function parseRoute():Route{
  if(typeof window==="undefined") return {kind:"home"};
  const p=window.location.hash.replace(/^#\/?/,"").split("/").filter(Boolean);
  const g=Number(p[1]) as GradeId;
  if(p[0]==="razred" && [6,7,8].includes(g)) return {kind:"grade",gradeId:g};
  if(p[0]==="oblast" && [6,7,8].includes(g) && p[2]) return {kind:"area",gradeId:g,areaId:p[2],...(months.includes(p[3] as Month)?{month:p[3] as Month}:{})};
  if(p[0]==="lekcija" && [6,7,8].includes(g) && p[2] && p[3]) return {kind:"lesson",gradeId:g,areaId:p[2],lessonId:p[3]};
  if(p[0]==="pametno" && [6,7,8].includes(g) && p[2]) return {kind:"smart",gradeId:g,areaId:p[2]};
  if(p[0]==="pametno" && [6,7,8].includes(g)) return {kind:"grade",gradeId:g};
  if(p[0]==="slaba-tacka" && [6,7,8].includes(g) && p[2]){
    try{return {kind:"focus",gradeId:g,lessonId:p[2],skill:p[3]?decodeURIComponent(p.slice(3).join("/")):undefined};}
    catch{return {kind:"focus",gradeId:g,lessonId:p[2]};}
  }
  if(p[0]==="test" && [6,7,8].includes(g) && p[2]) return {kind:"test",gradeId:g,areaId:p[2]};
  return {kind:"home"};
}

export function routeHash(r:Route){
  if(r.kind==="home") return "#/";
  if(r.kind==="grade") return `#/razred/${r.gradeId}`;
  if(r.kind==="area") return `#/oblast/${r.gradeId}/${r.areaId}${r.month?"/"+r.month:""}`;
  if(r.kind==="lesson") return `#/lekcija/${r.gradeId}/${r.areaId}/${r.lessonId}`;
  if(r.kind==="smart") return `#/pametno/${r.gradeId}/${r.areaId}`;
  if(r.kind==="focus") return `#/slaba-tacka/${r.gradeId}/${r.lessonId}${r.skill?`/${encodeURIComponent(r.skill)}`:""}`;
  return `#/test/${r.gradeId}/${r.areaId}`;
}
