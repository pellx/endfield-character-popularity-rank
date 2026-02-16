//存在排名变动时闪烁的情况，精力有限，之后再修复罢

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
var data = rank[thisRank - 1];
if (time > gapTime * (maxShowPerTime)) {
  var maxRank = Math.max(0, rankNum - (Math.ceil(time / gapTime)));
  var maxData = rank[maxRank];
  var lstmaxData = rank[maxRank + 1];
}
else {
  var maxRank = rankNum - maxShowPerTime;
  var maxData = rank[maxRank];
  var lstmaxData = rank[maxRank];
}
var toW = maxWidth * (data[1]["allView"] / maxData[1]["allView"]);
var lsW = maxWidth * (data[1]["allView"] / lstmaxData[1]["allView"]);
var gapTimeFloat = ((time - gapTime * maxShowPerTime) % gapTime) / gapTime;
var gapTimeInt = (time - gapTime * maxShowPerTime) / gapTime - gapTimeFloat;
if (gapTimeFloat < moveTim) {
  var w = toW * (gapTimeFloat / moveTim) + lsW * (1 - gapTimeFloat / moveTim);
}
else {
  var w = toW;
}
var h = 30;
[Math.min(w, maxWidth), h];