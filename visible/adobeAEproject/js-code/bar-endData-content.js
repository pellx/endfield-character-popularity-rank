var rank = footage("rank.json").sourceData;
var global = footage("global.json").sourceData;
var rankNum = global["rankNum"];
var offset = global["offset-icon"];
var maxShowPerTime = global["maxShowPerTime"];
var totalTime = global["totalTime"];
var allTime = global["allTime"];
var gapTime = totalTime / rankNum;
var showTim = global["showTim"];
var moveTim = global["moveTim"];
var thisRank = rankNum - index + offset;

var content = rank[thisRank - 1][1]["allView"].toLocaleString();
content;