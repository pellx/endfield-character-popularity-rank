var rank = footage("rank.json").sourceData;
var global = footage("global.json").sourceData;
var rankNum = global["rankNum"];
var offset = global["offset"];

var thisRank = 4 * rankNum - index + offset;
var data = rank[thisRank - 1];

var content = data[0]
content
