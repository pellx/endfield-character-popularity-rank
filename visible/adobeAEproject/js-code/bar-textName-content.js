var rank = footage("rank.json").sourceData;
var global = footage("global.json").sourceData;
var rankNum = global["rankNum"];
var offset = global["offset-icon"];

var thisRank = rankNum - index + offset;
var data = rank[thisRank - 1];

var content = data[0]

if (thisRank == rankNum) {
  content = "大山"
}

content 