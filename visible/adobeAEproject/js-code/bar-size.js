var rank = footage("rank.json").sourceData;
var global = footage("global.json").sourceData;
var rankNum = global["rankNum"];
var offset = global["offset"];
var maxShowPerTime = global["maxShowPerTime"];
var totalTime = global["totalTime"];
var allTime = global["allTime"];
var sumTime = allTime - totalTime;
var moveTim = global["moveTim"];
var showTim = global["showTim"];
var gapTime = totalTime / rankNum;
var maxWidth = global["maxWidth"];
var thisRank = rankNum - index + offset;
var data = rank[thisRank - 1];
if (time > gapTime * (maxShowPerTime)) {
  if (time >= totalTime) {
    var maxData = rank[0];
    var lstmaxData = rank[0];
  }
  else {
    var maxRank = Math.max(0, rankNum - (time / gapTime - (time % gapTime / gapTime) + 1));
    var maxData = rank[maxRank];
    var lstmaxData = rank[maxRank + 1];
  }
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

if (gapTimeFloat <= moveTim && gapTimeFloat != 0) {
  var w = toW * (gapTimeFloat / moveTim) + lsW * (1 - gapTimeFloat / moveTim);
}
else if (time > (gapTimeInt + moveTim) * gapTime) {
  var w = toW;
}
else { w = lsW }
var h = 30;
if (time > totalTime) {
  var fH = 30;
  var tH = 17;
  if (time < totalTime + gapTime * moveTim) {
    var f = (time - totalTime) / gapTime / moveTim
    var h = tH * f + fH * (1 - f);
  }
  else {
    var h = tH;
  }
}


[Math.min(w, maxWidth), h];