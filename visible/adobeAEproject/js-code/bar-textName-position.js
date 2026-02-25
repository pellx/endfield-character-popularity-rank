var rank = footage("rank.json").sourceData;
var global = footage("global.json").sourceData;
var rankNum = global["rankNum"];
var offset = global["offset-icon"];
var maxShowPerTime = global["maxShowPerTime"];
var totalTime = global["totalTime"];
var gapTime = totalTime / rankNum;
var moveTim = global["moveTim"];
var showTim = global["showTim"];
var screenHigh = global["screenHigh"];
var top = global["top"];
var bottom = global["bottom"];
var left = global["left-text#"];
var text_offset = global["textName-high-offset"];
var thisRank = rankNum - index + offset;
var pH = bottom - ((rankNum - thisRank) * (bottom - top) / maxShowPerTime);

if (time > gapTime * maxShowPerTime) {
  var gapTimeFloat = ((time - gapTime * maxShowPerTime) % gapTime) / gapTime;
  var gapTimeInt = (time - gapTime * maxShowPerTime) / gapTime - gapTimeFloat;
  if (gapTimeFloat < moveTim) {
    var h = pH + (gapTimeInt + (gapTimeFloat / moveTim)) * (bottom - top) / maxShowPerTime;
  }
  else {
    var h = pH + (gapTimeInt + 1) * (bottom - top) / maxShowPerTime;
  }
}
else {
  var h = pH;
}
if (time > totalTime) {
  var h = bottom - (maxShowPerTime - thisRank) * (bottom - top) / maxShowPerTime;
}
[left, Math.max(top, h) + text_offset, -20];