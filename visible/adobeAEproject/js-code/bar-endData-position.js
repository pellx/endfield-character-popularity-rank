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
var maxWidth = global["maxWidth"];
var left = global["left-endData"];
var text_offset = global["endTextName-high-offset"];
var thisRank = rankNum - index + offset;
var h = bottom - (rankNum - thisRank - 1) * (bottom - top) / rankNum;

var maxData = rank[0];
var data = rank[thisRank - 1];
var toW = maxWidth * (data[1]["allView"] / maxData[1]["allView"]);

var l = left + toW / 2;

[l, Math.max(top, h) + text_offset];