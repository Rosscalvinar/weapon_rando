import random
import pandas as pd
from datetime import datetime
from pathlib import Path
from sys import exit as Exit


input_csv_file = 'EquipParamWeapon.csv'
path = Path("EquipParamWeapon.csv")

if not(path.exists()):
    print("FILE NOT FOUND")
    Exit()

file = pd.read_csv(input_csv_file)

print("ENTER SEED OR 0 FOR NEW SEED:")
seed_in = input()
if(seed_in == "0"):
    time = datetime.now()
    seed = time.microsecond
else:
    seed = int(seed_in)
print("SEED: ", end='')
print(seed)
random.seed(seed)

print("DISABLE WEAPON REQUIREMENTS? (Y/N)")
req_in = input()
dis_reqs = 0
if(req_in in ["Y","y","1"]):
    dis_reqs = 1

print("DISABLE WEAPON WIGHT? (Y/N)")
req_in = input()
dis_wegt = 0
if(req_in in ["Y","y","1"]):
    dis_wegt = 1

print("RANDOMIZING:")

oldId = 0

for i in list(range(109, 1607)) + [1613] + list(range(1652, 1781)) + list(range(1797, 1831)):

    newId = file.loc[i, 'iconId']

    weight = 0
    stam_cons = 0
    base_stam = 0
    stability = 0

    base_phys = 0
    base_mag = 0
    base_fire = 0
    base_thun = 0
    base_dark = 0

    guard_phys = 0
    guard_mag = 0
    guard_fire = 0
    guard_thun = 0
    guard_dark = 0

    scale_str = 0
    scale_dex = 0
    scale_fth = 0
    scale_int = 0

    req_str = 0
    req_dex = 0
    req_fth = 0
    req_int = 0

    guard_poison = 0
    guard_toxic = 0
    guard_bleed = 0
    guard_curse = 0


    #Write signed short to stamina damage
    base_stam = random.randint(30,90)
    file.loc[i, 'atkBaseStamina'] = base_stam

    #Write signed short to stability
    stability = random.randint(10,55)
    file.loc[i, 'guardBaseRepel'] = stability

    #make all weapons buffable
    file.loc[i, 'isEnhance'] = 1
    file.loc[i, 'enableGuard'] = 1
    #let raw weapons have scaling
    file.loc[i, 'reinforceTypeId'] = 0
    #remove all paired weapon attacks
    file.loc[i, 'isDualBlade'] = 0


    ##########################################################################

    

    remaining_damage = 240

    #Write signed short to elemental attacks
    if(random.randint(0,3) == 0 and remaining_damage > 30):
        base_temp = random.randint(30,min(120,remaining_damage))
        remaining_damage -= base_temp
    else:
        base_temp = 0

    mag_type = ['atkBaseMagic','atkBaseFire','atkBaseThunder','atkBaseDark']
    roll = random.randint(0,3)
    file.loc[i, mag_type[roll]] = base_temp
    del mag_type[roll]

    #Write signed short to phys attack
    base_phys = random.randint(25,min(205,remaining_damage))
    if (base_phys < 40):
        base_phys = 0
    remaining_damage -= base_phys
    file.loc[i, 'atkBasePhysics'] = base_phys


    if(random.randint(0,2) == 1 and remaining_damage > 30):
        base_temp = random.randint(30,min(120,remaining_damage))
        remaining_damage -= base_temp
    else:
        base_temp = 0
    roll = random.randint(0,2)
    file.loc[i, mag_type[roll]] = base_temp
    del mag_type[roll]

    if(random.randint(0,1) == 0 and remaining_damage > 30):
        base_temp = random.randint(30,min(120,remaining_damage))
        remaining_damage -= base_temp
    else:
        base_temp = 0
    roll = random.randint(0,1)
    file.loc[i, mag_type[roll]] = base_temp
    del mag_type[roll]

    if(random.randint(0,3) == 3 and remaining_damage > 30):
        base_temp = random.randint(30,min(120,remaining_damage))
        remaining_damage -= base_temp
    else:
        base_temp = 0
    file.loc[i, mag_type[0]] = base_temp


    base_mag = file.loc[i, 'atkBaseMagic']
    base_fire = file.loc[i, 'atkBaseFire']
    base_thun = file.loc[i, 'atkBaseThunder']
    base_dark = file.loc[i, 'atkBaseDark']

    if(remaining_damage == 240):
        file.loc[i, 'atkBasePhysics'] = 20

    #Write float to phys block
    poise_dam = random.randint(10,35)
    file.loc[i, 'saWeaponDamage'] = poise_dam

    #Bonus Damages
    damage_bonus_roll = random.randint(0,19)
    if(damage_bonus_roll == 0):
        file.loc[i, 'weakA_DamageRate'] = 1.200
    elif(damage_bonus_roll == 1):
        file.loc[i, 'weakB_DamageRate'] = 1.200
    elif(damage_bonus_roll == 2):
        file.loc[i, 'weakC_DamageRate'] = 1.200
    elif(damage_bonus_roll == 3):
        file.loc[i, 'weakD_DamageRate'] = 1.200

    ##########################################################################

    #Write float to phys block
    guard_phys = random.randint(25,85)
    guard_phys = float(guard_phys)
    file.loc[i, 'physGuardCutRate'] = guard_phys

    #Write float to mag block
    guard_mag = random.randint(15,65)
    guard_mag = float(guard_mag)
    file.loc[i, 'magGuardCutRate'] = guard_mag

    #Write float to fire block
    guard_fire = random.randint(15,65)
    guard_fire = float(guard_fire)
    file.loc[i, 'fireGuardCutRate'] = guard_fire

    #Write float to thunder block
    guard_thun = random.randint(15,65)
    guard_thun = float(guard_thun)
    file.loc[i, 'thunGuardCutRate'] = guard_thun

    #Write float to dark block
    guard_dark = random.randint(15,65)
    guard_dark = float(guard_dark)
    file.loc[i, 'darkGuardCutRate'] = guard_dark

    #Write to stability
    stam_def = random.randint(15,55)
    file.loc[i, 'staminaGuardDef'] = stam_def

    #Write to guardlevel
    guard_lvl = random.randint(1,3)
    file.loc[i, 'guardLevel'] = guard_lvl

    #Write to attack guard bounce
    guard_attk = random.randint(22,80)
    file.loc[i, 'attackBaseRepel'] = guard_attk

    ##########################################################################

    #Write float to str scaling
    scale_str = random.randint(5,120)
    scale_str = float(scale_str)
    file.loc[i, 'correctStrength'] = scale_str
    
    #Write U8 int to str req
    req_str = int((scale_str/100)*(base_phys/8))
    file.loc[i, 'properStrength'] = req_str

    #Write float to dex scaling
    if(random.randint(0,9) == 5):
        scale_dex = 0
    else:
        scale_dex = random.randint(5,120)
    scale_dex = float(scale_dex)
    file.loc[i, 'correctAgility'] = scale_dex
    
    #Write U8 int to dex req
    req_dex = int((scale_dex/100)*(base_phys/8))
    file.loc[i, 'properAgility'] = req_dex

    #Write float to int scaling
    if(base_mag > 0):
        scale_int = random.randint(5,120)
    elif(base_fire > 0 or base_dark > 0):
        scale_int = random.randint(5,120)
    else:
        scale_int = 0
    scale_int = float(scale_int)
    file.loc[i, 'corretMagic'] = scale_int
    
    #Write U8 int to int req
    req_int = max(int(base_mag/5), int(base_fire/6), int(base_dark/6))
    file.loc[i, 'properMagic'] = req_int

    #Write float to fth scaling
    if(base_thun > 0):
        scale_fth = random.randint(5,120)
    elif(base_fire > 0 or base_dark > 0):
        scale_fth = random.randint(5,120)
    else:
        scale_fth = 0
    scale_fth = float(scale_fth)
    file.loc[i, 'corretFaith'] = scale_fth
    
    #Write U8 int to fth req
    req_fth = max(int(base_thun/5), int(base_fire/6), int(base_dark/6))
    file.loc[i, 'properFaith'] = req_fth

    #Write float to lck scaling
    scale_lck = random.randint(5,120)
    scale_lck = float(scale_lck)
    file.loc[i, 'correctLuck'] = scale_lck

    #disable requirements
    if(dis_reqs == 1):
        file.loc[i, 'properStrength'] = 0
        file.loc[i, 'properAgility'] = 0
        file.loc[i, 'properMagic'] = 0
        file.loc[i, 'properFaith'] = 0

    #Write U8 ints to all status resists
    guard_poison = random.randint(10,30)
    file.loc[i, 'poisonGuardResist'] = guard_poison
    guard_toxic = guard_poison
    file.loc[i, 'toxicGuardResist'] = guard_toxic
    guard_bleed = guard_poison
    file.loc[i, 'bloodGuardResist'] = guard_bleed
    guard_curse = guard_poison
    file.loc[i, 'curseGuardResist'] = guard_curse

    ##########################################################################

    #Write bleed chance
    sp_eff0 = random.randint(0,9)
    sp_eff0s = [129001200,129011200,129041200,129001202,129021200,-1,-1,-1,-1,-1]
    sp_eff0 = sp_eff0s[sp_eff0]
    file.loc[i, 'spEffectBehaviorId0'] = sp_eff0

    #Write poison chance
    sp_eff1 = random.randint(0,9)
    sp_eff1s = [129001100,129041100,129021100,129011100,130011200,-1,-1,-1,-1,-1]
    sp_eff1 = sp_eff1s[sp_eff1]
    file.loc[i, 'spEffectBehaviorId1'] = sp_eff1

    #Write extra chance
    sp_eff2 = random.randint(0,9)
    sp_eff2s = [143021900,142100810,143081800,130050200,130011211,-1,-1,-1,-1,-1]
    sp_eff2 = sp_eff2s[sp_eff2]
    file.loc[i, 'spEffectBehaviorId2'] = sp_eff2

    ##########################################################################

    if(oldId != newId):
        #Write weapon category
        weap_cat = random.randint(0,9)
        weap_cats = [0,1,2,3,4,5,6,7,9,12]
        weap_cat = weap_cats[weap_cat]
    

        #Write weapon moveset
        weap_motion = random.randint(0,15)
        weap_motions = [20,23,25,26,27,28,29,30,32,33,35,36,38,42,43,49]
        weap_motion = weap_motions[weap_motion]
    

        #Write weapon art
        weap_roll = random.randint(0,83)
        #removed = [108,200,205,202,105,500,604,702,606,800,802,803,308,400,405,1405,1000,903,1101,1100,1203,1200,1202,1303,1306,1307,1309,1305,1303,1400,1406,1407,1703,1802,1600,1601,1304,2400,2401,2700,2701,3000,1005,2500,2900]
        weap_arts =   [-1, 100, 90, 101,  103, 102,  107, 203, 600, 307  ,311 ,207  ,312  ,501  ,502  ,605  ,603  ,602  ,606  ,601  ,607  ,608  ,801 ,804  ,402  ,406  ,304  ,403  ,401  ,1004 ,201 ,310 ,404  ,305  ,204  ,301  ,306  ,303  ,302  ,407  ,701  ,309  ,704  ,900  ,901  ,1003 ,1002 ,902  ,904  ,1006 ,1205 ,1201 ,1102 ,1206 ,1204 ,1207 ,1208 ,1300 ,1309 ,1301 ,1302 ,1308 ,1312 ,1313 ,1314 ,1409 ,1500 ,1400 ,1502 ,1401 ,1402 ,1404 ,1408 ,1504 ,1800 ,1701 ,1702 ,1803 ,2305 ,2720 ,2800 ,206  ,503  ,410 ]
        weap_behaves = [0, 0,   0,  2001, 0,   2030, 0,   0,   0,   2500 ,0   ,2330 ,2519 ,2020 ,2704 ,5300 ,5303 ,2811 ,5301 ,2810 ,2812 ,5305 ,0   ,2813 ,2603 ,2602 ,2510 ,2611 ,2620 ,3210 ,0   ,0   ,2604 ,2511 ,2310 ,2512 ,2508 ,2513 ,2514 ,2610 ,5111 ,2515 ,5112 ,3010 ,3030 ,3212 ,3211 ,3050 ,3002 ,3205 ,3508 ,3505 ,0    ,0    ,3510 ,3511 ,3512 ,3600 ,3650 ,3611 ,3640 ,3603 ,3635 ,3670 ,0    ,3814 ,5000 ,3802 ,0    ,3806 ,3807 ,3810 ,3813 ,5030 ,4202 ,4205 ,4203 ,4206 ,0    ,2806 ,0    ,2391 ,2711 ,2615]
        weap_spatks =  [0, 0,   0,  72,   206, 204,  256, 209, 0,   0    ,245 ,251  ,263  ,113  ,0    ,0    ,164  ,212  ,101  ,165  ,247  ,257  ,198 ,258  ,0    ,128  ,154  ,162  ,161  ,169  ,57  ,0   ,189  ,155  ,188  ,156  ,131  ,158  ,159  ,163  ,166  ,0    ,264  ,0    ,103  ,199  ,168  ,167  ,241  ,242  ,0    ,172  ,0    ,171  ,211  ,243  ,259  ,0    ,175  ,176  ,197  ,68   ,246  ,252  ,260  ,261  ,0    ,0    ,179  ,201  ,215  ,217  ,248  ,232  ,146  ,152  ,123  ,235  ,234  ,139  ,144  ,236  ,0    ,253 ]
        #103 needs passive effect 2 = 130010790, 202 doesn't but makes catalyst
        #200 stance is [weapon] only, needs right wepmotion and behavior - 200 SS,300 GS,500 TS, 800 KT
        #307 stomp, spatk 221/193 makes spiiiin
        #repeats: 108/903/1802/2500 quickstep, 307/308/400/405/406/201/407 stomp, 105/803/1303 shield splitter, 202 guiding light, 604/702/606/700/703/701/704/2700/2701/3000/2720/2600/3100 spin slash variations, 900/1405/1000/904/1006/1101/1203 warcry variations, 310/1100/1200/1201/1202/1103/1204/1207/1407/1703 perserverence variations, 1205/1311/1400 spin sweep variations, 1303/1300/1306/1307/1309/1310/1313/1406/1402/2900 charge variations
        #for farron greatsword moveset, behave = 2620, spatk = 161, paired weapon on
        #217,234 needs to be a casting tool (immolation tinder)
        #whip skills don't work 1600/1601, put with stances
        weap_art = weap_arts[weap_roll]
        sp_weap_motion = weap_spatks[weap_roll]
        if(weap_behaves[weap_roll] != 0):
            weap_behave = weap_behaves[weap_roll]
        else:
            weap_behave = 0

        #Write weapon override moveset
        if(weap_spatks[weap_roll] == 0):
            sp_weap_motion = random.randint(0,59)
            sp_weap_motions = [0,0,0,153,71,54,53,151,208,221,205,218,115,187,99,51,90,74,203,193,160,195,202,128,80,157,196,102,59,210,69,213,173,174,228,70,200,63,177,67,134,50,108,107,150,205,112,231,229,137,138,141,142,145,148,237,220,207,178,257]
            sp_weap_motion = sp_weap_motions[sp_weap_motion]


        #stance
        if(weap_art == -1):
            if not(weap_motion in [23,25,27,29,43]):
                weap_motion = random.randint(0,4)
                weap_motions = [23,25,27,29,43]
                weap_motion = weap_motions[weap_motion]

            if(weap_motion == 23):
                weap_art = 200
                weap_behave = 2300
            elif(weap_motion == 25):
                weap_art = 300
                weap_behave = 2500
            elif(weap_motion == 27):
                weap_art = 500
                weap_behave = 2700
            elif(weap_motion == 29):
                weap_art = 800
                weap_behave = 2900
            elif(weap_motion == 43):
                if(random.randint(0,1) == 0):
                    weap_art = 1600
                    weap_behave = 4300
                    sp_weap_motion = 231
                else:
                    weap_art = 1601
                    weap_behave = 4300
                    sp_weap_motion = 229
            else:
                weap_art = 0

        #farron sword
        if(sp_weap_motion == 0 and random.randint(0,2) == 1 and weap_behaves[weap_roll] == 0):
            weap_behave = 2620
            sp_weap_motion = 161

        #casting
        enableMag = 0
        enablePyr = 0
        enableMir = 0
        if(sp_weap_motion in [217,234,220,207,178,257]):
            gotit = 0
            if(random.randint(0,2) == 0):
                enableMag = 1
                gotit = 1
            if(random.randint(0,2) == 1):
                enablePyr = 1
                gotit = 1
            if(random.randint(0,2) == 2):
                enableMir = 1
                gotit = 1
            if(gotit == 0):
                enableMag = 1

        #make it glow
        lightsource = 0
        if(random.randint(0,49) == 0):
            lightsource = 1


        #Write passives
        pass_eff0 = random.randint(0,15)
        pass_eff0s = [129000500,129001400,129000015,130063600,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1]
        pass_eff0 = pass_eff0s[pass_eff0]
        
        pass_eff1 = random.randint(0,24)
        pass_eff1s = [130021800,130022200,130022300,130030400,130063620,143081810,130082600,130090900,130091700,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1]
        pass_eff1 = pass_eff1s[pass_eff1]
        
        pass_eff2 = random.randint(0,16)
        pass_eff2s = [129001500,130063630,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1]
        pass_eff2 = pass_eff2s[pass_eff2] 
    
    #################################################################end of repeat section

    #passives
    file.loc[i, 'residentSpEffectId0'] = pass_eff0
    file.loc[i, 'residentSpEffectId1'] = pass_eff1
    file.loc[i, 'residentSpEffectId2'] = pass_eff2
    file.loc[i, 'lanternWep'] = lightsource

    #candle
    if(weap_art == 103):
        file.loc[i, 'residentSpEffectId1'] = 130010790

    #casting
    file.loc[i, 'enableMagic'] = enableMag
    file.loc[i, 'enablePyromancy'] = enablePyr
    file.loc[i, 'enableMiracle'] = enableMir

    #Weapon
    file.loc[i, 'weaponCategory'] = weap_cat
    file.loc[i, 'wepmotionCategory'] = weap_motion        
    if(weap_behave != 0):
        file.loc[i, 'behaviorVariationId'] = weap_behave
    file.loc[i, 'swordArtsParamId'] = weap_art
    file.loc[i, 'spAtkCategory'] = sp_weap_motion

    if(sp_weap_motion == 161):
        file.loc[i, 'isDualBlade'] = 1
    

    ##########################################################################

    #Write weapon phys scaling
    scurve = random.randint(0,4)
    scurves = [0,1,2,8,9]
    scurve = scurves[scurve]
    file.loc[i, 'correctType'] = scurve

    #Write weapon elemental scaling
    for variable in ['correctType_Magic','correctType_Fire','correctType_Thunder','correctType_Dark']:
        el_scurve = random.randint(0,5)
        el_scurves = [0,4,5,6,15,16]
        el_scurve = el_scurves[el_scurve]
        file.loc[i, variable] = el_scurve

    ##########################################################################

    #Write float to stamina modifier
    stam_cons = (scale_str + scale_dex + scale_int + scale_fth)/480
    stam_cons = 1 + (stam_cons - 0.4)
    file.loc[i, 'StaminaConsumeRate'] = stam_cons


    #Write float to weight 
    weight = ((base_phys*3 + base_mag + base_fire + base_thun + base_dark)*stam_cons)/1176
    weight = int(weight*28)
    if(dis_wegt == 1):
        file.loc[i, 'weight'] = 0
    else:
        file.loc[i, 'weight'] = weight

    oldId = newId

    print(str(i) + "/1830", end='\r')

print()
file.to_csv("EquipParamWeapon.csv", index=False)



