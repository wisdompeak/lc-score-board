import json
from pprint import pprint

with open('data.json', 'r') as f:
    json_str = json.load(f)
    data = json.loads(json_str)
'''
for contest in range(118,119+1):
	data["zihao"][str(contest)]=[-2,0]	
	data["DorisGe"][str(contest)]=[-2,0]		
	
for contest in range(118,120+1):
	data["user4286"][str(contest)]=[-2,0]
	data["Brooky"][str(contest)]=[-2,0]
	data["yexiaoxiao2102"][str(contest)]=[-2,0]		
	
for contest in range(118,121+1):
	data["XRS"][str(contest)]=[-2,0]	
	
data["kaizer87"]['118']=[641,3]
data["kaizer87"]['119']=[-1,0]
data["kaizer87"]['120']=[-1,0]
data["kaizer87"]['121']=[-1,0]
data["kaizer87"]['122']=[-1,0]			

for contest in range(118,122+1):
	data["user760"][str(contest)]=[-2,0]	
data["user760"]['122']=[352,4]

for contest in range(118,123+1):
	data["banrenmasanxing"][str(contest)]=[-2,0]	
	data["hgzry812"][str(contest)]=[-2,0]	
	data["Yizhao_Han"][str(contest)]=[-2,0]		
	
for contest in range(118,124+1):
	data["zhounaiding"][str(contest)]=[-2,0]				
	data["fish444556"][str(contest)]=[-2,0]				
data["zhounaiding"]['123']=[1800,1]
data["zhounaiding"]['124']=[321,4]
data["fish444556"]['123']=[2215,1]
data["fish444556"]['124']=[1896,2]

for contest in range(118,125+1):
	data["huyouhyw"][str(contest)]=[-2,0]				
	data["JackTheBest"][str(contest)]=[-2,0]
	data["MaggieZhao95"][str(contest)]=[-2,0]
	data["huange"][str(contest)]=[-2,0]
	data["crossbowman"][str(contest)]=[-2,0]
	data["Mengqian"][str(contest)]=[-2,0]
	data["please_AC"][str(contest)]=[-2,0]
	data["venico19"][str(contest)]=[-2,0]
	data["please_AC"]['124']=[742,3]	
data["huyouhyw"]['125']=[2068,2]		
data["please_AC"]['125']=[336,4]		
data["venico19"]['124']=[637,3]	
data["venico19"]['125']=[229,4]		

for contest in range(118,126+1):
	data["Golden_Fish"][str(contest)]=[-2,0]
	data["jiancheng2"][str(contest)]=[-2,0]
	data["Uneed"][str(contest)]=[-2,0]
	data["Dengxj"][str(contest)]=[-2,0]	
	data["vonxq"][str(contest)]=[-2,0]	
	data["1373757850"][str(contest)]=[-2,0]
	data["FrankYao"][str(contest)]=[-2,0]	
	data["cookiecookie"][str(contest)]=[-2,0]		
data["jiancheng2"]['125']=[514,4]	
data["jiancheng2"]['126']=[819,3]		
data["Dengxj"]['126']=[498,3]	
data["vonxq"]['126']=[1131,3]	
	
for contest in range(118,127+1):
	data["sukeyzhou"][str(contest)]=[-2,0]
	data["shuizhouwang"][str(contest)]=[-2,0]	
	data["wangyxwyx"][str(contest)]=[-2,0]
	data["zexingfa"][str(contest)]=[-2,0]						
	

for contest in range(118,128+1):
	data["qz267"][str(contest)]=[-2,0]
	data["Shanshan_Zhang"][str(contest)]=[-2,0]
	data["Arco"][str(contest)]=[-2,0]
	data["user504"][str(contest)]=[-2,0]
	data["Kaiyu-Wang"][str(contest)]=[-2,0]
	data["LindaLyu"][str(contest)]=[-2,0]
	data["liuguanhualouie"][str(contest)]=[-2,0]
	data["SummerYang19"][str(contest)]=[-2,0]
	data["whyer"][str(contest)]=[-2,0]
	data["user6745"][str(contest)]=[-2,0]
	data["zhengfu23"][str(contest)]=[-2,0]
	data["abyebye"][str(contest)]=[-2,0]
	data["sijin"][str(contest)]=[-2,0]
	data["Zifengmolan"][str(contest)]=[-2,0]
	data["phoenixpan"][str(contest)]=[-2,0]
	data["WhateverYouSay"][str(contest)]=[-2,0]
	data["nagato1208"][str(contest)]=[-2,0]
	data["weiyang95"][str(contest)]=[-2,0]
	data["Bingyy"][str(contest)]=[-2,0]
	data["wolf940509"][str(contest)]=[-2,0]
	data["thu_winfield"][str(contest)]=[-2,0]
	data["gyf6434"][str(contest)]=[-2,0]
	data["suzyzhang"][str(contest)]=[-2,0]
data["qz267"]['128']=[2441,2]
data["Arco"]['127']=[653,4]
data["Arco"]['128']=[78,4]
data["nagato1208"]['127']=[392,4]
data["nagato1208"]['128']=[445,3]
data["weiyang95"]['128']=[809,3]
data["thu_winfield"]['128']=[2257,2]
data["suzyzhang"]['127']=[283,4]
data["suzyzhang"]['128']=[102,4]

data["gzh47"]['127']=[-2,0]
data["gzh47"]['128']=[-2,0]


for contest in range(118,129+1):
	data["ellaliu"][str(contest)]=[-2,0]
	data["leetcodeyu1990"][str(contest)]=[-2,0]
	data["wanyoyo"][str(contest)]=[-2,0]
	data["xguo-Will"][str(contest)]=[-2,0]
	data["ZhengkaiWei"][str(contest)]=[-2,0]
	data["richarddia"][str(contest)]=[-2,0]
	data["cc189"][str(contest)]=[-2,0]
	data["FrankZC"][str(contest)]=[-2,0]
data["Bingyy"]['129']=[-1,0]
data["wanyoyo"]['128']=[417,3]
data["wanyoyo"]['129']=[942,2]
data["xguo-Will"]['128']=[593,3]
data["xguo-Will"]['129']=[529,3]
data["liuguanhualouie"]['129']=[-1,0]
data["liuguanhualouie"]['130']=[-1,0]

for contest in range(118,130+1):
    data["ShangqiYang"][str(contest)]=[-2,0]
    data["clchenliang"][str(contest)]=[-2,0]
    data["Rui_Huang"][str(contest)]=[-2,0]
    data["fu_blue_turkey"][str(contest)]=[-2,0]


for contest in range(118,131+1):
    data["xuyequan"][str(contest)]=[-2,0]
    data["qw123"][str(contest)]=[-2,0]                
for contest in range(128,131+1):    
    data["LittleBaldHead"][str(contest)]=[-2,0] # rejoin


for contest in range(118,132+1):    
    data["mooncaketree"][str(contest)]=[-2,0]
    data["Charlesna"][str(contest)]=[-2,0]
    data["WongBaba"][str(contest)]=[-2,0]
    data["wangzemeng111222"][str(contest)]=[-2,0]
    data["charleszhou327"][str(contest)]=[-2,0]
data["Charlesna"]['131']=[953,4]	
data["shuizhouwang"]['131']=[-2,0]  # rejoin

data["MaggieZhao95"]['133']=[2200,1]	# modify, misuse of account
data["nagato1208"]['129']=[84,4]    # chagne name from OnadaHiro
data["nagato1208"]['130']=[287,4]
data["nagato1208"]['131']=[137,4]
data["nagato1208"]['132']=[555,4]
data["nagato1208"]['133']=[274,4]


for contest in range(118,133+1):  
    data["waitnote"][str(contest)]=[-2,0]
    data["tankztc"][str(contest)]=[-2,0]
    data["mzcj"][str(contest)]=[-2,0]
    data["wxy9018"][str(contest)]=[-2,0]
    data["Cique"][str(contest)]=[-2,0]
    data["FYQiang"][str(contest)]=[-2,0]
    data["bradhuang1999"][str(contest)]=[-2,0]
    data["fighting_for_flag"][str(contest)]=[-2,0]


for contest in range(132,133+1):    
    data["xianglaniunan"][str(contest)]=[-2,0] # rejoin


for contest in range(118,134+1):  
    data["hxin"][str(contest)]=[-2,0]
    data["ddxig"][str(contest)]=[-2,0]
    data["Cicindela"][str(contest)]=[-2,0]
    data["uwelena"][str(contest)]=[-2,0]
    data["dickbomb"][str(contest)]=[-2,0]

for contest in range(123,135+1):  
    data["sissishiny"][str(contest)]=[-2,0]
    data["jpju"][str(contest)]=[-2,0]
    data["kuangwenyi"][str(contest)]=[-2,0]
    data["Hines"][str(contest)]=[-2,0]
    data["baihuajun"][str(contest)]=[-2,0]
    data["yuchenliulyc"][str(contest)]=[-2,0]
    data["winniex0412"][str(contest)]=[-2,0]
    data["aruba1"][str(contest)]=[-2,0]
    

for contest in range(133,135+1):  
	data["bifeitang"][str(contest)]=[-2,0]		# rejoin
data["bifeitang"]['136']=[697,2]	

for contest in range(118,136+1):  
	data["qianchanger"][str(contest)]=[-2,0]
	data["Jc_Qu"][str(contest)]=[-2,0]
	data["Henry_Jiang"][str(contest)]=[-2,0]

data["Rui_Huang"]['136']=[-2,0]		# rejoin

data["ansonluo"]['118']=[1799,1]			
data["ansonluo"]['119']=[556,3]			
data["ansonluo"]['120']=[1622,2]			
data["ansonluo"]['121']=[769,2]
data["ansonluo"]['122']=[-1,0]
data["ansonluo"]['123']=[1353,1]
data["ansonluo"]['124']=[1133,2]
data["ansonluo"]['125']=[1778,2]
data["ansonluo"]['126']=[596,3]
data["ansonluo"]['127']=[1928,3]
data["ansonluo"]['128']=[858,3]
data["ansonluo"]['129']=[924,2]
data["ansonluo"]['130']=[2574,1]
data["ansonluo"]['131']=[-1,0]
data["ansonluo"]['132']=[-1,0]
data["ansonluo"]['133']=[1697,2]
data["ansonluo"]['134']=[1848,1]
data["ansonluo"]['135']=[1193,2]
data["ansonluo"]['136']=[-1,0]

for contest in range(118,137+1):  
    data["zzy1996"][str(contest)]=[-2,0]
    data["thumbpixels"][str(contest)]=[-2,0]
    
for contest in range(125,137+1):  
    data["Duuuuu"][str(contest)]=[-2,0] # rejoin

### before 139
    
for contest in range(118,138+1): 
	data["adayxiang"][str(contest)]=[-2,0]
	data["KatieeeeWang"][str(contest)]=[-2,0]
	data["tift"][str(contest)]=[-2,0]
	data["VectorX"][str(contest)]=[-2,0]
data["VectorX"]['137']=[154,4]	
data["VectorX"]['138']=[158,4]	

### before 140

for contest in range(118,139+1): 
	data["ixinqi"][str(contest)]=[-2,0]
	data["KyleFu"][str(contest)]=[-2,0]
	data["jasonzzzz"][str(contest)]=[-2,0]
	data["clue2gt"][str(contest)]=[-2,0]
	data["sabakunoarashi"][str(contest)]=[-2,0]
	data["liujiashun66"][str(contest)]=[-2,0]
	data["cyn3966"][str(contest)]=[-2,0]
	data["lumic"][str(contest)]=[-2,0]
	data["LZ1994"][str(contest)]=[-2,0]
	data["yuw119"][str(contest)]=[-2,0]
	data["praenubilus"][str(contest)]=[-2,0]
	data["fang2018"][str(contest)]=[-2,0]	
	data["hui1202"][str(contest)]=[-2,0]
	data["liuleo"][str(contest)]=[-2,0]
		
data["IrisGuo"]['118']=[112,4]
data["IrisGuo"]['119']=[164,4]
data["IrisGuo"]['120']=[154,4]
data["IrisGuo"]['121']=[637,3]
data["IrisGuo"]['122']=[142,4]
data["IrisGuo"]['123']=[161,3]
data["IrisGuo"]['124']=[418,3]
data["IrisGuo"]['125']=[269,4]
data["IrisGuo"]['126']=[20,4]
data["IrisGuo"]['127']=[758,4]		
data["IrisGuo"]['128']=[613,3] 
data["IrisGuo"]['129']=[-1,0]
data["IrisGuo"]['130']=[-1,0]
for contest in range(131,139+1): 	 # rejoin
    data["IrisGuo"][str(contest)]=[-2,0]

data["1373757850"]['127']=[2017,2]
data["1373757850"]['128']=[2522,2]
data["1373757850"]['129']=[304,4]
data["1373757850"]['130']=[1644,2]
data["1373757850"]['131']=[1353,3]
data["1373757850"]['132']=[3003,1]
data["1373757850"]['133']=[-1,0]
data["1373757850"]['134']=[1679,1]
data["1373757850"]['135']=[2114,1]
for contest in range(136,139+1): 	 # rejoin
	data["1373757850"][str(contest)]=[-2,0]
		
for contest in range(124,139+1):  
    data["ZhuYamei"][str(contest)]=[-2,0] # rejoin
    data["zpzpzzp2020"][str(contest)]=[-2,0] # rejoin
    		
for contest in range(136,139+1):  
    data["1373757850"][str(contest)]=[-2,0] # rejoin

data["yuw119"]['138']=[232,4]	    
data["yuw119"]['139']=[624,2]


for contest in range(118,132+1): 
   data["stayfoolish2"][str(contest)]=[-2,0]		# change name from dfy8054
data["stayfoolish2"]['133']=[747,3]   
data["stayfoolish2"]['134']=[404,3]
data["stayfoolish2"]['135']=[1176,2]
data["stayfoolish2"]['136']=[1632,1]
data["stayfoolish2"]['137']=[501,3]
data["stayfoolish2"]['138']=[956,3]
data["stayfoolish2"]['139']=[948,2]


### before 141

for contest in range(118,140+1): 
	data["yedi"][str(contest)]=[-2,0]
	data["sequenzf"][str(contest)]=[-2,0]
	data["shuchenc"][str(contest)]=[-2,0]
	data["ljr1226"][str(contest)]=[-2,0]
	data["luorinz"][str(contest)]=[-2,0]
	data["deepda2k"][str(contest)]=[-2,0]
	data["ShoutingLyu"][str(contest)]=[-2,0]
	data["Mengqian"][str(contest)]=[-2,0]
	data["zhifanhui"][str(contest)]=[-2,0]
	data["alex_woods"][str(contest)]=[-2,0]
	data["weidong6686"][str(contest)]=[-2,0]
	data["lanxi619"][str(contest)]=[-2,0]
	data["tocque"][str(contest)]=[-2,0]
	data["davidluoyes"][str(contest)]=[-2,0]
	
### before 142	
for contest in range(118,141+1): 
	data["Lawrence_M"][str(contest)]=[-2,0]
	data["zgcmx2011"][str(contest)]=[-2,0]
	data["shuoyan"][str(contest)]=[-2,0]
	
### before 143		
for contest in range(118,142+1): 
	data["qingqi_lei"][str(contest)]=[-2,0]
	data["timFan"][str(contest)]=[-2,0]
	data["wangru1994305"][str(contest)]=[-2,0]
for contest in range(132,142+1):  
    data["JackTheBest"][str(contest)]=[-2,0] # rejoin    
    
### before 144		
for contest in range(118,143+1): 
	data["tesla_pp"][str(contest)]=[-2,0]
	data["mangoman"][str(contest)]=[-2,0]
	data["litian220"][str(contest)]=[-2,0]
	data["yunfanyi"][str(contest)]=[-2,0]
	data["superflb"][str(contest)]=[-2,0]
	data["coder001"][str(contest)]=[-2,0]
	data["wenting95"][str(contest)]=[-2,0]  
for contest in range(135,143+1):  
    data["yueb95"][str(contest)]=[-2,0] # rejoin 

### before 145	
for contest in range(118,144+1): 
	data["xhou0540"][str(contest)]=[-2,0]
	data["Dawnren123"][str(contest)]=[-2,0]
	data["song30"][str(contest)]=[-2,0]
	data["zac44"][str(contest)]=[-2,0]
	
### before 146
for contest in range(118,145+1): 
	data["sifangyou"][str(contest)]=[-2,0]
	data["mrtong_liu"][str(contest)]=[-2,0]
	data["Sakamono"][str(contest)]=[-2,0]
	data["miracleyanyu"][str(contest)]=[-2,0]
	data["myc9799"][str(contest)]=[-2,0]
for contest in range(144,145+1):  
    data["zpzpzzp2020"][str(contest)]=[-2,0] # rejoin 	


### before 147
for contest in range(118,146+1): 
	data["Wenhuaa"][str(contest)]=[-2,0]
	data["crumbbb"][str(contest)]=[-2,0]
	data["Sakamono"][str(contest)]=[-2,0]
	data["zerotrac2"][str(contest)]=[-2,0]
	data["ChenDanni"][str(contest)]=[-2,0]
	
### before 148
for contest in range(118,147+1): 
	data["KMAGYOYO"][str(contest)]=[-2,0]
	data["clu9"][str(contest)]=[-2,0]
	data["nanjers"][str(contest)]=[-2,0]
	data["Jessi_zxy"][str(contest)]=[-2,0]
	data["zhu_irse"][str(contest)]=[-2,0]
	
### before 149
for contest in range(118,148+1): 
	data["tommyjiang"][str(contest)]=[-2,0]
	data["redbeanlyx"][str(contest)]=[-2,0]
	data["liuchanglouisa"][str(contest)]=[-2,0]
	data["exquisitetaste"][str(contest)]=[-2,0]
	data["wangzi6147"][str(contest)]=[-2,0]		
	data["XiaojingHu"][str(contest)]=[-2,0]		
	
### before 150
for contest in range(118,149+1): 
	data["ZhiWei_Shi"][str(contest)]=[-2,0]
	data["l90095z"][str(contest)]=[-2,0]
	data["latioshuang"][str(contest)]=[-2,0]
	data["Erwin_Ke"][str(contest)]=[-2,0]
	data["gingerale"][str(contest)]=[-2,0]		
	data["LijianChen"][str(contest)]=[-2,0]	
for contest in range(143,149+1):  
    data["thu_winfield"][str(contest)]=[-2,0] # rejoin 	


### before 151
for contest in range(118,150+1): 
	data["sunxiaohua"][str(contest)]=[-2,0]
	data["lucas0316"][str(contest)]=[-2,0]


### before 152
for contest in range(118,151+1): 
	data["UltraShieldRog"][str(contest)]=[-2,0]
	data["qiuyu_93"][str(contest)]=[-2,0]
	data["ping999"][str(contest)]=[-2,0]
	data["fengw7"][str(contest)]=[-2,0]
	data["Captain_Mushroom"][str(contest)]=[-2,0]
	data["Marlon2102win"][str(contest)]=[-2,0]
	data["zhengkai2001"][str(contest)]=[-2,0]
	data["OTTFF"][str(contest)]=[-2,0]						
	data["Journey_Long"][str(contest)]=[-2,0]					
	data["TinyExplorer"][str(contest)]=[-2,0]	


### before 153
for contest in range(118,152+1): 
	data["angel30818"][str(contest)]=[-2,0]
	data["XiaoWanLINJU"][str(contest)]=[-2,0]
	data["sequenzf"][str(contest)]=[-2,0]
	data["coutPKprintf"][str(contest)]=[-2,0]
	data["jwang89225"][str(contest)]=[-2,0]
	data["onionpork"][str(contest)]=[-2,0]
	data["hhjkkl"][str(contest)]=[-2,0]
	data["JIEeee"][str(contest)]=[-2,0]
	data["BingleLove"][str(contest)]=[-2,0]

### before 154
for contest in range(118,153+1): 
	data["wenyou"][str(contest)]=[-2,0]
	data["albertzhang86"][str(contest)]=[-2,0]
	data["ZaozaoNan"][str(contest)]=[-2,0]
	data["Olala_michelle"][str(contest)]=[-2,0]
	data["jason_wong1"][str(contest)]=[-2,0]
	data["Elsie_jiayou"][str(contest)]=[-2,0]
	data["machaohcun"][str(contest)]=[-2,0]
	data["ywxkxcy"][str(contest)]=[-2,0]
	
### before 155
for contest in range(118,154+1): 	
	data["disinuo"][str(contest)]=[-2,0]	
	data["JansonLu"][str(contest)]=[-2,0]
	data["wAgChen"][str(contest)]=[-2,0]
	data["zlpmichelle"][str(contest)]=[-2,0]
data["disinuo"]["153"]=[1925,2]
data["disinuo"]["154"]=[947,3]
		    

### before 156
for contest in range(118,155+1): 	
	data["zlpmichelle"][str(contest)]=[-2,0]	
	data["jpju"][str(contest)]=[-2,0]
	data["Vendettathee"][str(contest)]=[-2,0]
	data["wendy_sun"][str(contest)]=[-2,0]
for contest in range(138,155+1):  
    data["dickbomb"][str(contest)]=[-2,0] # rejoin 		

### before 157
for contest in range(118,156+1): 	
	data["iwfahalfbloodunicorn"][str(contest)]=[-2,0]	
	data["qingdu_river"][str(contest)]=[-2,0]
	data["WendiLiu"][str(contest)]=[-2,0]
	data["fan_zh"][str(contest)]=[-2,0]
	data["SUPERJOSY"][str(contest)]=[-2,0]
	data["dennanisny"][str(contest)]=[-2,0]
	
### before 158
for contest in range(118,157+1): 	
	data["annaluciaa"][str(contest)]=[-2,0]	
	data["yaochou1995"][str(contest)]=[-2,0]
	data["nicole_Song"][str(contest)]=[-2,0]
	data["fengzhixiao"][str(contest)]=[-2,0]
	
### before 159
for contest in range(118,158+1): 	
	data["tichen47"][str(contest)]=[-2,0]	
	data["WarriorZ"][str(contest)]=[-2,0]
	data["JamesCool"][str(contest)]=[-2,0]
	data["Rayleigh0328"][str(contest)]=[-2,0]	
for contest in range(134,158+1):  
    data["KyleFu"][str(contest)]=[-2,0] # rejoin 	
for contest in range(143,158+1):  
    data["zhifanhui"][str(contest)]=[-2,0] # rejoin 	
data["SUPERJOSY"]["159"] = [3852, 1]

### before 160
for contest in range(118,159+1): 	
	data["Rayleigh0328"][str(contest)]=[-2,0]	
	data["chuw"][str(contest)]=[-2,0]
	data["FlagIsMine"][str(contest)]=[-2,0]
	data["RedWolf"][str(contest)]=[-2,0]
	data["endlesscheng"][str(contest)]=[-2,0]	

### before 161
for contest in range(118,160+1): 	
	data["xxz-leetcode"][str(contest)]=[-2,0]	
	data["hongrubb"][str(contest)]=[-2,0]
for contest in range(156,160+1):  
    data["leoknuth"][str(contest)]=[-2,0] # rejoin 
    
    
### before 162
for contest in range(145,161+1):  
    data["cc189"][str(contest)]=[-2,0] # rejoin 
    
### before 163
for contest in range(118,162+1):  
    data["YuhanWu"][str(contest)]=[-2,0]    
    data["zmz666"][str(contest)]=[-2,0]
    data["wdyfy317138"][str(contest)]=[-2,0]
    data["WKelvinson"][str(contest)]=[-2,0]
    data["YutingLiu"][str(contest)]=[-2,0]
    data["blackp1nk"][str(contest)]=[-2,0]
for contest in range(138,162+1):  
    data["got7amy"][str(contest)]=[-2,0] # rejoin 
for contest in range(146,162+1):  
    data["user760"][str(contest)]=[-2,0] # rejoin 
data["OneDirection"]["163"]=[1457,2]  # manual record

### before 164
for contest in range(118,163+1): 
	data["greeneyes"][str(contest)]=[-2,0]    

### before 165
for contest in range(118,164+1): 
	data["concussion"][str(contest)]=[-2,0]   
for contest in range(157,164+1):  
    data["sequenzf"][str(contest)]=[-2,0] # rejoin 	

### before 166
for contest in range(118,165+1): 
	data["hongchenjack"][str(contest)]=[-2,0]  
	data["Yiyue15"][str(contest)]=[-2,0]  
	data["anhpp"][str(contest)]=[-2,0]   

### before 167
for contest in range(118,166+1): 
	data["LambertTao"][str(contest)]=[-2,0]  
	data["xcao65"][str(contest)]=[-2,0] 
for contest in range(161,166+1):  
    data["iwfahalfbloodunicorn"][str(contest)]=[-2,0] # rejoin 	
for contest in range(163,166+1):  
    data["dickbomb"][str(contest)]=[-2,0] # rejoin 	

### before 168    			
for contest in range(118,167+1): 
	data["shangxy"][str(contest)]=[-2,0] 
	data["yanyafeng"][str(contest)]=[-2,0] 
	data["hialvin"][str(contest)]=[-2,0] 
	data["Shirley-lan"][str(contest)]=[-2,0] 
for contest in range(124,167+1):  
    data["Lisanaaa"][str(contest)]=[-2,0] # rejoin 	

### before 169
for contest in range(118,168+1): 
	data["christine_christine"][str(contest)]=[-2,0] 
	data["xinchao0509"][str(contest)]=[-2,0] 
	data["insomniacat"][str(contest)]=[-2,0] 
	data["lilllllllll"][str(contest)]=[-2,0] 
	data["chongtan111200"][str(contest)]=[-2,0] 
	
### before 170
for contest in range(118,169+1): 
	data["luozj14"][str(contest)]=[-2,0] 
	data["overloading"][str(contest)]=[-2,0] 
	data["huanglanzhiguan"][str(contest)]=[-2,0] 
	data["0000alex1111"][str(contest)]=[-2,0] 
	data["lihao199408"][str(contest)]=[-2,0]
	data["LuckyHoungLeee"][str(contest)]=[-2,0]
for contest in range(167,169+1):  
    data["fengw7"][str(contest)]=[-2,0] # rejoin 	
for contest in range(153,169+1):  
    data["venico19"][str(contest)]=[-2,0] # rejoin 	
	
### before 171
for contest in range(118,170+1): 
	data["bugattiforsamsam"][str(contest)]=[-2,0] 
	data["susususueeeeeee"][str(contest)]=[-2,0] 
	data["Achilles_M"][str(contest)]=[-2,0] 
	data["cindywmiao"][str(contest)]=[-2,0] 
	data["PHISSTOOD"][str(contest)]=[-2,0]
	data["lostleaf"][str(contest)]=[-2,0]
	data["emmm_"][str(contest)]=[-2,0]
	data["chenhaomaiji"][str(contest)]=[-2,0]
	data["KurosuHa"][str(contest)]=[-2,0]
	data["Blue_Epoch"][str(contest)]=[-2,0]
	data["yuhengc2"][str(contest)]=[-2,0]
	data["miguelmac"][str(contest)]=[-2,0]
for contest in range(167,170+1):  
    data["zpzpzzp2020"][str(contest)]=[-2,0] # rejoin 	
for contest in range(164,170+1):  
    data["zhengfu23"][str(contest)]=[-2,0] # rejoin     
for contest in range(166,170+1):  
    data["sunxiaohua"][str(contest)]=[-2,0] # rejoin    		
for contest in range(142,170+1):  
    data["ZhuYamei"][str(contest)]=[-2,0] # rejoin  	

### before 172
for contest in range(118,171+1): 
	data["kealyn"][str(contest)]=[-2,0] 
	data["lichunzhu"][str(contest)]=[-2,0] 
	data["bbbblues"][str(contest)]=[-2,0] 
	data["G_lory"][str(contest)]=[-2,0] 
	data["Isomorphic"][str(contest)]=[-2,0] 
	data["infmount"][str(contest)]=[-2,0] 
	data["zzhong511"][str(contest)]=[-2,0] 
	data["freemanzhang"][str(contest)]=[-2,0] 
	data["Neo_Chen"][str(contest)]=[-2,0] 	
	data["user7194i"][str(contest)]=[-2,0]
	data["lzl124631x"][str(contest)]=[-2,0] 
for contest in range(169,171+1):  		
	data["dickbomb"][str(contest)]=[-2,0] # rejoin 
for contest in range(161,171+1):  		
	data["tichen47"][str(contest)]=[-2,0] # rejoin 
for contest in range(169,171+1):  		
	data["sequenzf"][str(contest)]=[-2,0] # rejoin 			
	
	
### before 173
for contest in range(118,172+1): 
	data["lzl124631x"][str(contest)]=[-2,0] 
	data["sunhui"][str(contest)]=[-2,0] 
	data["harttle"][str(contest)]=[-2,0] 
	data["Jony_Cho"][str(contest)]=[-2,0] 
	data["CrhnbP"][str(contest)]=[-2,0] 
	data["JerryHaMa"][str(contest)]=[-2,0] 

### before 174
for contest in range(118,173+1): 
	data["notfxt"][str(contest)]=[-2,0] 
	data["Kerathy"][str(contest)]=[-2,0] 
	data["wangchuqiao93"][str(contest)]=[-2,0] 
	data["Jony_Cho"][str(contest)]=[-2,0] 
	data["obihai"][str(contest)]=[-2,0] 
for contest in range(170,173+1):  		
	data["ShangqiYang"][str(contest)]=[-2,0] # rejoin 
for contest in range(134,173+1):  		
	data["Kaiyu-Wang"][str(contest)]=[-2,0] # rejoin 	


### before 175
for contest in range(118,174+1): 
	data["laikwunsing"][str(contest)]=[-2,0] 
	data["biss"][str(contest)]=[-2,0] 
	data["ZihaoXue1995"][str(contest)]=[-2,0] 
	data["Zoe_Du"][str(contest)]=[-2,0] 
	data["VanCN"][str(contest)]=[-2,0]
	data["aChris"][str(contest)]=[-2,0]
	data["BlinkBamboo"][str(contest)]=[-2,0]
	data["YanJF"][str(contest)]=[-2,0]
	data["2valor"][str(contest)]=[-2,0] 
for contest in range(167,174+1):  		
	data["Dawnren123"][str(contest)]=[-2,0] # rejoin 
for contest in range(174,174+1):  		
	data["machaohcun"][str(contest)]=[-2,0] # rejoin 

data["Zoe_Du"]['175']=[5682,1]
data["LuckyHoungLeee"]['175']=[5045,2] 


### before 176
for contest in range(118,175+1): 
	data["oOoO0oOoO0oOo"][str(contest)]=[-2,0]
	data["thewisp"][str(contest)]=[-2,0]
	data["FighterNan"][str(contest)]=[-2,0]
	data["allen980123"][str(contest)]=[-2,0]
	data["BestQian"][str(contest)]=[-2,0]
	data["yanrucheng"][str(contest)]=[-2,0] 
	data["gabyXuan"][str(contest)]=[-2,0]
	data["kid1412z"][str(contest)]=[-2,0]
	data["aruhanliu2"][str(contest)]=[-2,0]
	data["user7687"][str(contest)]=[-2,0]
	data["Juny1He"][str(contest)]=[-2,0]
	data["lozy219"][str(contest)]=[-2,0]
for contest in range(174,175+1):  		
	data["aruba1"][str(contest)]=[-2,0] # rejoin 

### before 177
for contest in range(118,176+1): 
	data["Imma007"][str(contest)]=[-2,0]
	data["YI-DING"][str(contest)]=[-2,0]
	data["Ethan_M"][str(contest)]=[-2,0]
	data["alycia"][str(contest)]=[-2,0]
	data["ChelsieZ"][str(contest)]=[-2,0]
for contest in range(168,176+1):  		
	data["ChenDanni"][str(contest)]=[-2,0] # rejoin 

### before 178
for contest in range(118,177+1): 
	data["renjunyao"][str(contest)]=[-2,0]
	data["VivianVVang"][str(contest)]=[-2,0]
	data["Coup_De_Grace"][str(contest)]=[-2,0]
	data["tt198866"][str(contest)]=[-2,0]
	data["halolong"][str(contest)]=[-2,0]
	data["jxu349"][str(contest)]=[-2,0]
for contest in range(175,177+1):  		
	data["greeneyes"][str(contest)]=[-2,0] # rejoin 
for contest in range(133,177+1):  		
	data["supersam331"][str(contest)]=[-2,0] # rejoin 

### before 179
for contest in range(118,178+1): 
	data["Allllll"][str(contest)]=[-2,0]

### before 180
for contest in range(118,179+1): 
	data["ziyezhu92"][str(contest)]=[-2,0]
	data["jerryxyj289"][str(contest)]=[-2,0]
	data["nliu_l"][str(contest)]=[-2,0]
	data["meiyiyan"][str(contest)]=[-2,0]
for contest in range(176,179+1):  		
	data["Yiyue15"][str(contest)]=[-2,0] # rejoin 

### before 181
for contest in range(118,180+1): 
	data["hptcyhj"][str(contest)]=[-2,0]
	data["hw2020"][str(contest)]=[-2,0]
	data["YuchenYang1997"][str(contest)]=[-2,0]
	data["ShidaLei"][str(contest)]=[-2,0]
	data["Yao_Yin"][str(contest)]=[-2,0]
	data["zyw_code"][str(contest)]=[-2,0]
	data["deadstorm"][str(contest)]=[-2,0]
	data["chenjianxu97"][str(contest)]=[-2,0]
	data["michelle_sima"][str(contest)]=[-2,0]
	data["CE_RE_WAyitiaolong"][str(contest)]=[-2,0]
for contest in range(180,180+1):  		
	data["Kerathy"][str(contest)]=[-2,0] # rejoin 	
for contest in range(177,180+1):  		
	data["Charles000"][str(contest)]=[-2,0] # rejoin 		

### before 182
for contest in range(118,181+1): 
	data["wang2019"][str(contest)]=[-2,0]	
	data["YoungForest"][str(contest)]=[-2,0]	
	data["kylelovealgo"][str(contest)]=[-2,0]	
	data["lishichengyan"][str(contest)]=[-2,0]	
	data["ruanys"][str(contest)]=[-2,0]	
	data["scarlett_jl"][str(contest)]=[-2,0]	
	data["klutzCoder"][str(contest)]=[-2,0]	
	data["Xingdong_Cao"][str(contest)]=[-2,0]	
	data["Malik-Jia"][str(contest)]=[-2,0]	
	data["besieger"][str(contest)]=[-2,0]	

### before 183
for contest in range(118,182+1): 
	data["jwang89225"][str(contest)]=[-2,0]	
	data["coding_meowmeow"][str(contest)]=[-2,0]	
	data["fanzhh"][str(contest)]=[-2,0]	
	data["ddwysg1"][str(contest)]=[-2,0]	
	data["larui529"][str(contest)]=[-2,0]	
	data["zhongqusc"][str(contest)]=[-2,0]	
	data["dalaobi"][str(contest)]=[-2,0]	
	data["homily707"][str(contest)]=[-2,0]	
	data["Xiuyang"][str(contest)]=[-2,0]	
for contest in range(181,182+1):  		
	data["WKelvinson"][str(contest)]=[-2,0] # rejoin 	
for contest in range(166,182+1):  		
	data["TOYAMA_NAO"][str(contest)]=[-2,0] # rejoin 
for contest in range(153,182+1):  		
	data["liuleo"][str(contest)]=[-2,0] # rejoin 		

### before 184
for contest in range(118,183+1): 
	data["Lawliet890"][str(contest)]=[-2,0]	
	data["zyzz1234"][str(contest)]=[-2,0]	
	data["hssrut"][str(contest)]=[-2,0]	
	data["alanlzl"][str(contest)]=[-2,0]	
	data["axiu777"][str(contest)]=[-2,0]	
for contest in range(178,183+1):  		
	data["KurosuHa"][str(contest)]=[-2,0] # rejoin 		


### before 185
for contest in range(118,184+1): 
	data["pku_erutan"][str(contest)]=[-2,0]	
	data["skierlin"][str(contest)]=[-2,0]	
	data["codingmushroom"][str(contest)]=[-2,0]	
	data["keepswimming"][str(contest)]=[-2,0]	
	data["sxd32550"][str(contest)]=[-2,0]	
data["jasonzzzz"]["185"]=[2133,3]		# rename
data["zpzpzzp2020"]["185"]=[2705,3]		# rename

### before 186
for contest in range(118,185+1): 
	data["Hangzhi"][str(contest)]=[-2,0]	
	data["derekW"][str(contest)]=[-2,0]	
	data["Jtx_"][str(contest)]=[-2,0]	
	data["lwh14710"][str(contest)]=[-2,0]	
	data["LyannaGoGoGo"][str(contest)]=[-2,0]	

### before 187
for contest in range(118,186+1): 
	data["leileimiao"][str(contest)]=[-2,0]	
	data["pjequilibrium"][str(contest)]=[-2,0]	
	data["izhongyuting"][str(contest)]=[-2,0]	
	data["swift9"][str(contest)]=[-2,0]	
for contest in range(185,186+1):  		
	data["zerotrac2"][str(contest)]=[-2,0] # rejoin 	


### before 188
data["Chrisify"]=data["aChris"]
data.pop("aChris")
data["ddoudle"]=data["Xingdong_Cao"]
data.pop("Xingdong_Cao")
data["lance_skier"]=data["skierlin"]
data.pop("skierlin")
for contest in range(118,187+1): 
	data["wenjun_gael"][str(contest)]=[-2,0]	
	data["edisonnie"][str(contest)]=[-2,0]	
	data["xywang0520"][str(contest)]=[-2,0]	
	data["arignote"][str(contest)]=[-2,0]	
for contest in range(184,187+1):  		
	data["sequenzf"][str(contest)]=[-2,0] # rejoin 

## before 189
for contest in range(118,188+1): 
	data["Googlehsieh"][str(contest)]=[-2,0]	
for contest in range(162,188+1):  		
	data["JamesCool"][str(contest)]=[-2,0] # rejoin 
for contest in range(169,188+1):  		
	data["MaggieZhao95"][str(contest)]=[-2,0] # rejoin 
for contest in range(172,188+1):  		
	data["Mengqian"][str(contest)]=[-2,0] # rejoin 

## before 190
for contest in range(118,189+1): 
	data["cindy199707"][str(contest)]=[-2,0]	
	data["haimingz112"][str(contest)]=[-2,0]
	data["457368837"][str(contest)]=[-2,0]
	data["zzh372024750"][str(contest)]=[-2,0]
for contest in range(181,189+1):  		
	data["dickbomb"][str(contest)]=[-2,0] # rejoin 
for contest in range(183,189+1):  		
	data["BestQian"][str(contest)]=[-2,0] # rejoin 

## before 191
for contest in range(118,190+1): 
	data["cyn3966"][str(contest)]=[-2,0]	
	data["htkzmo"][str(contest)]=[-2,0]
	data["Luna_Zhang26"][str(contest)]=[-2,0]
for contest in range(187,190+1):  		
	data["zhu_irse"][str(contest)]=[-2,0] # rejoin 
for contest in range(170,190+1):  		
	data["Journey_Long"][str(contest)]=[-2,0] # rejoin 

## before 192
for contest in range(118,191+1): 
	data["zebox"][str(contest)]=[-2,0]	
	data["huangyuyang"][str(contest)]=[-2,0]
	data["wangyxwyx"][str(contest)]=[-2,0]
	data["davidguuuo"][str(contest)]=[-2,0]

## before 193
for contest in range(174,192+1):  		
	data["user760"][str(contest)]=[-2,0] # rejoin 

## before 195
for contest in range(118,194+1):  		
	data["chaoqin-li"][str(contest)]=[-2,0] 
	data["Khan_2020"][str(contest)]=[-2,0]
for contest in range(183,194+1):  
	data["Neo_Chen"][str(contest)]=[-2,0]	# rejoin 	
for contest in range(188,194+1):  
	data["YanJF"][str(contest)]=[-2,0]	# rejoin 	
for contest in range(187,194+1):  
	data["Duuuuu"][str(contest)]=[-2,0]	# rejoin 
for contest in range(135,194+1):  
	data["huyouhyw"][str(contest)]=[-2,0]	# rejoin 

## before 196
for contest in range(118,195+1):  		
	data["YaoyaoChang"][str(contest)]=[-2,0] 
	data["nanotrt2333"][str(contest)]=[-2,0]

## before 197
for contest in range(118,196+1):  		
	data["alsvia"][str(contest)]=[-2,0] 
	data["jamesfan1101"][str(contest)]=[-2,0]
	data["lbyxiafei"][str(contest)]=[-2,0]
	data["darkaimagic"][str(contest)]=[-2,0]

## before 198
for contest in range(118,197+1):  		
	data["LeetCoding_Master"][str(contest)]=[-2,0] 
	data["shuijian7"][str(contest)]=[-2,0]
	data["tiandaliu"][str(contest)]=[-2,0]
	data["crystalmiumiu"][str(contest)]=[-2,0]
	data["Silver_Blade"][str(contest)]=[-2,0]
	data["yinjun"][str(contest)]=[-2,0]
	data["lisy14"][str(contest)]=[-2,0]
for contest in range(186,197+1):  		
	data["kylelovealgo"][str(contest)]=[-2,0] # rejoin 	

## before 199
for contest in range(118,198+1):  	
	data["wcy23"][str(contest)]=[-2,0]
for contest in range(185,198+1):  		
	data["fengw7"][str(contest)]=[-2,0] # rejoin 	
for contest in range(193,198+1):  		
	data["yiyue15"][str(contest)]=[-2,0] # rejoin 		

## before 201
for contest in range(118,200+1):  	
	data["buffa"][str(contest)]=[-2,0]
	data["shenshun"][str(contest)]=[-2,0]
	data["X_Chen6"][str(contest)]=[-2,0]

for contest in range(194,200+1):  		
	data["FightEveryDay"][str(contest)]=[-2,0] # rejoin 

## before 202
for contest in range(118,201+1):  	
	data["ilovejunghyun"][str(contest)]=[-2,0]
	data["JDEP"][str(contest)]=[-2,0]
	data["mayintong"][str(contest)]=[-2,0]
for contest in range(199,201+1):  		
	data["laikwunsing"][str(contest)]=[-2,0] # rejoin 	

## before 203
for contest in range(118,202+1):  	
	data["youjiahan"][str(contest)]=[-2,0]
for contest in range(186,202+1):  	
	data["WKelvinson"][str(contest)]=[-2,0] # rejoin
for contest in range(193,202+1):  	
	data["chenhaomaiji"][str(contest)]=[-2,0] # rejoin	

## before 204
for contest in range(195,203+1):  	
	data["zebox"][str(contest)]=[-2,0]  # rejoin
for contest in range(193,203+1):  	
	data["wenyou"][str(contest)]=[-2,0] # rejoin
for contest in range(188,203+1):  	
	data["Charles000"][str(contest)]=[-2,0] # rejoin	
for contest in range(194,203+1):  	
	data["wang2019"][str(contest)]=[-2,0] # rejoin	

## before 205
for contest in range(118,204+1):  	
	data["NuozhouXu"][str(contest)]=[-2,0]
	data["ShizukaYee"][str(contest)]=[-2,0]
	data["ScottCC"][str(contest)]=[-2,0]
	data["Castling"][str(contest)]=[-2,0]
	data["OliverGates"][str(contest)]=[-2,0]
	data["am0320"][str(contest)]=[-2,0]

## before 206
for contest in range(118,205+1):  	
	data["tigermlt"][str(contest)]=[-2,0]
	data["pku-zbt"][str(contest)]=[-2,0]

## before 207
for contest in range(118,206+1):  	
	data["monaziyi"][str(contest)]=[-2,0]
	data["yi-zhi-xiao-ruo-ji"][str(contest)]=[-2,0]
	data["wwwap"][str(contest)]=[-2,0]
	data["bill04128682"][str(contest)]=[-2,0]
	data["yangshaoqian111"][str(contest)]=[-2,0]
	data["qwerjkl112"][str(contest)]=[-2,0]
	data["lichenz"][str(contest)]=[-2,0]
	data["homily707"][str(contest)]=[-2,0]
	data["mcuallen"][str(contest)]=[-2,0]
	data["lichenz"][str(contest)]=[-2,0]
for contest in range(164,206+1):  	
	data["nanjers"][str(contest)]=[-2,0] # rejoin	
for contest in range(205,206+1):  	
	data["jamesfan1101"][str(contest)]=[-2,0] # rejoin	
for contest in range(183,206+1):  	
	data["please_AC"][str(contest)]=[-2,0] # rejoin		

## before 208
for contest in range(118,207+1):  	
	data["zhangsz1998"][str(contest)]=[-2,0]
	data["xiapengchng"][str(contest)]=[-2,0]
	data["Arsenal-591"][str(contest)]=[-2,0]
data["Arsenal-591"]["208"]=[492,4]
data["yi-zhi-xiao-ruo-ji"]["208"]=[780,4]

## before 209
for contest in range(118,208+1):  	
	data["FreshBing"][str(contest)]=[-2,0]
for contest in range(179,208+1):  	
	data["BlinkBamboo"][str(contest)]=[-2,0] # rejoin	

## before 210
for contest in range(118,209+1):  	
	data["li-jinze"][str(contest)]=[-2,0]
	data["woshilxd912"][str(contest)]=[-2,0]

## before 211
for contest in range(118,210+1):  	
	data["mengmoya"][str(contest)]=[-2,0]
	data["hanzhoutang"][str(contest)]=[-2,0]
	data["keepPace"][str(contest)]=[-2,0]
	data["lynnnaive16"][str(contest)]=[-2,0]
	data["zgtmy"][str(contest)]=[-2,0]
	data["forresty"][str(contest)]=[-2,0]
	data["lilydenris"][str(contest)]=[-2,0]
for contest in range(207,210+1):  	
	data["huangyuyang"][str(contest)]=[-2,0] # rejoin		

## before 212
for contest in range(118,211+1):  	
	data["vRussell"][str(contest)]=[-2,0]
	data["wenyu3"][str(contest)]=[-2,0]

## before 213
for contest in range(118,212+1):  	
	data["Courtmouse"][str(contest)]=[-2,0]
	data["ruofeisan"][str(contest)]=[-2,0]
	data["YangXiYi"][str(contest)]=[-2,0]
	data["ChenQuanWei7"][str(contest)]=[-2,0]
for contest in range(209,212+1):  	
	data["tigermlt"][str(contest)]=[-2,0] # rejoin	

## before 214
for contest in range(118,213+1):  	
	data["tsunamixiao"][str(contest)]=[-2,0]
	data["hongleyou"][str(contest)]=[-2,0]
	data["skd233"][str(contest)]=[-2,0]

## before 215
for contest in range(118,214+1):  	
	data["EdmizJay"][str(contest)]=[-2,0]

## before 216
for contest in range(118,215+1):  	
	data["maoyp"][str(contest)]=[-2,0]
	data["yinghuahu"][str(contest)]=[-2,0]
	data["lighteningzhang"][str(contest)]=[-2,0]
for contest in range(206,215+1):  	
	data["chenjianxu97"][str(contest)]=[-2,0] # rejoin	

## before 217
for contest in range(118,216+1):  	
	data["wxhelloworld"][str(contest)]=[-2,0]

## before 218
for contest in range(118,217+1):  	
	data["Byleth"][str(contest)]=[-2,0]
	

## before 219
for contest in range(118,218+1):  	
	data["ryoyukiyangy"][str(contest)]=[-2,0]	
	data["rqren2018"][str(contest)]=[-2,0]
for contest in range(215,218+1):  	
	data["BlinkBamboo"][str(contest)]=[-2,0] # rejoin

## before 220
for contest in range(118,219+1):  	
	data["jiutiany1127"][str(contest)]=[-2,0]
for contest in range(202,219+1):  	
	data["0000alex1111"][str(contest)]=[-2,0] # rejoin

## before 222
for contest in range(118,219+1):  	
	data["fuchengshun"][str(contest)]=[-2,0]
	data["wan-catherine"][str(contest)]=[-2,0]
	data["xyzzzzzzzz"][str(contest)]=[-2,0]
	data["rayms"][str(contest)]=[-2,0]
	data["klutzCoder"][str(contest)]=[-2,0]
	data["z1m"][str(contest)]=[-2,0]
	data["window0105"][str(contest)]=[-2,0]
	data["hc167"][str(contest)]=[-2,0]

## before 223
for contest in range(118,222+1):  	
	data["jja725"][str(contest)]=[-2,0]
	data["stevenhuang42195"][str(contest)]=[-2,0]
	data["changyu_jiang"][str(contest)]=[-2,0]
	data["FunBam"][str(contest)]=[-2,0]
	data["ddddyliu"][str(contest)]=[-2,0]
	data["apoi2333"][str(contest)]=[-2,0]
	data["zk299"][str(contest)]=[-2,0]
	data["chrisdzxu"][str(contest)]=[-2,0]
	data["33sharewithu"][str(contest)]=[-2,0]
	data["ShizukaYee"][str(contest)]=[-2,0]
	data["wqql"][str(contest)]=[-2,0]
	data["Alkyl"][str(contest)]=[-2,0]
	data["ruifeng"][str(contest)]=[-2,0]
for contest in range(221,222+1):  	
	data["wenyou"][str(contest)]=[-2,0] # rejoin
for contest in range(217,222+1):  	
	data["jamesfan1101"][str(contest)]=[-2,0] # rejoin
data["tangere"]['223']=[929,3]

## before 224
for contest in range(118,223+1):  	
	data["axjin"][str(contest)]=[-2,0]
	data["yuanlu0210"][str(contest)]=[-2,0]
	data["nickee1942"][str(contest)]=[-2,0]
	data["home_z"][str(contest)]=[-2,0]
data["tangere"]['223']=[929,3]	

## before 225
for contest in range(118,224+1):  	
	data["blackspinner"][str(contest)]=[-2,0]
	data["REED_W"][str(contest)]=[-2,0]
	data["zwang96"][str(contest)]=[-2,0]
	data["sam_lee_"][str(contest)]=[-2,0]
	data["YukiWang"][str(contest)]=[-2,0]
	data["Zhang957"][str(contest)]=[-2,0]
	data["conanjinming"][str(contest)]=[-2,0]
for contest in range(211,224+1):  	
	data["zebox"][str(contest)]=[-2,0] # rejoin
for contest in range(192,224+1):  	
	data["dickbomb"][str(contest)]=[-2,0] # rejoin

## before 226
for contest in range(118,225+1):  	
	data["slurpyFart"][str(contest)]=[-2,0]
	data["Kamikakushi"][str(contest)]=[-2,0]

## before 227
for contest in range(118,226+1):  	
	data["zqsgopyyq"][str(contest)]=[-2,0]

## before 228
for contest in range(118,227+1):  	
	data["y-square"][str(contest)]=[-2,0]
for contest in range(218,227+1):  	
	data["tigermlt"][str(contest)]=[-2,0] # rejoin

## before 229
for contest in range(118,228+1):  	
	data["inucla"][str(contest)]=[-2,0]
	data["ruizhang199509"][str(contest)]=[-2,0]
	data["SDE2018_Carson_Yingying"][str(contest)]=[-2,0]
	data["weeeed"][str(contest)]=[-2,0]
	data["Lunaaaa"][str(contest)]=[-2,0]
	data["puuuuuuuuuuuuu"][str(contest)]=[-2,0]

## before 230
for contest in range(118,229+1):  	
	data["zhenguowcs"][str(contest)]=[-2,0]

## before 231
for contest in range(118,230+1):  	
	data["jja725"][str(contest)]=[-2,0]
	data["bc2615"][str(contest)]=[-2,0]
	data["delphih"][str(contest)]=[-2,0]
for contest in range(221,230+1):  	
	data["htkzmo"][str(contest)]=[-2,0]
for contest in range(208,230+1):  	
	data["wanyoyo"][str(contest)]=[-2,0]	

## before 232
for contest in range(118,231+1): 
	data["deepli"][str(contest)]=[-2,0]
	data["quantuminfo"][str(contest)]=[-2,0]	

## before 233
for contest in range(118,232+1): 
	data["ZhemingX"][str(contest)]=[-2,0]
	data["kstxdy"][str(contest)]=[-2,0]	
	data["sugaruncle1996"][str(contest)]=[-2,0]	
	data["Zoey-ZOU"][str(contest)]=[-2,0]	
	data["songx544"][str(contest)]=[-2,0]	
	data["AmeliaHe98"][str(contest)]=[-2,0]	
	data["yufeng0827"][str(contest)]=[-2,0]	
for contest in range(188,232+1):  	
	data["yuhengc2"][str(contest)]=[-2,0] # rejoin

## before 234
for contest in range(118,233+1): 
	data["ViribusUnitis"][str(contest)]=[-2,0]

## before 235
for contest in range(118,234+1): 
	data["caoboxiao"][str(contest)]=[-2,0]

## before 236
for contest in range(118,235+1): 
	data["TimSYQQX"][str(contest)]=[-2,0]
	data["playfair"][str(contest)]=[-2,0]
for contest in range(190,235+1):  	
	data["KurosuHa"][str(contest)]=[-2,0] # rejoin

## before 237
for contest in range(118,236+1): 
	data["RomainTian"][str(contest)]=[-2,0]
	data["MaskRay"][str(contest)]=[-2,0]
	data["efgonzalez"][str(contest)]=[-2,0]

## before 238
for contest in range(118,237+1): 
	data["nyu_ldf"][str(contest)]=[-2,0]
	data["guyang123"][str(contest)]=[-2,0]
	data["youyou331"][str(contest)]=[-2,0]
	data["SaveThePlanet"][str(contest)]=[-2,0]
	data["luyifan1996"][str(contest)]=[-2,0]
	data["corn2597"][str(contest)]=[-2,0]
	data["hellocici"][str(contest)]=[-2,0]
	data["han3000"][str(contest)]=[-2,0]
	data["guanhao2"][str(contest)]=[-2,0]
for contest in range(228,237+1):  	
	data["WKelvinson"][str(contest)]=[-2,0] # rejoin

## before 239
for contest in range(118,238+1): 
	data["jianghd1996"][str(contest)]=[-2,0]
	data["kesihai"][str(contest)]=[-2,0]
	data["HarrisonShen"][str(contest)]=[-2,0]
	data["bxiao_ca"][str(contest)]=[-2,0]
for contest in range(128,238+1): 
	data["banrenmasanxing"][str(contest)]=[-2,0] # rejoin

## before 240
for contest in range(118,239+1): 
	data["direction"][str(contest)]=[-2,0]
	data["upupming"][str(contest)]=[-2,0]
	data["ryanwong0127"][str(contest)]=[-2,0]
	data["Saiyan_fdy"][str(contest)]=[-2,0]
	data["zxiaoqi1"][str(contest)]=[-2,0]
	data["remfzh"][str(contest)]=[-2,0]
	data["zrts"][str(contest)]=[-2,0]
	data["cozlind"][str(contest)]=[-2,0]
	data["HIT_TOM"][str(contest)]=[-2,0]
	data["NaoJoeMiao"][str(contest)]=[-2,0]
for contest in range(206,239+1): 
	data["LeetCodeSuperman"][str(contest)]=[-2,0] # rejoin
for contest in range(235,239+1): 
	data["insomniacat"][str(contest)]=[-2,0] # rejoin	


## before 241
for contest in range(118,240+1): 
	data["goodstudyqaq"][str(contest)]=[-2,0]
	data["MSY16"][str(contest)]=[-2,0]
	data["bush11"][str(contest)]=[-2,0]
	data["zmxsdu"][str(contest)]=[-2,0]
	data["zzzxxAkir"][str(contest)]=[-2,0]
	data["zhichuan"][str(contest)]=[-2,0]

## before 242
for contest in range(118,241+1): 
	data["Tyrande"][str(contest)]=[-2,0]
	data["ashzzyj"][str(contest)]=[-2,0]
	data["migeater"][str(contest)]=[-2,0]
	data["perry304"][str(contest)]=[-2,0]
	data["universer2009"][str(contest)]=[-2,0]
	data["thinkiny"][str(contest)]=[-2,0]
	data["erds44"][str(contest)]=[-2,0]
	data["WeijieChen0_0"][str(contest)]=[-2,0]
for contest in range(211,241+1): 
	data["Castling"][str(contest)]=[-2,0] # rejoin	
for contest in range(217,241+1): 
	data["lichenz"][str(contest)]=[-2,0] # rejoin	

## before 243
for contest in range(118,242+1): 
	data["tainule"][str(contest)]=[-2,0]
	data["lightmiao"][str(contest)]=[-2,0]
	data["daybreaker678"][str(contest)]=[-2,0]
	data["silvertint10"][str(contest)]=[-2,0]
	data["maobing"][str(contest)]=[-2,0]

## before 244
for contest in range(118,243+1): 
	data["senliu_ac"][str(contest)]=[-2,0]
	data["jozdortraz"][str(contest)]=[-2,0]
	data["marfemale"][str(contest)]=[-2,0]
	data["Ghostk1590"][str(contest)]=[-2,0]
	data["ningziwen"][str(contest)]=[-2,0]
	data["skqliao"][str(contest)]=[-2,0]
for contest in range(230,243+1): 
	data["aChris"][str(contest)]=[-2,0] # rejoin	
for contest in range(241,243+1): 
	data["bill04128682"][str(contest)]=[-2,0] # rejoin		

## before 245
for contest in range(118,244+1): 
	data["ZeRoLJ42"][str(contest)]=[-2,0]
	data["cguo"][str(contest)]=[-2,0]
	data["lianxin_cn"][str(contest)]=[-2,0]
	data["faang2022"][str(contest)]=[-2,0]
for contest in range(167,244+1): 
	data["jzcheng"][str(contest)]=[-2,0] # rejoin	
for contest in range(226,244+1): 
	data["dickbomb"][str(contest)]=[-2,0] # rejoin	

## before 246
for contest in range(118,245+1): 
	data["lih627"][str(contest)]=[-2,0]
	data["shyhaimao"][str(contest)]=[-2,0]
	data["flagamy"][str(contest)]=[-2,0]
	data["meowbawang"][str(contest)]=[-2,0]
	data["weiliang515"][str(contest)]=[-2,0]
	data["Jack_Ma1024"][str(contest)]=[-2,0]
	data["jingwenxxx"][str(contest)]=[-2,0]	
for contest in range(197,245+1): 
	data["wangyxwyx"][str(contest)]=[-2,0] # rejoin	
data["han3000"]["246"]=[637,3]

## before 247
for contest in range(118,246+1): 
	data["LeetCodeForce"][str(contest)]=[-2,0]
	data["huangfq07"][str(contest)]=[-2,0]
	data["Evolut1on"][str(contest)]=[-2,0]
	data["ggggle"][str(contest)]=[-2,0]
	data["hakunamatete"][str(contest)]=[-2,0]
	data["leetcodelibo"][str(contest)]=[-2,0]

## before 248
for contest in range(118,247+1): 
	data["ryanzhang29"][str(contest)]=[-2,0]
	data["zhouxiongjia"][str(contest)]=[-2,0]
	data["SupervisorMayHap"][str(contest)]=[-2,0]

## before 249
for contest in range(118,248+1): 
	data["fangdanzai"][str(contest)]=[-2,0]
	data["M954"][str(contest)]=[-2,0]
for contest in range(246,248+1): 
	data["yuhengc2"][str(contest)]=[-2,0] # rejoin	
for contest in range(141,248+1): 
	data["wyzhang421"][str(contest)]=[-2,0] # rejoin	
for contest in range(195,248+1): 
	data["Yao_Yin"][str(contest)]=[-2,0] # rejoin		

## before 250
for contest in range(118,249+1): 
	data["27rabbitlt"][str(contest)]=[-2,0]
	data["YUFENGWANG"][str(contest)]=[-2,0]
	data["sssssummer"][str(contest)]=[-2,0]

## before 251
for contest in range(118,250+1): 
	data["vanstar123456"][str(contest)]=[-2,0]
	data["whtttth"][str(contest)]=[-2,0]
	data["sirgarfield"][str(contest)]=[-2,0]
	data["yllclover"][str(contest)]=[-2,0]
	data["danielxuforever"][str(contest)]=[-2,0]
	data["bttsv"][str(contest)]=[-2,0]
for contest in range(140,250+1): 
	data["jmzhang18"][str(contest)]=[-2,0] # rejoin	
for contest in range(229,250+1): 
	data["james_fan1101"][str(contest)]=[-2,0] # rejoin	

## before 252
for contest in range(188,251+1): 
	data["liulaoye135"][str(contest)]=[-2,0] # rejoin	

## before 253
for contest in range(118,252+1): 
	data["daojingLeetcode"][str(contest)]=[-2,0]
	data["TRDample"][str(contest)]=[-2,0]
for contest in range(245,252+1): 
	data["MSY16"][str(contest)]=[-2,0] # rejoin	
for contest in range(247,252+1): 
	data["ScottCC"][str(contest)]=[-2,0] # rejoin	
for contest in range(148,252+1): 
	data["KyleAC"][str(contest)]=[-2,0] # rejoin

## before 254
for contest in range(118,253+1): 
	data["LeeShengkai"][str(contest)]=[-2,0]
	data["zzgreen"][str(contest)]=[-2,0]
	data["CharlieZyl"][str(contest)]=[-2,0]
	data["bit3tbb"][str(contest)]=[-2,0]

## before 255
for contest in range(118,254+1): 
	data["xzy19951213"][str(contest)]=[-2,0]
	data["zyg3328"][str(contest)]=[-2,0]
	data["chenzhaojie1997"][str(contest)]=[-2,0]
	data["zjrenivan"][str(contest)]=[-2,0]
	data["Zheng_Four_Oranges"][str(contest)]=[-2,0]
	data["fang_w"][str(contest)]=[-2,0]	
for contest in range(222,254+1): 
	data["yiyue15"][str(contest)]=[-2,0] # rejoin

data["chenzhaojie1997"]["255"]=[2057,2]
data["xzy19951213"]["255"]=[-1,0]
data["zjrenivan"]["255"]=[-1,0]
data["fang_w"]["255"]=[1450,2]
data["Zheng_Four_Oranges"]["255"]=[130,3]	

## before 256
for contest in range(118,255+1): 	
	data["oaixuroab"][str(contest)]=[-2,0]
	data["SteveSunTech"][str(contest)]=[-2,0]	
for contest in range(195,255+1): 
	data["hialvin"][str(contest)]=[-2,0] # rejoin

## before 257
for contest in range(118,256+1): 	
	data["shogunpang"][str(contest)]=[-2,0]
	data["tzsysu"][str(contest)]=[-2,0]	
for contest in range(204,256+1): 
	data["fengw7"][str(contest)]=[-2,0] # rejoin

## before 258
for contest in range(118,257+1): 	
	data["hit_kong"][str(contest)]=[-2,0]
	data["coryking"][str(contest)]=[-2,0]	
	data["wfnuser"][str(contest)]=[-2,0]	
	data["WRWRW"][str(contest)]=[-2,0]	
	data["forever_moon"][str(contest)]=[-2,0]	
	data["linjiale"][str(contest)]=[-2,0]	
for contest in range(219,257+1): 
	data["larui529"][str(contest)]=[-2,0] # rejoin

## before 259
for contest in range(118,258+1): 	
	data["GreatL"][str(contest)]=[-2,0]
	data["nirodha"][str(contest)]=[-2,0]
	data["Juwentus"][str(contest)]=[-2,0]
	data["Hhhoyuu"][str(contest)]=[-2,0]
	data["Biteyou"][str(contest)]=[-2,0]
	data["rookie_my"][str(contest)]=[-2,0]
	data["goldAdventure"][str(contest)]=[-2,0]
	data["XYqqq777"][str(contest)]=[-2,0]
	data["fsyun"][str(contest)]=[-2,0]

## before 260
for contest in range(118,259+1): 	
	data["jiekun"][str(contest)]=[-2,0]
	data["ray_mzy"][str(contest)]=[-2,0]
	data["alicila"][str(contest)]=[-2,0]
	data["jiaxuqin"][str(contest)]=[-2,0]
	data["cyzh"][str(contest)]=[-2,0]

for contest in range(199,259+1):
	data["BestQian"][str(contest)]=[-2,0] # rejoin
for contest in range(199,259+1):
	data["zhu_irse"][str(contest)]=[-2,0] # rejoin	
for contest in range(243,259+1):
	data["9caiji"][str(contest)]=[-2,0] # rejoin	

## before 261
for contest in range(118,260+1): 	
	data["jam64"][str(contest)]=[-2,0]
	data["super468"][str(contest)]=[-2,0]
	data["bourbonwhiskey"][str(contest)]=[-2,0]
	data["fireee"][str(contest)]=[-2,0]
	data["ayanamiaaa"][str(contest)]=[-2,0]
for contest in range(211,260+1):
	data["leileimiao"][str(contest)]=[-2,0] # rejoin

## before 262
for contest in range(118,261+1): 	
	data["v-ger"][str(contest)]=[-2,0]
	data["immajm"][str(contest)]=[-2,0]
	data["mercerchen"][str(contest)]=[-2,0]
	data["chiro_11"][str(contest)]=[-2,0]
	data["PurplePearl"][str(contest)]=[-2,0]
	data["zys01310131"][str(contest)]=[-2,0]
	data["weijiag"][str(contest)]=[-2,0]
	data["hjx2016"][str(contest)]=[-2,0]
	data["Oyyko"][str(contest)]=[-2,0]
	data["roccopass"][str(contest)]=[-2,0]
for contest in range(249,261+1):
	data["bxiao_ca"][str(contest)]=[-2,0] # rejoin
for contest in range(260,261+1):
	data["hongrubb"][str(contest)]=[-2,0] # rejoin

## before 263
for contest in range(118,262+1): 	
	data["elvistqchen"][str(contest)]=[-2,0]
	data["seekQ"][str(contest)]=[-2,0]
	data["Mikayla333"][str(contest)]=[-2,0]
	data["haruhiui"][str(contest)]=[-2,0]
	data["digmouse"][str(contest)]=[-2,0]
	data["Rainyforest"][str(contest)]=[-2,0]
	data["nijiademianbao"][str(contest)]=[-2,0]
## before 264
for contest in range(118,263+1): 	
	data["shiyaow"][str(contest)]=[-2,0]
	data["hkhzzz"][str(contest)]=[-2,0]
	data["Sato_Ken"][str(contest)]=[-2,0]
	data["FreeYourMind"][str(contest)]=[-2,0]
	data["answerer"][str(contest)]=[-2,0]	
for contest in range(263,263+1):
	data["LeeShengkai"][str(contest)]=[-2,0] # rejoin
for contest in range(263,263+1):
	data["lianxin_cn"][str(contest)]=[-2,0] # rejoin

## before 265
for contest in range(118,264+1): 	
	data["Jamesleons"][str(contest)]=[-2,0]
	data["REDSREDS"][str(contest)]=[-2,0]
	data["zeningc"][str(contest)]=[-2,0]
	data["Hogwartsss"][str(contest)]=[-2,0]
	data["scau_grated"][str(contest)]=[-2,0]

## before 266
for contest in range(118,265+1): 	
	data["jiechen067"][str(contest)]=[-2,0]
	data["Monsooooon"][str(contest)]=[-2,0]
	data["fatyuan"][str(contest)]=[-2,0]
	data["mtx2d"][str(contest)]=[-2,0]

## before 267
for contest in range(118,266+1): 	
	data["flyoceans"][str(contest)]=[-2,0]
	data["michelle_taco"][str(contest)]=[-2,0]
	data["irisbber"][str(contest)]=[-2,0]
	data["kuan525"][str(contest)]=[-2,0]
	data["kuailema9089"][str(contest)]=[-2,0]

## before 268
for contest in range(118,267+1): 	
	data["_Hy3"][str(contest)]=[-2,0]
	data["grcd"][str(contest)]=[-2,0]
	data["zhongdizhu"][str(contest)]=[-2,0]
	data["bl2621"][str(contest)]=[-2,0]
for contest in range(265,267+1):
	data["PurplePearl"][str(contest)]=[-2,0] # rejoin

## before 269
for contest in range(118,268+1): 	
	data["wqricardo"][str(contest)]=[-2,0]
	data["Leetcode_Pro"][str(contest)]=[-2,0]
	data["zz659749"][str(contest)]=[-2,0]
	data["ceaxyz"][str(contest)]=[-2,0]
	data["KimTaeyeon"][str(contest)]=[-2,0]
for contest in range(205,268+1):
	data["Kaiyu-Wang"][str(contest)]=[-2,0] # rejoin
for contest in range(250,268+1):
	data["migeater"][str(contest)]=[-2,0] # rejoin


## before 270
for contest in range(118,269+1): 	
	data["rika321"][str(contest)]=[-2,0]
	data["AC_Mikoto"][str(contest)]=[-2,0]
	data["megurine"][str(contest)]=[-2,0]
	data["X_ray"][str(contest)]=[-2,0]
	data["chiakimio"][str(contest)]=[-2,0]
	data["wytlc"][str(contest)]=[-2,0]


## before 271
for contest in range(118,270+1): 	
	data["txu33"][str(contest)]=[-2,0]
	data["Time-limit-exceed"][str(contest)]=[-2,0]
	data["izackwu"][str(contest)]=[-2,0]
for contest in range(263,270+1):
	data["dickbomb"][str(contest)]=[-2,0] # rejoin	

## before 272
for contest in range(118,271+1): 	
	data["awayzjj"][str(contest)]=[-2,0]
	data["visionary_sg"][str(contest)]=[-2,0]
	data["Zhuoran_Liu"][str(contest)]=[-2,0]
for contest in range(232,271+1):
	data["rqren2018"][str(contest)]=[-2,0] # rejoin	

## before 273
for contest in range(118,272+1): 	
	data["ocavue"][str(contest)]=[-2,0]
	data["asherascout"][str(contest)]=[-2,0]
	data["OnMyOwn"][str(contest)]=[-2,0]
	data["N2510"][str(contest)]=[-2,0]	
for contest in range(269,272+1):
	data["rookie0080"][str(contest)]=[-2,0]
for contest in range(241,272+1):	
	data["SaveThePlanet"][str(contest)]=[-2,0] # rejoin	

## before 274
for contest in range(118,273+1): 	
	data["wy907645377"][str(contest)]=[-2,0]
	data["sjyang_"][str(contest)]=[-2,0]
	data["iofu728"][str(contest)]=[-2,0]
	data["curiosity-10"][str(contest)]=[-2,0]
for contest in range(265,273+1):
	data["wfnuser"][str(contest)]=[-2,0]
for contest in range(272,273+1):	
	data["jingwenxxx"][str(contest)]=[-2,0] # rejoin	


## before 275
for contest in range(118,274+1): 	
	data["wakme"][str(contest)]=[-2,0]
	data["axlsdtkl"][str(contest)]=[-2,0]
	data["Rogn"][str(contest)]=[-2,0]
	data["Haoyuw"][str(contest)]=[-2,0]
	data["jushuai_lfx"][str(contest)]=[-2,0]
	data["wen_chin"][str(contest)]=[-2,0]
	data["Terry95"][str(contest)]=[-2,0]
	data["stevensnake"][str(contest)]=[-2,0]
	data["mfk443838746"][str(contest)]=[-2,0]
	data["981377660LMT"][str(contest)]=[-2,0]
	data["ainoyume"][str(contest)]=[-2,0]
for contest in range(272,274+1):
	data["aChris"][str(contest)]=[-2,0]
for contest in range(237,274+1):
	data["klutzCoder"][str(contest)]=[-2,0]
for contest in range(267,274+1):
	data["liulaoye135"][str(contest)]=[-2,0]	

## before 276
for contest in range(118,275+1): 	
	data["blzhu"][str(contest)]=[-2,0]
	data["QinhaoChang"][str(contest)]=[-2,0]
	data["KYan20010323"][str(contest)]=[-2,0]
	data["Attttrx"][str(contest)]=[-2,0]
	data["miahall"][str(contest)]=[-2,0]
	data["yeahhuai"][str(contest)]=[-2,0]
for contest in range(260,275+1):
	data["WKelvinson"][str(contest)]=[-2,0]	
for contest in range(266,275+1):
	data["jamesfan1101"][str(contest)]=[-2,0]	

## before 277
for contest in range(118,276+1): 	
	data["zjbztianya"][str(contest)]=[-2,0]
	data["aguang-xyz"][str(contest)]=[-2,0]
	data["Haoyangerrr-MoMo"][str(contest)]=[-2,0]
	data["lu-chen-chen"][str(contest)]=[-2,0]
	data["yu-niang-niang"][str(contest)]=[-2,0]
	data["yypu"][str(contest)]=[-2,0]
	data["alastian"][str(contest)]=[-2,0]
for contest in range(246,276+1):
	data["KurosuHa"][str(contest)]=[-2,0]	
for contest in range(135,276+1):
	data["davidqing1991"][str(contest)]=[-2,0]	
data["jamesfan1101"]["277"]=[442,4]		

## before 278
for contest in range(118,277+1): 	
	data["wangdh15"][str(contest)]=[-2,0]
	data["yuliiia7"][str(contest)]=[-2,0]
	data["ruizhewu"][str(contest)]=[-2,0]
for contest in range(274,277+1): 	
	data["hongrubb52"][str(contest)]=[-2,0]

## before 279
for contest in range(118,278+1): 	
	data["dingmingcheng1"][str(contest)]=[-2,0]
	data["SSSuper"][str(contest)]=[-2,0]
	data["hzhang216"][str(contest)]=[-2,0]
	data["maomao6551675"][str(contest)]=[-2,0]
	data["jiangjinjinyxt"][str(contest)]=[-2,0]
	data["elaine93"][str(contest)]=[-2,0]
	data["Yifei_Chen"][str(contest)]=[-2,0]
	data["jeemzz147"][str(contest)]=[-2,0]
for contest in range(264,278+1): 	
	data["ddoudle"][str(contest)]=[-2,0]
for contest in range(127,278+1): 	
	data["QAMichaelPeng"][str(contest)]=[-2,0]	

## before 280
for contest in range(118,279+1): 	
	data["mengyuan1112"][str(contest)]=[-2,0]
	data["xy-li"][str(contest)]=[-2,0]
	data["wangsc98"][str(contest)]=[-2,0]
	data["lympanda"][str(contest)]=[-2,0]
	data["lxhgww"][str(contest)]=[-2,0]
for contest in range(205,279+1): 	
	data["zlpmichelle"][str(contest)]=[-2,0]
data["lxhgww"]["280"]=[388,4]

## before 281
for contest in range(118,280+1): 	
	data["awesomexiao123"][str(contest)]=[-2,0]
	data["zhi-zhi"][str(contest)]=[-2,0]
	data["FAANG_LOVER"][str(contest)]=[-2,0]
	data["kingsleycode"][str(contest)]=[-2,0]
	data["sheepforever"][str(contest)]=[-2,0]
for contest in range(217,280+1): 	
	data["X_Chen6"][str(contest)]=[-2,0]

## before 282
for contest in range(118,281+1): 	
	data["maxusun"][str(contest)]=[-2,0]
	data["fake_fan"][str(contest)]=[-2,0]
	data["ivennn"][str(contest)]=[-2,0]

## before 283
for contest in range(118,282+1): 	
	data["YLDJW"][str(contest)]=[-2,0]
	data["chintsai"][str(contest)]=[-2,0]
	data["s192516"][str(contest)]=[-2,0]
for contest in range(246,282+1): 	
	data["HarrisonShen"][str(contest)]=[-2,0]

## before 284
for contest in range(118,283+1): 	
	data["silencea"][str(contest)]=[-2,0]
	data["yeziyqf"][str(contest)]=[-2,0]
	data["ye92"][str(contest)]=[-2,0]
	data["AxelTchaikovsky"][str(contest)]=[-2,0]
for contest in range(279,283+1): 	
	data["PurplePearl"][str(contest)]=[-2,0]

## before 285
for contest in range(118,284+1): 	
	data["annoyingpatrick"][str(contest)]=[-2,0]
	data["kpole"][str(contest)]=[-2,0]
	data["wyz565169669"][str(contest)]=[-2,0]
	data["yqmmm"][str(contest)]=[-2,0]
	data["kirasj"][str(contest)]=[-2,0]

## before 286
for contest in range(118,285+1): 	
	data["masdc98"][str(contest)]=[-2,0]
	data["zju_might"][str(contest)]=[-2,0]
	data["XiaoXiangFei"][str(contest)]=[-2,0]

## before 287
for contest in range(118,286+1): 	
	data["bakey"][str(contest)]=[-2,0]
	data["WinKKKKy"][str(contest)]=[-2,0]
	data["wbbssr"][str(contest)]=[-2,0]
	data["PeanutPro"][str(contest)]=[-2,0]
	data["AkaBridge"][str(contest)]=[-2,0]
	data["code-devaslife"][str(contest)]=[-2,0]

for contest in range(264,286+1): 	
	data["zhichuan"][str(contest)]=[-2,0]  # rejoin

# data["shsf-fengyu"]=data["stayfoolish2"]
# data.pop("stayfoolish2")
for contest in range(150,286+1): 	
	data["shsf-fengyu"][str(contest)]=[-2,0]  # rejoin

for contest in range(271,286+1): 	
	data["mercerchen"][str(contest)]=[-2,0]  # rejoin

## before 288
for contest in range(118,287+1): 	
	data["sugaruncle1996"][str(contest)]=[-2,0]
	data["gude8997"][str(contest)]=[-2,0]
	data["flagoffer1999"][str(contest)]=[-2,0]
for contest in range(222,287+1): 	
	data["CrhnbP"][str(contest)]=[-2,0]  # rejoin
for contest in range(274,287+1): 	
	data["guyang123"][str(contest)]=[-2,0]  # rejoin
for contest in range(201,287+1): 	
	data["ChairmanMao"][str(contest)]=[-2,0]  # rejoin

## before 289
for contest in range(118,288+1): 	
	data["Andy-math"][str(contest)]=[-2,0]
	data["Yawn_Sean"][str(contest)]=[-2,0]
	data["mxc3"][str(contest)]=[-2,0]
	data["_otto"][str(contest)]=[-2,0]
	data["meyi"][str(contest)]=[-2,0]
	data["wssx349"][str(contest)]=[-2,0]
for contest in range(265,288+1): 	
	data["daojingLeetcode"][str(contest)]=[-2,0]  # rejoin
for contest in range(286,288+1): 	
	data["SaveThePlanet"][str(contest)]=[-2,0]  # rejoin

## before 290
for contest in range(118,289+1): 	
	data["AC_Barthes0131"][str(contest)]=[-2,0]
	data["liri0811"][str(contest)]=[-2,0]
for contest in range(279,289+1): 	
	data["Haoyangerrr-MoMo"][str(contest)]=[-2,0]  # rejoin

## before 291
for contest in range(118,290+1): 	
	data["hirokinakamura"][str(contest)]=[-2,0]
	data["damn-glamour"][str(contest)]=[-2,0]
for contest in range(138,290+1): 	
	data["magua-io"][str(contest)]=[-2,0]  # rejoin

## before 292
for contest in range(118,291+1): 	
	data["oli_mbp"][str(contest)]=[-2,0]
	data["vorlorn"][str(contest)]=[-2,0]
	data["Pisces311"][str(contest)]=[-2,0]
for contest in range(250,291+1): 	
	data["lichenz"][str(contest)]=[-2,0]  # rejoin	
for contest in range(275,291+1): 	
	data["Monsooooon"][str(contest)]=[-2,0] # rejoin	
data["lxhgww"]['292']=[76,4]
data["hongleyou"]['292']=[4229,2]
data["guyang123"]['292']=[810,4]
data["lympanda"]['292']=[123,4]
data["remfzh"]['292']=[315,4]

## before 293
for contest in range(118,292+1): 	
	data["thunderbolts"][str(contest)]=[-2,0]
	data["blahhhhhuwu"][str(contest)]=[-2,0]
for contest in range(291,292+1): 	
	data["ruizhewu"][str(contest)]=[-2,0] # rejoin	

## before 294
for contest in range(118,293+1): 	
	data["littewj"][str(contest)]=[-2,0]
	data["Fzldq"][str(contest)]=[-2,0]
	data["wayjiang"][str(contest)]=[-2,0]
	data["zhuimengren2138"][str(contest)]=[-2,0]
	data["chui"][str(contest)]=[-2,0]
for contest in range(286,293+1): 	
	data["irisbber"][str(contest)]=[-2,0] # rejoin	

## before 295
for contest in range(118,294+1): 	
	data["AAlchemist"][str(contest)]=[-2,0]
for contest in range(138,294+1): 	
	data["sijin"][str(contest)]=[-2,0]

## before 296
for contest in range(118,295+1): 	
	data["fwang"][str(contest)]=[-2,0]
	data["freya-6"][str(contest)]=[-2,0]
	data["ak-bot"][str(contest)]=[-2,0]
	data["terencewongcs"][str(contest)]=[-2,0]
	data["xiaojian9527"][str(contest)]=[-2,0]

## before 297
for contest in range(287,296+1): 	
	data["rookie0080"][str(contest)]=[-2,0] # rejoin	

## before 298
for contest in range(118,297+1): 	
	data["herzog_"][str(contest)]=[-2,0]
	data["luzixiaoui"][str(contest)]=[-2,0]
	data["zyx-37"][str(contest)]=[-2,0]
	data["mike1234421"][str(contest)]=[-2,0]
	data["LeaFZ96"][str(contest)]=[-2,0]
for contest in range(290,297+1): 	
	data["AxelTchaikovsky"][str(contest)]=[-2,0] # rejoin
for contest in range(279,297+1): 	
	data["hjx2016"][str(contest)]=[-2,0] # rejoin

## before 299
for contest in range(118,298+1): 	
	data["piangqsq"][str(contest)]=[-2,0]
	data["Peak_2250_MID_in_King-of-Glory"][str(contest)]=[-2,0]
	data["grisyt"][str(contest)]=[-2,0]
	data["wankew"][str(contest)]=[-2,0]
	data["maoshijie20"][str(contest)]=[-2,0]
	data["NZAMF"][str(contest)]=[-2,0]

## before 300
for contest in range(118,299+1): 	
	data["tsreaper"][str(contest)]=[-2,0]
	data["Yuhan-Lu"][str(contest)]=[-2,0]
	data["xiaoxiaobaozi"][str(contest)]=[-2,0]
for contest in range(284,299+1): 	
	data["QinhaoChang"][str(contest)]=[-2,0] # rejoin
for contest in range(286,299+1): 	
	data["CharlieZyl"][str(contest)]=[-2,0] # rejoin
for contest in range(282,299+1): 	
	data["jzcheng"][str(contest)]=[-2,0] # rejoin
for contest in range(299,299+1): 	
	data["bill04128682"][str(contest)]=[-2,0] # rejoin
for contest in range(287,299+1): 	
	data["ddoudle"][str(contest)]=[-2,0] # rejoin

## before 301
for contest in range(118,300+1): 	
	data["xuekedou"][str(contest)]=[-2,0]
	data["tonglizhou"][str(contest)]=[-2,0]
	data["luyangg"][str(contest)]=[-2,0]
	data["yangxm"][str(contest)]=[-2,0]
for contest in range(286,300+1): 	
	data["Terry95"][str(contest)]=[-2,0] # rejoin
for contest in range(247,300+1): 	
	data["ShangqiYang"][str(contest)]=[-2,0] # rejoin
for contest in range(286,300+1): 	
	data["BestQian"][str(contest)]=[-2,0] # rejoin

## before 302
for contest in range(118,301+1): 	
	data["jichuanz"][str(contest)]=[-2,0]
	data["fairyfxt"][str(contest)]=[-2,0]
	data["Junyu-Andy"][str(contest)]=[-2,0]

## before 303
for contest in range(118,302+1): 	
	data["user2001MS"][str(contest)]=[-2,0]
	data["kl649"][str(contest)]=[-2,0]
	data["ManuShi98"][str(contest)]=[-2,0]
for contest in range(236,302+1): 	
	data["blackspinner"][str(contest)]=[-2,0] # rejoin

## before 304
for contest in range(118,303+1): 	
	data["lixia201314"][str(contest)]=[-2,0]
for contest in range(257,303+1): 	
	data["wangyxwyx"][str(contest)]=[-2,0] # rejoin
for contest in range(271,303+1): 	
	data["LeeShengkai"][str(contest)]=[-2,0] # rejoin
for contest in range(279,303+1): 	
	data["ainoyume"][str(contest)]=[-2,0] # rejoin
for contest in range(296,303+1): 	
	data["ZeRoLJ42"][str(contest)]=[-2,0] # rejoin

## before 305
for contest in range(118,304+1): 	
	data["ch365"][str(contest)]=[-2,0]
	data["CarlosTian"][str(contest)]=[-2,0]
for contest in range(284,303+1): 	
	data["shiyaow"][str(contest)]=[-2,0] # rejoin
for contest in range(302,303+1): 	
	data["kingsleycode"][str(contest)]=[-2,0] # rejoin
for contest in range(279,303+1): 	
	data["sjyang_"][str(contest)]=[-2,0] # rejoin

## before 306
for contest in range(118,305+1): 	
	data["fuuuuujc"][str(contest)]=[-2,0]
	data["imsingee"][str(contest)]=[-2,0]
	data["Xiangcan"][str(contest)]=[-2,0]
	data["ChanWunsam"][str(contest)]=[-2,0]

## before 307
for contest in range(118,306+1): 	
	data["user5807Wf"][str(contest)]=[-2,0]

## before 308
for contest in range(118,307+1): 	
	data["Shirleyyu669"][str(contest)]=[-2,0]
	data["xymabinogi"][str(contest)]=[-2,0]
	data["zapkmsd"][str(contest)]=[-2,0]
	data["huiwang17"][str(contest)]=[-2,0]
	data["tsingyawn"][str(contest)]=[-2,0]
for contest in range(291,307+1): 	
	data["PeanutPro"][str(contest)]=[-2,0] # rejoin

## before 309
for contest in range(118,308+1): 	
	data["lukeiscoding"][str(contest)]=[-2,0]
	data["dj3013158"][str(contest)]=[-2,0]
	data["yx1215"][str(contest)]=[-2,0]
	data["testimony2014"][str(contest)]=[-2,0]
for contest in range(299,308+1): 	
	data["981377660LMT"][str(contest)]=[-2,0] # rejoin

## before 310
for contest in range(118,309+1): 	
	data["nyhneil"][str(contest)]=[-2,0]
	data["zjuturtle"][str(contest)]=[-2,0]
for contest in range(307,309+1): 	
	data["kingsleycode"][str(contest)]=[-2,0] # rejoin

## before 312
for contest in range(118,311+1): 	
	data["Mooophy"][str(contest)]=[-2,0]
	
## before 313	
for contest in range(118,312+1): 	
	data["bangbangwo"][str(contest)]=[-2,0]
	data["uilnauyis_DP"][str(contest)]=[-2,0]
	data["baibest1"][str(contest)]=[-2,0]
for contest in range(304,312+1): 	
	data["sugaruncle1996"][str(contest)]=[-2,0] # rejoin
for contest in range(288,312+1): 	
	data["deepli"][str(contest)]=[-2,0] # rejoin

data['baibest1']['313'] = [11920, 2]
data['bys031'] = data['baibest1']
data.pop('baibest1')

data['Xiangcan'] = data['tomoyoshk']
data.pop('tomoyoshk')

## before 314	
for contest in range(118,313+1): 	
	data["zitingzhu95"][str(contest)]=[-2,0]
	data["wo_pa_lang_fei"][str(contest)]=[-2,0]

## before 315	
for contest in range(306,314+1): 	
	data["carotwang"][str(contest)]=[-2,0] # rejoin
for contest in range(290,314+1): 	
	data["bl2621"][str(contest)]=[-2,0] # rejoin
for contest in range(188,314+1): 	
	data["alycia"][str(contest)]=[-2,0] # rejoin
for contest in range(235,314+1): 	
	data["zpzpzzp2020"][str(contest)]=[-2,0] # rejoin

## before 316	
for contest in range(118,315+1): 	
	data["jmyanxiang"][str(contest)]=[-2,0]

## before 317	
for contest in range(118,316+1): 	
	data["lei-feng-lfss"][str(contest)]=[-2,0]
	data["billhehe"][str(contest)]=[-2,0]
	data["clairehe10"][str(contest)]=[-2,0]
	data["qinzhe"][str(contest)]=[-2,0]
for contest in range(316,316+1): 	
	data["Kaiyu-Wang"][str(contest)]=[-2,0] # rejoin

## before 318	
for contest in range(118,317+1): 	
	data["cqfu728"][str(contest)]=[-2,0]
	data["ggbobo"][str(contest)]=[-2,0]
	data["shannonl"][str(contest)]=[-2,0]
	data["user2550l"][str(contest)]=[-2,0]
for contest in range(282,317+1): 	
	data["wfnuser"][str(contest)]=[-2,0] # rejoin	

## before 319	
for contest in range(316,318+1): 	
	data["LeeShengkai"][str(contest)]=[-2,0] # rejoin	
for contest in range(293,318+1): 	
	data["aChris"][str(contest)]=[-2,0] # rejoin	
for contest in range(248,318+1): 	
	data["lwh14710"][str(contest)]=[-2,0] # rejoin	
for contest in range(151,318+1): 	
	data["song30"][str(contest)]=[-2,0] # rejoin	
for contest in range(200,318+1): 	
	data["clu9"][str(contest)]=[-2,0] # rejoin
for contest in range(208,318+1): 	
	data["qingqi_lei"][str(contest)]=[-2,0] # rejoin

## before 320	
for contest in range(278,319+1): 	
	data["FreshBing"][str(contest)]=[-2,0] # rejoin
for contest in range(303,319+1): 	
	data["zyx-37"][str(contest)]=[-2,0] # rejoin
for contest in range(215,319+1): 	
	data["Charles000"][str(contest)]=[-2,0] # rejoin

## before 321	
for contest in range(118,320+1): 	
	data["ExRoc"][str(contest)]=[-2,0]

## before 323	
for contest in range(277,322+1): 	
	data["Biteyou"][str(contest)]=[-2,0] # rejoin

## before 324	
for contest in range(141,323+1): 	
	data["qianchanger"][str(contest)]=[-2,0] # rejoin

## before 325
for contest in range(118,324+1): 	
	data["PUXI"][str(contest)]=[-2,0]
	data["mmy666"][str(contest)]=[-2,0]
	data["HugeX"][str(contest)]=[-2,0]

## before 326
for contest in range(118,325+1): 	
	data["Sariabell"][str(contest)]=[-2,0]
	data["yaoyi92"][str(contest)]=[-2,0]
	data["dawnmagnet"][str(contest)]=[-2,0]
	data["JSTM2022"][str(contest)]=[-2,0]
	data["sampleaccountpage"][str(contest)]=[-2,0]
	data["PUXI"][str(contest)]=[-2,0]
for contest in range(317,325+1): 	
	data["kingsleycode"][str(contest)]=[-2,0] # rejoin
for contest in range(300,325+1): 	
	data["Oyyko"][str(contest)]=[-2,0] # rejoin	
for contest in range(324,325+1): 	
	data["hjx2016"][str(contest)]=[-2,0] # rejoin	

## before 327
for contest in range(118,326+1): 	
	data["pleasepickme"][str(contest)]=[-2,0]
	data["mike-meng"][str(contest)]=[-2,0]
	data["ytongxx"][str(contest)]=[-2,0]
for contest in range(325,326+1): 	
	data["Shirleyyu669"][str(contest)]=[-2,0] # rejoin	
for contest in range(320,326+1): 	
	data["alastian"][str(contest)]=[-2,0] # rejoin	
for contest in range(315,326+1): 	
	data["klutzCoder"][str(contest)]=[-2,0] # rejoin	

# before 330
for contest in range(118,329+1): 	
	data["shuohe"][str(contest)]=[-2,0]
	data["Kode4Fun"][str(contest)]=[-2,0]
	data["mikeac"][str(contest)]=[-2,0]
for contest in range(315,329+1): 	
	data["xy-li"][str(contest)]=[-2,0] # rejoin

# before 332
for contest in range(312,331+1): 	
	data["NaoJoeMiao"][str(contest)]=[-2,0] # rejoin
for contest in range(256,331+1): 	
	data["WeijieChen0_0"][str(contest)]=[-2,0] # rejoin     

# before 333
for contest in range(325,332+1): 	
	data["ggbobo"][str(contest)]=[-2,0] # rejoin

# before 335
for contest in range(118,334+1): 	
	data["potatoY"][str(contest)]=[-2,0]
for contest in range(317,334+1): 	
	data["testimony2014"][str(contest)]=[-2,0] # rejoin
for contest in range(269,334+1): 	
	data["jam64"][str(contest)]=[-2,0] # rejoin

# before 336
for contest in range(118,335+1): 	
	data["ming032217"][str(contest)]=[-2,0]

# before 337
for contest in range(297,336+1): 	
	data["ruizhewu"][str(contest)]=[-2,0] # rejoin

# before 338
for contest in range(118,337+1): 	
	data["lwy202898"][str(contest)]=[-2,0] # rejoin

# before 340
for contest in range(118,339+1): 	
	data["atom-w94l9"][str(contest)]=[-2,0] # rejoin

# before 341
for contest in range(297,340+1): 	
	data["SaveThePlanet"][str(contest)]=[-2,0] # rejoin
 
# before 342
for contest in range(118,341+1): 	
	data["wawawamei"][str(contest)]=[-2,0]
	data["sunsq"][str(contest)]=[-2,0]
	data["luckyboylxc"][str(contest)]=[-2,0]
for contest in range(341,341+1): 	
	data["jeemzz147"][str(contest)]=[-2,0] # rejoin
for contest in range(337,341+1): 	
	data["BestQian"][str(contest)]=[-2,0] # rejoin


# before 343
for contest in range(118,342+1): 	
	data["abawlau"][str(contest)]=[-2,0]
	data["tao_mi"][str(contest)]=[-2,0]
 
# before 344
for contest in range(336,343+1): 	
	data["hjx2016"][str(contest)]=[-2,0] # rejoin

# before 345
for contest in range(118,344+1): 	
	data["AulySun"][str(contest)]=[-2,0]

# before 346
for contest in range(343,345+1): 	
	data["user2001MS"][str(contest)]=[-2,0] # rejoin
 

# before 347
for contest in range(118,346+1): 	
	data["feibonaqixu"][str(contest)]=[-2,0]

# before 349
for contest in range(118,348+1): 	
    data["kaiteli14"][str(contest)]=[-2,0]
    data["XimiW"][str(contest)]=[-2,0]

# before 350
for contest in range(118,349+1): 	
    data["PEIZIJIAN001"][str(contest)]=[-2,0]
for contest in range(338,349+1): 	
	data["Oyyko"][str(contest)]=[-2,0] # rejoin
for contest in range(321,349+1): 	
	data["wangyxwyx"][str(contest)]=[-2,0] # rejoin

# before 351
for contest in range(118,350+1): 	
    data["sfburui"][str(contest)]=[-2,0]

# before 352
for contest in range(118,351+1): 	
    data["user1679lR"][str(contest)]=[-2,0]
for contest in range(314,351+1): 	
	data["zeningc"][str(contest)]=[-2,0] # rejoin	

# before 353
for contest in range(118,352+1): 	
    data["OneMore14"][str(contest)]=[-2,0]
    data["btcmoon"][str(contest)]=[-2,0]
    
# before 355
for contest in range(118,354+1): 	
    data["ivanc-e"][str(contest)]=[-2,0]
    data["Johnsonxiong"][str(contest)]=[-2,0]	
    data["LuhanwNEU"][str(contest)]=[-2,0]	
for contest in range(354,354+1): 	
    data["bttsv"][str(contest)]=[-2,0]    # rejoin	

# before 356
for contest in range(118,355+1): 	
    data["pang-zi-ai-chui-niu"][str(contest)]=[-2,0]

# before 357
for contest in range(118,356+1): 	
    data["bugmaker2"][str(contest)]=[-2,0]
for contest in range(354,356+1): 	
    data["deepli"][str(contest)]=[-2,0]    # rejoin	
for contest in range(351,356+1): 	
    data["uilnauyis_DP"][str(contest)]=[-2,0]    # rejoin	    

# before 358
for contest in range(118,357+1): 	
    data["ZJU_Rookie"][str(contest)]=[-2,0]
    data["cy171"][str(contest)]=[-2,0]

# before 359
for contest in range(118,358+1): 	
    data["minyilin0107"][str(contest)]=[-2,0]

# before 360
for contest in range(359,359+1): 	
    data["WRWRW"][str(contest)]=[-2,0]

data["pandaforever"] = data["lympanda"]
data["nafnil"] = data["freya-6"]
for contest in range(118,358+1): 	
	data["pandaforever"][str(contest)] = data["lympanda"][str(contest)]
for contest in range(336,358+1): 	        
    data["nafnil"][str(contest)] = [-2,0]
data.pop('lympanda')
data.pop('freya-6')
 

# before 361
for contest in range(118,360+1): 	
    data["maggie_ruimin_zhao"][str(contest)]=[-2,0]
    data["BettyLiang"][str(contest)]=[-2,0]
for contest in range(339,360+1): 	
    data["user5807Wf"][str(contest)]=[-2,0]    # rejoin	       
for contest in range(351,360+1): 	
    data["billhehe"][str(contest)]=[-2,0]    # rejoin	   

# before 362
for contest in range(118,361+1): 	
    data["a397704290"][str(contest)]=[-2,0]
    data["haz027"][str(contest)]=[-2,0]
    data["yuuinlc"][str(contest)]=[-2,0]
    data["gavinangelo"][str(contest)]=[-2,0]

data["haz027"]["362"]=[17723,1]

# before 363
for contest in range(334,362+1): 	
    data["ManuShi98"][str(contest)]=[-2,0]    # rejoin	   
for contest in range(351,362+1): 	
    data["Oyyko"][str(contest)]=[-2,0]    # rejoin	 

# before 364
for contest in range(350,363+1): 	
    data["oaixuroab"][str(contest)]=[-2,0]    # rejoin	  

# before 365
for contest in range(322,364+1): 	
    data["mike1234421"][str(contest)]=[-2,0]    # rejoin	  

# before 366
for contest in range(324,365+1): 	
    data["oli_mbp"][str(contest)]=[-2,0]    # rejoin	  
    
# before 367
for contest in range(365,366+1): 	
    data["oli_mbp"][str(contest)]=[-2,0]    # rejoin	 

# before 369
for contest in range(320,368+1): 	
    data["zpzpzzp2020"][str(contest)]=[-2,0]    # rejoin	 
for contest in range(362,368+1): 	
    data["zyx-37"][str(contest)]=[-2,0]    # rejoin	 
for contest in range(350,368+1): 	    
    data["zjbztianya"][str(contest)]=[-2,0]    # rejoin	 
for contest in range(118,368+1): 	
    data["Meerka_"][str(contest)]=[-2,0]    

# before 370
for contest in range(234,369+1): 	
    data["wxhelloworld"][str(contest)]=[-2,0]    # rejoin	 

# before 371
for contest in range(335,370+1): 	
    data["Hogwartsss"][str(contest)]=[-2,0]    # rejoin	

# before 372
for contest in range(118,371+1): 	
    data["aniurm35"][str(contest)]=[-2,0] 
    data["wyjsdpku"][str(contest)]=[-2,0] 
for contest in range(320,371+1):     
    data["kuan525"][str(contest)]=[-2,0]    # rejoin	

# before 373
for contest in range(118,372+1): 	
    data["randytanpty"][str(contest)]=[-2,0] 
for contest in range(360,372+1):     
    data["jam64"][str(contest)]=[-2,0]    # rejoin	

# before 375
for contest in range(352,374+1): 	
    data["jeemzz147"][str(contest)]=[-2,0] 	# rejoin	

# before 378
for contest in range(118,377+1): 	
    data["qiye_tan"][str(contest)]=[-2,0] 

# before 379
for contest in range(286,378+1): 	
    data["SDE2018_Carson_Yingying"][str(contest)]=[-2,0] 	# rejoin	
 
# before 380
for contest in range(319,379+1): 	
    data["zk299"][str(contest)]=[-2,0] 	# rejoin	

# before 381
for contest in range(118,380+1): 	
    data["zhastdoit"][str(contest)]=[-2,0] 


# before 382
for contest in range(319,381+1): 	
    data["dickbomb"][str(contest)]=[-2,0] 	# rejoin	
for contest in range(371,381+1): 	
    data["mike1234421"][str(contest)]=[-2,0] 	# rejoin		
for contest in range(338,381+1): 	
    data["WKelvinson"][str(contest)]=[-2,0] 	# rejoin		
for contest in range(276,381+1): 	
    data["whtttth"][str(contest)]=[-2,0] 	# rejoin	
for contest in range(118,381+1): 	
    data["algorithm_man"][str(contest)]=[-2,0] 

# before 383
for contest in range(118,382+1): 	
    data["hxu10"][str(contest)]=[-2,0] 
for contest in range(364,382+1): 	
    data["feibonaqixu"][str(contest)]=[-2,0] 	# rejoin	
for contest in range(347,382+1): 	
    data["SaveThePlanet"][str(contest)]=[-2,0] 	# rejoin	
data["cuiaoxiang"]["383"]=[1,4]

# before 385
for contest in range(334,384+1): 	
    data["WR8b4gv7"][str(contest)]=[-2,0] 	# rejoin	

# before 388
for contest in range(374,387+1): 	
    data["Oyyko"][str(contest)]=[-2,0] 	# rejoin	

# before 389
for contest in range(375,388+1): 	
    data["btcmoon"][str(contest)]=[-2,0] 	# rejoin	
for contest in range(299,388+1): 	
    data["ChairmanMao"][str(contest)]=[-2,0] 	# rejoin	    
for contest in range(263,388+1): 	
    data["zhouxiongjia"][str(contest)]=[-2,0] 	# rejoin
for contest in range(118,388+1): 	
    data["azhang12"][str(contest)]=[-2,0] 

# before 391
for contest in range(379,390+1): 	
    data["Yao_Yin"][str(contest)]=[-2,0] 	# rejoin	
for contest in range(338,390+1): 	
    data["sampleaccountpage"][str(contest)]=[-2,0] 	# rejoin	    

# before 392
for contest in range(118,391+1): 	
    data["isKai"][str(contest)]=[-2,0] 	# rejoin	

# before 393
for contest in range(257,392+1): 	
    data["jmzhang18"][str(contest)]=[-2,0] 	# rejoin

# before 395
for contest in range(375,394+1): 	
    data["QinhaoChang"][str(contest)]=[-2,0] 	# rejoin

# before 397
for contest in range(396,396+1): 	
    data["jmzhang18"][str(contest)]=[-2,0] 	# rejoin
for contest in range(118,396+1): 	
    data["farmerswrap"][str(contest)]=[-2,0] 
for contest in range(394,396+1): 	
    data["cy171"][str(contest)]=[-2,0] 	# rejoin


# before 398
for contest in range(392,397+1): 	
    data["ruizhewu"][str(contest)]=[-2,0] 	# rejoin
for contest in range(333,397+1): 	
    data["ddoudle"][str(contest)]=[-2,0]   # rejoin
for contest in range(394,397+1): 	
    data["xy-li"][str(contest)]=[-2,0] 	# rejoin
for contest in range(118,397+1): 	
    data["Nelson84"][str(contest)]=[-2,0]     

# before 401
for contest in range(118,400+1): 	
    data["kitther"][str(contest)]=[-2,0]

# before 402
for contest in range(118,401+1): 	
    data["HelloKitty_CA"][str(contest)]=[-2,0]
    data["Marvelousp4"][str(contest)]=[-2,0]

# before 403
for contest in range(392,402+1): 	
    data["aniurm35"][str(contest)]=[-2,0]
for contest in range(399,402+1): 	
    data["wangyxwyx"][str(contest)]=[-2,0]
for contest in range(400,402+1): 	
    data["WRWRW"][str(contest)]=[-2,0]

# before 404
for contest in range(118,403+1): 	
    data["frankmkmk1"][str(contest)]=[-2,0]
data["HelloKitty_CA"][str(contest)]=[14123,1]    

# before 407
for contest in range(399,406+1): 	
    data["LeetCoding_Pro"][str(contest)]=[-2,0] # rejoin
for contest in range(406,406+1): 	
    data["lxhgww"][str(contest)]=[-2,0] # rejoin
for contest in range(118,406+1): 	
    data["azhang12"][str(contest)]=[-2,0] # rejoin       

# before 410
for contest in range(118,409+1): 	
    data["Q2PPSElacY"][str(contest)]=[-2,0]


# before 412
for contest in range(118,411+1): 	
    data["JackSmith0710"][str(contest)]=[-2,0]

# before 413
for contest in range(118,412+1): 	
    data["Huicccc"][str(contest)]=[-2,0]
for contest in range(411,412+1): 	
    data["LeetCoding_Pro"][str(contest)]=[-2,0] # rejoin       

# before 414
for contest in range(403,413+1): 	
    data["zyx-37"][str(contest)]=[-2,0]

# before 415
for contest in range(405,414+1): 	
    data["Oyyko"][str(contest)]=[-2,0]

# before 417
for contest in range(118,416+1): 	
    data["zkaic"][str(contest)]=[-2,0]
for contest in range(118,416+1): 	
    data["fantasy1979"][str(contest)]=[-2,0]    

# before 419
data['furuyarei'] = data['zerotrac2']
data['ceaxyz002'] = data['ceaxyz']
data.pop('ceaxyz')
data['Zardinality'] = data['Time-limit-exceed']
data.pop('Time-limit-exceed')

# before 420
data['OneSwordWestWindCome'] = data['Oyyko']
data.pop('Oyyko')

# before 421
data['wxxlouisa'] = data['curiosity-10']
data.pop('curiosity-10')
for contest in range(118,416+1): 	
    data["user7754K"][str(contest)]=[-2,0]    
    data["PhoenixAltria"][str(contest)]=[-2,0]    
    data["larissatanqian"][str(contest)]=[-2,0]   

# before 422
for contest in range(118,421+1): 	
    data["lawrencewxy"][str(contest)]=[-2,0]    
    data["liyangzi6p626"][str(contest)]=[-2,0]    


# before 423
for contest in range(118,422+1): 	
    data["lily_shen"][str(contest)]=[-2,0]    

# before 425
for contest in range(118,424+1): 	
    data["nK7WNyyDON"][str(contest)]=[-2,0]               
  
# before 428
for contest in range(118,427+1): 	
    data["chao24"][str(contest)]=[-2,0]        

# before 429
for contest in range(397,427+1): 	
    data["tjwyztjwyz"][str(contest)]=[-2,0]   

# before 431
for contest in range(321,430+1): 	
    data["sugaruncle1996"][str(contest)]=[-2,0]
for contest in range(338,430+1): 	
    data["htkzmo"][str(contest)]=[-2,0]
for contest in range(118,430+1): 	
    data["kaijie_zhang"][str(contest)]=[-2,0]    

# before 432
for contest in range(133,431+1): 	
    data["Golden_Fish"][str(contest)]=[-2,0]    

# before 435
for contest in range(118,434+1): 	
    data["gauss789"][str(contest)]=[-2,0]      
for contest in range(411,434+1): 	
    data["Tyrande"][str(contest)]=[-2,0]       


# before 437
for contest in range(430,436+1): 	
    data["cy171"][str(contest)]=[-2,0]      

# before 439
for contest in range(383,438+1): 	
    data["jeemzz147"][str(contest)]=[-2,0]      
for contest in range(425,438+1): 	
    data["xy-li"][str(contest)]=[-2,0]          

# before 440
for contest in range(118,439+1): 	
    data["BingX"][str(contest)]=[-2,0]     
for contest in range(432,439+1): 	
    data["hxu10"][str(contest)]=[-2,0]         


# before 441
for contest in range(118,440+1): 	
    data["mamahhh"][str(contest)]=[-2,0]     

# before 446
for contest in range(118,445+1): 	
    data["zfle_tvlx"][str(contest)]=[-2,0]     

# before 449
for contest in range(118,448+1): 	
    data["hf_fl_09"][str(contest)]=[-2,0]   

# before 451
for contest in range(118,450+1): 	
    data["yiwenli98623"][str(contest)]=[-2,0]  
for contest in range(296,450+1): 	
    data["LeetCoding_Pro"][str(contest)]=[-2,0]      

# before 453
for contest in range(436,452+1): 	
    data["yiwenli98623"][str(contest)]=[-2,0]  

# before 455
for contest in range(436,454+1): 	
    data["liulaoye135"][str(contest)]=[-2,0]  

# before 456
# data["everthis"] = data["wwwap"]
# data.pop("wwwap")

# before 458
# for contest in range(368,457+1): 	
#     data["oaixuroab"][str(contest)]=[-2,0]  

#before 466
for contest in range(118,465+1): 	
    data["susansun1110"][str(contest)]=[-2,0]  

#before 467  
data["jason_wong11"] = data["jason_wong1"]
data.pop("jason_wong1")

#before 469
for contest in range(118,468+1): 	
    data["ligjerry007"][str(contest)]=[-2,0]  

#before 470
for contest in range(118,469+1): 	
    data["zj4499"][str(contest)]=[-2,0]  

#before 472
for contest in range(456,471+1): 	
    data["mamahhh"][str(contest)]=[-2,0]  
for contest in range(118,471+1): 	
    data["PennVan"][str(contest)]=[-2,0]  

#before 475
for contest in range(118,474+1): 	
	data["0I3qVhozIv"][str(contest)]=[-2,0]  

#before 481
for contest in range(118,480+1): 	
	data["applebeeble"][str(contest)]=[-2,0]  
for contest in range(332,480+1): 	
	data["kingsleycode"][str(contest)]=[-2,0] 
data["applebeeble"]["481"]=[-1,0]

#before 482
for contest in range(441,481+1): 	
	data["uilnauyis_DP"][str(contest)]=[-2,0]  

#before 483
for contest in range(118,482+1): 	
     data["Travolta"][str(contest)]=[-2,0]
     data["iamsnoopy"][str(contest)]=[-2,0]  

#before 485
for contest in range(322,484+1): 	
     data["yiyue15"][str(contest)]=[-2,0]

#before 486
for contest in range(430,485+1): 	
     data["zhouxiongjia"][str(contest)]=[-2,0]

#before 488
for contest in range(118,487+1): 	
     data["Lucipher"][str(contest)]=[-2,0]

#before 489
for contest in range(469,487+1): 	
     data["sssssummer"][str(contest)]=[-2,0]
for contest in range(468,487+1): 	     
     data["BingX"][str(contest)]=[-2,0]

#before 496
for contest in range(411,495+1): 	
     data["ChairmanMao"][str(contest)]=[-2,0]

#before 497
for contest in range(441,496+1): 	
     data["OneSwordWestWindCome"][str(contest)]=[-2,0]     

#before 498
for contest in range(461,497+1): 	
     data["liulaoye135"][str(contest)]=[-2,0]     
for contest in range(420,497+1): 	
     data["jmzhang18"][str(contest)]=[-2,0]     

#before 500
for contest in range(456,499+1): 	
     data["LeetCoding_Pro"][str(contest)]=[-2,0]     

#before 502
for contest in range(118,501+1): 	
     data["math666999"][str(contest)]=[-2,0]  

#before 504
for contest in range(373,503+1): 	
     data["BestQian"][str(contest)]=[-2,0]     

#before 505
for contest in range(373,504+1): 	
     data["G_lory"][str(contest)]=[-2,0]     
'''
     
# data["xymabinogi"] = data["mazzy_star"]
# data.pop("mazzy_star")

# data["lruwxyms"] = data["deepli"]
# data.pop("deepli")

# data["94l9Ruf6FK"] = data["Shirleyyu669"]
# data.pop("Shirleyyu669")

# print(data["SuperEdi"])

# data["ceaxyz0002"]['454'] = [1970, 3] 

# print(data["googlehsiehhh"])

json_str = json.dumps(data)

with open('data.json', 'w') as f:
    json.dump(json_str, f)
    
########################

contests = {}
contests["118"] = 3587
contests["119"] = 3847
contests["120"] = 3876
contests["121"] = 3924
contests["122"] = 3482
contests["123"] = 3468
contests["124"] = 4174
contests["125"] = 4288
contests["126"] = 4564
contests["127"] = 4071
contests["128"] = 5164
contests["129"] = 4456
contests["130"] = 5226
contests["131"] = 4894
contests["132"] = 4765
contests["133"] = 3863
contests["134"] = 4136
contests["135"] = 3634
contests["136"] = 4109
contests["137"] = 4091
contests["138"] = 4143
contests["139"] = 3985
contests["140"] = 4046
contests["141"] = 4126
contests["142"] = 4504
contests["143"] = 4271
contests["144"] = 4358
contests["145"] = 4931
contests["146"] = 5074
contests["147"] = 4906
contests["148"] = 5319
contests["149"] = 5091
contests["150"] = 5338
contests["151"] = 5261
contests["152"] = 5331
contests["153"] = 6212
contests["154"] = 6062
contests["155"] = 6585
contests["156"] = 6764
contests["157"] = 6650
contests["158"] = 6640
contests["159"] = 6626
contests["160"] = 6126
contests["161"] = 6255
contests["162"] = 5997
contests["163"] = 5873
contests["164"] = 5907
contests["165"] = 5495
contests["166"] = 5585
contests["167"] = 5453
contests["168"] = 5525
contests["169"] = 5932
contests["170"] = 6833
contests["171"] = 7189
contests["172"] = 6604
contests["173"] = 6103
contests["174"] = 6997
contests["175"] = 7826
contests["176"] = 8105
contests["177"] = 9091
contests["178"] = 9210
contests["179"] = 9847
contests["180"] = 10047
contests["181"] = 10930
contests["182"] = 11694
contests["183"] = 12539
contests["184"] = 13661
contests["185"] = 14207
contests["186"] = 11684
contests["187"] = 12350
contests["188"] = 12714
contests["189"] = 13036
contests["190"] = 11873
contests["191"] = 13276
contests["192"] = 13805
contests["193"] = 13794
contests["194"] = 13808
contests["195"] = 11467
contests["196"] = 14301
contests["197"] = 13983
contests["198"] = 15151
contests["199"] = 14309
contests["200"] = 15382
contests["201"] = 15616
contests["202"] = 14373	
contests["203"] = 15080	
contests["204"] = 13949	
contests["205"] = 13171
contests["206"] = 13291
contests["207"] = 12923
contests["208"] = 11498
contests["209"] = 12138
contests["210"] = 11792
contests["211"] = 11960
contests["212"] = 10984
contests["213"] = 10630
contests["214"] = 9769
contests["215"] = 9683
contests["216"] = 9573
contests["217"] = 9462
contests["218"] = 9827
contests["219"] = 9290
contests["220"] = 9606
contests["221"] = 8838
contests["222"] = 9692
contests["223"] = 10671
contests["224"] = 11023
contests["225"] = 11282
contests["226"] = 11433
contests["227"] = 11076
contests["228"] = 9869
contests["229"] = 11173
contests["230"] = 11654
contests["231"] = 12900
contests["232"] = 12541
contests["233"] = 12037
contests["234"] = 12421
contests["235"] = 11443
contests["236"] = 12115
contests["237"] = 11446
contests["238"] = 11635
contests["239"] = 10870
contests["240"] = 11576
contests["241"] = 11572
contests["242"] = 12400
contests["243"] = 12835
contests["244"] = 14467
contests["245"] = 12724
contests["246"] = 13703
contests["247"] = 12636
contests["248"] = 13720
contests["249"] = 12832
contests["250"] = 13694
contests["251"] = 13663
contests["252"] = 14252
contests["253"] = 13587
contests["254"] = 13755
contests["255"] = 11837
contests["256"] = 12936
contests["257"] = 12540
contests["258"] = 12179
contests["259"] = 11277
contests["260"] = 11274
contests["261"] = 11751
contests["262"] = 13130
contests["263"] = 11795
contests["264"] = 12700
contests["265"] = 11093
contests["266"] = 11909
contests["267"] = 11024
contests["268"] = 11794
contests["269"] = 10907
contests["270"] = 12931
contests["271"] = 12806
contests["272"] = 15427
contests["273"] = 12203
contests["274"] = 14086
# starting from 2022, we only consider the participants who at least solved one problem
contests["275"] = 10257
contests["276"] = 12418  
contests["277"] = 12867
contests["278"] = 13683
contests["279"] = 12224
contests["280"] = 14527
contests["281"] = 14482
contests["282"] = 16344
contests["283"] = 14880
contests["284"] = 9747
contests["285"] = 12877
contests["286"] = 15202
contests["287"] = 13845
contests["288"] = 13161
contests["289"] = 13597
contests["290"] = 12966
contests["291"] = 12642
contests["292"] = 12319
contests["293"] = 14220
contests["294"] = 16374
contests["295"] = 14613
contests["296"] = 15958	
contests["297"] = 14922
contests["298"] = 15587
contests["299"] = 16193
contests["300"] = 15892
contests["301"] = 14834
contests["302"] = 17062
contests["303"] = 18029
contests["304"] = 17587
contests["305"] = 17707
contests["306"] = 15361
contests["307"] = 13211
contests["308"] = 14979
contests["309"] = 17152
contests["310"] = 16149
contests["311"] = 18971
contests["312"] = 17245
contests["313"] = 16724
contests["314"] = 14499
contests["315"] = 17284
contests["316"] = 14824
contests["317"] = 15776
contests["318"] = 15723
contests["319"] = 15149
contests["320"] = 13908
contests["321"] = 12958
contests["322"] = 13425
contests["323"] = 11415
contests["324"] = 10945
contests["325"] = 9378
contests["326"] = 10542
contests["327"] = 15273
contests["328"] = 14869
contests["329"] = 13350
contests["330"] = 13985
contests["331"] = 14588
contests["332"] = 15787
contests["333"] = 13996
contests["334"] = 15625
contests["335"] = 14905
contests["336"] = 12027
contests["337"] = 16732
contests["338"] = 12374
contests["339"] = 13855
contests["340"] = 12835
contests["341"] = 14962
contests["342"] = 14360
contests["343"] = 9178
contests["344"] = 13017
contests["345"] = 12662
contests["346"] = 14996
contests["347"] = 16209
contests["348"] = 16352
contests["349"] = 18053
contests["350"] = 17043
contests["351"] = 14264
contests["352"] = 14077
contests["353"] = 17838
contests["354"] = 18156
contests["355"] = 17299
contests["356"] = 19667
contests["357"] = 19963
contests["358"] = 17746
contests["359"] = 20587
contests["360"] = 19239
contests["361"] = 18795
contests["362"] = 19645
contests["363"] = 18584
contests["364"] = 17085
contests["365"] = 15565
contests["366"] = 19304
contests["367"] = 18055
contests["368"] = 15939
contests["369"] = 13181
contests["370"] = 15860
contests["371"] = 12838
contests["372"] = 12490
contests["373"] = 11594
contests["374"] = 14548
contests["375"] = 14736
contests["376"] = 15677
contests["377"] = 15588
contests["378"] = 13838
contests["379"] = 16252
contests["380"] = 16654
contests["381"] = 15708
contests["382"] = 17542
contests["383"] = 18997
contests["384"] = 16971
contests["385"] = 17903
contests["386"] = 19030
contests["387"] = 21421
contests["388"] = 23388
contests["389"] = 24111
contests["390"] = 19911
contests["391"] = 23700
contests["392"] = 21830
contests["393"] = 20741
contests["394"] = 21060
contests["395"] = 19687
contests["396"] = 18898
contests["397"] = 21694
contests["398"] = 23259
contests["399"] = 24368
contests["400"] = 25370
contests["401"] = 25766
contests["402"] = 27394
contests["403"] = 26953
contests["404"] = 17199
contests["405"] = 2782
contests["406"] = 2735
contests["407"] = 2679
contests["408"] = 25957  #2764
contests["409"] = 22060  #2628
contests["410"] = 24972  #2473
contests["411"] = 21421  
contests["412"] = 24510
contests["413"] = 24377
contests["414"] = 24034
contests["415"] = 24666
contests["416"] = 23747
contests["417"] = 21627
contests["418"] = 19321
contests["419"] = 15403
contests["420"] = 20477
contests["421"] = 12957
contests["422"] = 17513
contests["423"] = 17178
contests["424"] = 14650
contests["425"] = 14524
contests["426"] = 15484
contests["427"] = 14920
contests["428"] = 15691
contests["429"] = 14530
contests["430"] = 14635
contests["431"] = 13029
contests["432"] = 16711
contests["433"] = 17758
contests["434"] = 19472
contests["435"] = 18874
contests["436"] = 16845
contests["437"] = 20207
contests["438"] = 22006
contests["439"] = 17902
contests["440"] = 19407
contests["441"] = 15442
contests["442"] = 22647
contests["443"] = 17935
contests["444"] = 16595
contests["445"] = 19206
contests["446"] = 17934
contests["447"] = 10266
contests["448"] = 14219
contests["449"] = 14672
contests["450"] = 17605
contests["451"] = 16115
contests["452"] = 14284
contests["453"] = 12192
contests["454"] = 16215
contests["455"] = 17592
contests["456"] = 15173
contests["457"] = 16805
contests["458"] = 19645
contests["459"] = 21250
contests["460"] = 20150
contests["461"] = 20564
contests["462"] = 20652
contests["463"] = 13883
contests["464"] = 21614
contests["465"] = 19798
contests["466"] = 18932
contests["467"] = 21275
contests["468"] = 23543
contests["469"] = 19004
contests["470"] = 19419
contests["471"] = 22212
contests["472"] = 19001
contests["473"] = 20005
contests["474"] = 20435
contests["475"] = 17624
contests["476"] = 19102
contests["477"] = 17585
contests["478"] = 15548
contests["479"] = 15116
contests["480"] = 19612
contests["481"] = 21098
contests["482"] = 18559
contests["483"] = 14212
contests["484"] = 22287
contests["485"] = 22028
contests["486"] = 25852
contests["487"] = 27046
contests["488"] = 29306
contests["489"] = 28328
contests["490"] = 27932
contests["491"] = 29041
contests["492"] = 29209
contests["493"] = 30239
contests["494"] = 27056
contests["495"] = 27725
contests["496"] = 23562
contests["497"] = 24943
contests["498"] = 21817
contests["499"] = 18965
contests["500"] = 19120
contests["501"] = 19797
contests["502"] = 22456
contests["503"] = 22105
contests["504"] = 23374
contests["505"] = 24305
contests["506"] = 25297
contests["507"] = 24066
contests["508"] = 23632
contests["509"] = 25596
contests["510"] = 25354
contests["511"] = 25159
contests["512"] = 28368
contests["513"] = 27525
contests["514"] = 30221
contests["515"] = 29541
contests["516"] = 29633
contests["517"] = 25000
contests["518"] = 26478
contests["519"] = 23339
contests["520"] = 25346
contests["521"] = 24911
contests["522"] = 25707
contests["523"] = 24912
contests["524"] = 19752
contests["525"] = 22099
contests["526"] = 20587
contests["527"] = 12969
contests["528"] = 17349
contests["529"] = 19035
contests["530"] = 19492
contests["531"] = 21093
contests["532"] = 22652
contests["533"] = 20611

json_str = json.dumps(contests)

with open('contests.json', 'w') as f:
    json.dump(json_str, f)
    

