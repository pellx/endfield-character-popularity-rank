var thisRank = 33;
var rankNum = 33;
var maxShowPerTime = 6;
var gapTime = 0.45454;
var maxWidth = 6400;
var FPS = 60
var rank = footage("rank.json").sourceData;
var maxRank = Math.max(0, rankNum - (Math.floor(time / gapTime) + maxShowPerTime));
var data = rank[thisRank - 1];
var maxData = rank[maxRank];
var lstmaxData = rank[maxRank + 1];
var toW = maxWidth * (data[1]["allView"] / maxData[1]["allView"]);
var lsW = maxWidth * (data[1]["allView"] / lstmaxData[1]["allView"]);
var passTime = (time % gapTime);
var w = (toW * passTime + lsW * (gapTime - passTime)) / gapTime;
var h = 30;
[w, h];