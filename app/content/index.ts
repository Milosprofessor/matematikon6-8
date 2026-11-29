import { Grade } from "./types";
import { gradeSummaries } from "./grade-summaries";
import { grade6Areas } from "./grade6";
import { grade7Areas } from "./grade7";
import { grade8Areas } from "./grade8";
import {plannedAreas} from './plan-calendar';

import { spring8Areas } from "./spring8";
import { spring7Areas } from "./spring7";
import { springAreas } from "./spring6";

export const grades: Grade[] = [
  {...gradeSummaries[0],areas:[...plannedAreas(6,grade6Areas), ...springAreas]},
  {...gradeSummaries[1],areas:[...plannedAreas(7,grade7Areas),...spring7Areas]},
  {...gradeSummaries[2],areas:[...plannedAreas(8,grade8Areas),...spring8Areas]}
];

export * from "./types";
