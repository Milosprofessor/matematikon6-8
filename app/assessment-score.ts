export type TestScore={best:number;last:number;total?:number};

type AssessmentItem={id:string;lessonId:string;answer:string;answerForm?:string;answerUnit?:string};

export function assessmentScoreKey(areaId:string,items:readonly AssessmentItem[]){
  // An exact signature avoids collisions and is independent of screen order.
  const scope=items.map(item=>JSON.stringify([item.lessonId,item.id,item.answer,item.answerForm??null,item.answerUnit??null])).sort();
  return `area-score-v2:${JSON.stringify([areaId,...scope])}`;
}

export function assessmentScore(tests:Record<string,TestScore>,areaId:string,items:readonly AssessmentItem[]){
  const score=tests[assessmentScoreKey(areaId,items)];
  return score?.total===items.length&&Number.isInteger(score.best)&&score.best>=0&&score.best<=items.length?score:undefined;
}

export function saveAssessmentScore(tests:Record<string,TestScore>,areaId:string,items:readonly AssessmentItem[],last:number){
  const key=assessmentScoreKey(areaId,items);
  const best=Math.max(assessmentScore(tests,areaId,items)?.best??0,last);
  return {...tests,[key]:{last,best,total:items.length}};
}
