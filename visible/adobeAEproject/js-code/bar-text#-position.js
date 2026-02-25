var rank = footage("rank.json").sourceData;
var global = footage("global.json").sourceData;
var rankNum = global["rankNum"];
var offset = global["offset-icon"];
var maxShowPerTime = global["maxShowPerTime"];
var totalTime = global["totalTime"];
var gapTime = totalTime / rankNum;
var moveTim = global["moveTim"];
var showTim = global["showTim"];
var top = global["top"];
var bottom = global["bottom"];
var f_left = global["left-text#"];
var t_left = global["left-text#-end"];
var f_offset = global["text-high-offset"];
var t_offset = global["text-high-offset-end"];
var thisRank = rankNum - index + offset;
var gapTimeFloat = ((time - gapTime * maxShowPerTime) % gapTime) / gapTime;
var gapTimeInt = (time - gapTime * maxShowPerTime) / gapTime - gapTimeFloat;
var pH = bottom - (rankNum - thisRank) * (bottom - top) / maxShowPerTime;
var fH = bottom - (maxShowPerTime - thisRank) * (bottom - top) / maxShowPerTime;
var tH = bottom - (rankNum - thisRank - 1) * (bottom - top) / rankNum;
var f = Math.max(0, Math.min(1, (time - totalTime) / gapTime / moveTim));
var h = 0;
var of = 0;
if (time > gapTime * maxShowPerTime) {
  if (time > totalTime) {
    if (time < totalTime + gapTime * moveTim) {
      h = tH * f + fH * (1 - f);
    }
    else {
      h = tH;
    }
  }
  else {
    if (gapTimeFloat < moveTim) {
      h = pH + (gapTimeInt + (gapTimeFloat / moveTim)) * (bottom - top) / maxShowPerTime;
    }
    else {
      h = pH + (gapTimeInt + 1) * (bottom - top) / maxShowPerTime;
    }
  }
}
else {
  h = pH;
}
if (time <= totalTime) {
  of = f_offset;
  left = f_left;
}
else if (time < totalTime + gapTime * moveTim) {
  of = t_offset * f + f_offset * (1 - f);
  left = t_left * f + f_left * (1 - f);
}
else {
  of = t_offset;
  left = t_left;
}
[left, Math.max(top, h) + of];