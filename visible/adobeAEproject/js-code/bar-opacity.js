var rank = footage("rank.json").sourceData;
var global = footage("global.json").sourceData;
var rankNum = global["rankNum"];
var offset = global["offset"];
var maxShowPerTime = global["maxShowPerTime"];
var totalTime = global["totalTime"];
var moveTim = global["moveTim"];
var showTim = global["showTim"];
var gapTime = totalTime / rankNum;
var maxWidth = global["maxWidth"];
var thisRank = rankNum - index + offset;
var startTime = (rankNum - thisRank) * gapTime;
var endTime = (rankNum - thisRank + maxShowPerTime) * gapTime;

if (time > startTime && endTime > time) {
  if ((time - startTime) <= (endTime - time)) {
    var o = Math.min(1, Math.max(0, (time - startTime) / gapTime / showTim)) * 100;
  }
  else if (thisRank > maxShowPerTime) {
    var o = Math.min(1, Math.max(0, (endTime - time) / gapTime / showTim)) * 100;
  }
}
else if (time >= totalTime) var o = 100;
else var o = 0;
if (time >= totalTime) {
  if (thisRank > maxShowPerTime) {
    var o = Math.min(1, Math.max(0, (time - totalTime) / gapTime / showTim)) * 100;
  }
  else {
    var o = 100;
  }
}
o;