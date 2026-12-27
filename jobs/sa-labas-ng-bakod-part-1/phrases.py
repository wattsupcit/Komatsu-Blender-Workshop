# (start seconds, line) from voice.mp3 pauses; no SRT
P=[(0.0,"Ikinahiya"),(4.20,"Alas-kuwatro"),(7.76,"nagtitinda"),(9.27,"Bawat barya"),(12.95,"toga"),
(14.86,"Isang hapon"),(19.23,"Nagtawanan"),(21.30,"lola mo yan"),(23.32,"Tumingin"),(25.39,"Hindi"),
(28.15,"Ngumiti"),(29.66,"Opo sir"),(31.45,"Tindera lang po"),(32.99,"Noong gabi"),(35.61,"plinantsa"),
(38.36,"graduation"),(40.12,"huwag pumunta"),(42.62,"Pumunta pa rin"),(44.34,"labas ng bakod"),
(48.06,"tawagin"),(51.70,"Sampaguita"),(54.23,"tsinelas")]
TOTAL=1667
F=[round(t*30)+1 for t,_ in P]
