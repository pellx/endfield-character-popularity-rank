var rank = footage("rank.json").sourceData;
var global = footage("global.json").sourceData;
var rankNum = global["rankNum"];
var offset = global["offset"];

var thisRank = 3 * rankNum - index + offset;

var content = "#" + thisRank;
content
