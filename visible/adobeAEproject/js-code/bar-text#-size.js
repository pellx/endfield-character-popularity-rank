var rank = footage("rank.json").sourceData;
var global = footage("global.json").sourceData;
var rankNum = global["rankNum"];
var offset = global["offset-icon"];
var maxShowPerTime = global["maxShowPerTime"];
var totalTime = global["totalTime"];
var allTime = global["allTime"];
var gapTime = totalTime / rankNum;
var moveTim = global["moveTim"];
var showTim = global["showTim"];
var size = 0;
if (time < totalTime) {
  size = 80;
}
else if (time <= totalTime + (allTime - totalTime) * moveTim) {
  var f = Math.max(0, Math.min(1, (time - totalTime) / (allTime - totalTime) / moveTim));
  size = 60 * f + 80 * (1 - f)
}
else size = 60;

[size, size]