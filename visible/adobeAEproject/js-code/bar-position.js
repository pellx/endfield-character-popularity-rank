var rank = footage("rank.json").sourceData;
var global = footage("global.json").sourceData;
var rankNum = global["rankNum"];
var offset = global["offset"];
var maxShowPerTime = global["maxShowPerTime"];
var totalTime = global["totalTime"];
var gapTime = totalTime / rankNum;
var moveTim = global["moveTim"];
var showTim = global["showTim"];
var screenHigh = global["screenHigh"];
var top = global["top"];
var bottom = global["bottom"];
var left = global["left"];
var thisRank = rankNum - index + offset;
var pH = bottom - ((rankNum - thisRank) * (bottom - top) / maxShowPerTime);
if (time > gapTime * maxShowPerTime) {
  if (time > totalTime) {
    var fH = bottom - (maxShowPerTime - thisRank) * (bottom - top) / maxShowPerTime;
    var tH = bottom - (rankNum - thisRank - 1) * (bottom - top) / rankNum;
    if (time < totalTime + gapTime * moveTim) {
      var f = (time - totalTime) / gapTime / moveTim
      var h = tH * f + fH * (1 - f);
    }
    else {
      var h = tH;
    }
  }
  else {
    var gapTimeFloat = ((time - gapTime * maxShowPerTime) % gapTime) / gapTime;
    var gapTimeInt = (time - gapTime * maxShowPerTime) / gapTime - gapTimeFloat;
    if (gapTimeFloat < moveTim) {
      var h = pH + (gapTimeInt + (gapTimeFloat / moveTim)) * (bottom - top) / maxShowPerTime;
    }
    else {
      var h = pH + (gapTimeInt + 1) * (bottom - top) / maxShowPerTime;
    }
  }
}
else {
  var h = pH;
}
[left, Math.max(top, h)];