var rank = footage("rank.json").sourceData;
var global = footage("global.json").sourceData;
var rankNum = global["rankNum"];
var offset = global["offset-icon"];
var thisRank = rankNum - index + offset;

var data = rank[thisRank - 1];

var content =
  "播放:" + data[1]["allView"].toLocaleString()
  + "  投币: " + data[1]["allCoin"].toLocaleString()
content
