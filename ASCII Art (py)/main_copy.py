import requests
from PIL import Image, ImageOps, ImageEnhance
from io import BytesIO

def convert_to_precise_ascii(source, width=120):
    try:
        if source.startswith('http'):
            img = Image.open(BytesIO(requests.get(source).content))
        else:
            img = Image.open(source)
    except Exception as e: return f"Errore: {e}"

    # 1. Conversione e Pulizia
    img = img.convert('L')
    
    # 2. Normalizzazione (Fondamentale per usare tutto il dizionario)
    # Espande il contrasto in modo che i grigi occupino tutto l'intervallo 0-255
    img = ImageOps.autocontrast(img)
    
    # 3. Ridimensionamento
    aspect_ratio = img.height / img.width
    new_height = int(aspect_ratio * width * 0.5)
    img = img.resize((width, new_height), Image.Resampling.LANCZOS)

    # 4. Dizionario Distintivo (45 segni selezionati per forma e peso)
    CHARS = "@#8&W%m0QLCJUYzcvunxrjft/|(1{?*+~<i!lI;:,\"^`'. "
    
    pixels = img.getdata()
    ascii_str = ""
    for pixel in pixels:
        # Mappatura matematica sulla lunghezza del dizionario
        index = pixel * (len(CHARS) - 1) // 255
        ascii_str += CHARS[index]

    # 5. Formattazione
    result = ""
    for i in range(0, len(ascii_str), width):
        result += ascii_str[i:i+width] + "\n"
    
    return result

# Prova con una larghezza elevata per vedere la precisione dei 45 segni
print(convert_to_precise_ascii("C:/Users/diego.grazioli/Downloads/thumb-1920-1037695.jpg", width=120))

# ############################################################################SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS####SSSSSSSS%%%%%*#####################SSSSSSS#####SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS
# ###########################################SSSSSSSS###################SSSSSSSSSSSSSSSSS#############################SSSS###SSSS####SS%%*S#############SSSSSSSSSSSS####S##SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS
# #######################################SSSSSSS#########################SSSSSSSSSSSSSSSSS#################################SSSS%SSSSSSSSS?*SSSSSSSSS%%SSSSSSS###############SSSSSSSSSSSSSSSSSSSSSSSS%%%%%%
# #####################################SSSSSSSSSS######SS####################SSSSSSSSSSSSSSSSSSSS##########################SSSS%%%%%SS%SS%%?%SS%%%%??????***??%%S###############SSSSSSSSSSSSSSSSSSS%%%%%%%
# ###############################SSSSSSSSSSSSSSSSSSS#######SS################SSSSSSSSSSSSSSSS%%%%%%SSSSSSSSSSSSS############SSSSSSSSSSS#SSS%??%%SS%%%%%?*?%?******?%######SSSSSSSSSSSSSSSSSSSSSSSS%%%%%%%%
# ###############################SSSSSSSSSSSSSSSSSSS##############################SSSSSSSSSSSSSS%%%%%%%SSSS%%%S%%%S###########SS%SS##S##SSSSS##@S??SS%%%%??%S%??*+;;+?S#SSSSSSSSSSSSSSSSSSSSSSSSSSS%%%%%SS
# ####################################SSSSSSSSSSSSS################################SSSSSSSSSSSSSSSSS%%%%%SS%%%%%%%%?SSSSS#####SSS%SSS########@#S%%#%???%%??*?@##%?*;:,+SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS
# #############SSSS#####################S####SSSS####################################SSSSSSSSSSSSSSSSSSS%%SS%%%%%%%??%SSSSS####SSS%%%%SS#S###@@#%?%S#%??%????%#?##%+;:,+SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS%
# #########SSSSSSSSSSSSSSSSS################################################################SSSSSSSSS%%%%%%%%%%%%%%%**?SS%%######SSS%%%SSSS########SSSSS%?*?*+*?%S#%+;::%SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS%%
# #######SSSSSSSSSSS#SSSSS#####################################################SSS%SSSSSSSSSSSSSSSSSSSSSS%?%%%%%%%%%?+*%SSSS##############S##S##S@@@@#@@@@##S%%%SS##*;;;*SSSSSSSSSSSSSSSSSSSSSSSSSSSSSS%%%
# SSS######################################################################SSSSSSSSSSSSSSSSSSS##SSSSSSS#SS%??%SS%%%%?+?###SSSSSSSSS#SSSS#SSS%#SS##########@@#%%?%#S#S*;+*SSSSSSSSSSSSSSSSSSSSSSSSSSSSS%%%%
# SSSS###################################################################SSSSSSSSSSSSSSS##############SS##S%?%SSS%%%?++%#@@@@######SSSSSS%%%%??%%SS########@##S%?%S?%#?+*SSSSSSSSSSSSSSSSSSSSSSSSSSSS%%%%%
# SS####################################################################SSSSSSSSSSS###################SSS##S%%SS#SS%%?%S#@@@@@@@@@@@@@@@@##SSS%%???%%S%###@##@#@%*%%**#S?%SSSSSSSSSSSSSSSSSSSSSSSSSS%%%%%%
# #####SSS#####################################################SSSSSSSSSS###########@@##############SSS#####S%SS##SSSS##@@@@@@@@@###@############SS?*??%%#S#@S@##@#%++**?SSSSSSSSSSSSSSSSSSSSSSSSSSS%%%%%%
# SSSSSSSSSSSSS##################################################SSSSSS#############SSSS%%?????S%%%%##S#####@#S#####@@@@@@@@@@@@@#SS#@#####SS%%%%%SSS%%%???S%##%@###%?+??SSSSSSSSSSSSSSSSSSSSSSSSSSS%%%%%%
# SSSSSSSS#####################################################SSSSSSS##S#########S%??%?%%%?????%%%?S#SS@####@@###@@@@@@@@@@@@@@@##%S######S%???????%S##%?**?S?S@S@#@#?+*%SSSSSSSSSSSSSSSSSSSSSSSSS%%%%%%%
# #########################################################SSSSSSSSSSS##########@@#S??%%SS%%%?%%%%%%%#S%@@@@##@@@@@@@@@@@@@@@@@@#@@#%%#%?S@@#####SSSS######%***%%%#%@S#%?*SSSSSSSSSSSSSSSSSSSSSSSS%%%%%%%%
# #########################################################SSSSSSSSS###SS#####@@@@#%??%%%SS?????%SSS%#S%@@@@######@@@@@@@@@@@@@@@@@@S%%S%%S##@#@######SSSS#@@#%?*?%?#%SS#SSSSSSSSSSSSSSSSSSSSSSSS%%%%%%%%?
# ##########################################################SSSSS#####S%%S###@@@@#%???%S#S%%?%%SS??%?#SS@@@##########@@@@@@@@@@@@@@@@S?SS%SS####SS%%%SSSSSS##@@@#%%??*??SSSSSSSSSSSSSSSSSSSSSSSS%%%%%%%%%%
# ##################################################SSSSS###SS######S%??%%S#@@@@#S??%S%S#%??%%?%SSS%%S%S@####@@@######@@@@@@@@@@@@@@@#%%SS%%S####S%%%%%%SSSSSSSSS###%?**??%SSSSSSSSSSSSSSSSSSSSSSS%%%%%%%%
# ##################################################SSSSSSSSS##S#SS#%%%%%?%@@@@#S??%%%%SS%%%SS#%?%%%SSS#@@@@@@@#@@@@@@@@@@@@@@@@@@@@##S%?S%%%S####S%%%%%%%%SS####SSSSSSS%%%SSSSSSSSSSSSSSSSSSSSSSSSS%%%%%%
# ##############################################SSSSSSSSSSSS##SS###S%%%%??S@@@#S%?%%%%S%%?%%%%SSSS%%#S#@@@@@######@@@@@@@@@@@@@@@@##SSSS%%S%??%S###SS%%%%%%%%SS%%SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS%%%%%%
# ###########################################SSSSSSSSSSSSSSSSSS#S#S?%%%%?%@@@#%?%??%%%%S%%%%%%??%??S#S#@###@######@@@###@@@@@@@@@#SSSSSSSS%%%?*?S###SSS%%%%%%%??%SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS%%%%%
# ##############SSSSSSSS#################SSSSSSSSSSSSSSSSSS%S#S%%???%?%%%#@##S%S%?%%%%%%SSSSS?*?%?%#S#@@@#########@@@####@@@@@@##SSSSSSS##S?%%???%####SSSS%%%?;*SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS%%%%%%
# #########SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS%?????%?%%%S##S%%SS%S#####S%%%??S%%%S###@@@@@############@##@@@@@##SSSSSSSS####%?%%%%%#@@#######S*?SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS%%%%%
# ######SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS%%%%???????%%%S##%?%S#S#SS%SSSSS#SSSSSSS###@@@@##@##########@@@##@@@##SSSSSSSSS#####S%%%%?%@@@@@@@###SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS%%%%%
# SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS%?%%%S#S%??????%%%S@%*?%%S#%?SSS%%S%S#S%%%S###@@@@@@@@@@@@@@@@###@#######SSSSSSSSSS####@@#S%%%%S######SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS%%%%%
# SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS%%%%%%%SSSS%%SSSSSS%%????%SS##%??%S##S%###SS#SS###S#####@@@#@@@@@@@@@@@@@@#########SSSSSSSSS#########S%%%SS####S%SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS%%%%%
# SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS%%%%%%%%%%%SS%%S#SSSSSS%%S###S#####SSSSS##@##@@@###########@@@@####@##@@@@@@@@@@@####S##SSSSSSSS#######S%SSSSSSSS####%SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS%%%%%%
# SSSSSSSSSSSSSSSSSSSSSSSSSSSSSS%%%%%%%%%%%%%%%%%%%SSSSS%%S####SSS#@@@@@####SS##@@@@@@##@@@#####@@@@@#####@##@@@@@@@@@######SSSSSSSSSS#####%*++*?SSSSSSSSS#SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS%%%%%%
# SSSSSSSSSSSSSSSSSSSSSSSSS%%%%%%????????%%%%%%%S%S@#SS%%%%%S#@@####@@@@##########@@@@@@@@@###@@@@@@@@@@######@@@@@@@@@@@####SSSSSSSS####S%*?**+::*SSSSSSSSS%SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS%%%%%%%
# SSSSSSSSSSSSSSSSSSSSS%%%%%?????????????%%%%%%%SS##SSS%%SSSSS#@@@@##@@@@##############@@###@@@@####@@@@@######@@@@@@@@@@@@@#S%%SSSSSSSS%?+%#%#S?;,:+?%%%SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS%%%%%%%%%%%
# SS%%%%%SSSSSSSSS%%%%%%?????????????????%%%%??S#SSSSSSS%SS##SS###@@@@@@@@################@@@@@###@#@@@@#@@#####@@@@@#@@@@@@##%S%?SSSSS%*+:S@@@##S%**++;;+?SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS%%%%%%%%%%%%%%%
# S%%%%SSSSS%%%%%%%%????????????????%%%%%%%%%?*%S%%%SS%SS%%S#S#####@@@@@@@@@############@@@@@@SSSSS#@##@@@@@######@@@@@@@@@##@##S%?%SS%*+;,+@@@@@@####S%?+;;*?SSSSSSSSSSSSSSSSSSSSSSS%%%%%%%%%%%%%%%%%%%%%
# S%%%%%%%%%%%%%%%%????????????%%%%%%%%%%%%%???%#S%%%%%%%%%######@###@@@@@@#########@@@@@@@##@#%%%S#@@###@@@@######@@@#@@@@@####%**?%%?+;::,?@@@@@@#####%*++;::;?%SSSSSSS%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%??S%%SS##%???%SSSS##S%%S#@##@@@@@@###@@@@@@@@@@@##S#@#S##S##@@###@@@@###############@@#%?*+;++;:,,,,+??****?SSS?*++;:..,;*?%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
# SSS%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%?%S##SS###S%SSSSSS##%%S##@@@@@@@@@@@@@@@@@@@@@@##SSS%S@@@@#@@@@@@###@@@@######@@@@@@@@@@@@#S%??*++**++???*;;:+*++;;;::;:::,,::;:;+*?%%%???%%%%%%%%%%%??%%?????????
# SSSSSSSSS%%%%%%%%%%%%%%%%%%%%%%%%%%%%S%SS@#SSSS#SS##S####%%S#@@@@@@@@@@@@@@@@@@@@@@#SS#@@@#S@@@@##@@@@@@@#@@@@@@@@@##@@@##@#@@@@@@@@@####@##@#@####SSSSSSSS%%S#S?*+;,:::::++????????????????????????????
# SSSSSSSSSS%%%%%%%%%%%%%%%%%%%%%%%%%%S#%SS##SSSS#########SS#S#@@@@@@@@@@@@@@@@@@@@#%%SS#@####@###@@@@@@#@@@@@@@@@@@@@@@####@@@@@#@@@@@@#@@@@#@@@#@@###@@@@#########SS%???*+;,+???????????????????????????
# SSSSSSSSSSS%%%%%%%%%%%%%%%%%%%%S#S%S##%%%%%%?%SS#######%%###@@@@@@@@@@@@@@@@@@@####@@@###@@@######@@@@#@@@@@@@@@@@@@@@@@@@@@@@@@@#@@@@@@@@@@@@@#@####@#@@@########@@#SSS%%*+:+?????????????*************
# SSSSSSSSSSSS%%%%%%%%%%%%%%%%SS#@@#%%S%%%%????%%%%#####S%%S#@@@@@@@@@@@@@@@@@@###@@@@@@@@@@@@########@@#@@@@@@@@@@@@@@@@@@@@@@@@@@##@@@@@@@@@@@@#@################@@######S++::;++*?????*****************
# SSSSSSSSSSSSSSSSSSSSSSS%SS#@@@%%SS%SSS%SS%%%?%%%%%S%%%%SSS@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@#S@###@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@##@@##@@@#@@@@@@@#@##%**+;*?+;**********++++++++++++
# SSSSSSSSSSSSSSSSSSSSSSS##@@@@@%%SSSS%%%%SS%%%%%%%???%?%SS#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@####@@@@@@@@@@@@@@@@@@@@@@@@@@@####@@@@@@@@@@@@#@@@@@@@@#@@@#@@@@#@S%?*;?*;:++++++++++++++++++++++
# SSSSSSSSSSSSSSSSSSSSS#@@@@@@@#SSS#S%S%%%SSS%%SS%%%%SSSSS#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@###@@@@@@@@@@@@@@@@@@@@@@@@####@@@###@@@@@@@@@@@@@@#####@####@@@@@##%??+:;++++++++++++++++++++++
# %%%%%%%%%%%%%%%%%S#@@@@@@@@#S?%S####SSSSSSSSSSSSSS##S###@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@###@@@@@##@@@@@@@@@@@@@@####@@@@@@@@@@@@@@@@@@@@@@@#@@@@@##SS###@@@@%+::++*++++++++++++++++++++
# %%%%%%%%%%%%%%%S#@@@@@@@#S#%%%%%S######SSSSSS###########@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@#####@@###@@@@@@@@@@@@###@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@#S%%SS@@#S?:,,+**********************
# %%%%%%%%%%%%S#@@@@@@@@S%%S#SS%%?%S####SSS%%SSS##########@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@#SS#@@@@#######@@@@@@@@@@##@#@@@@@@@@@@@@@@@@@@@@@@@@##@@@@@@@#S%%?%*+;:;;:;***********************
# %%%%%%%%%S#@@@@@@@@@#S%S##SS%%?%%%SS#SS%%%??SSSSS####@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@######@@@@@@##@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@##@#S??+*+*****************************
# %%%%SSS#@@@@@@@@@##S%SSSSS%%%%%????#SSS%%%%%%?%%%%S%S#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@#%%%S@@@@@@@@@@#######@@@@@@@@@@@@@@@@@@@@@@@@@#@@@@@@@@@@@@####%??*+******************************
# %%S#@@@@@@@@@@@@S%%%%%%%%%%%??*???%##SS%%%%%S%%%%?%%%%S#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@#@@@@@@@@@@@@@@@@@#####S%%?+******************************
# #@@@@@@@@@@@@@@@@###SSS%S%%%%?????%#@@#SSSSS%%%%%%%%%%?%S#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@###@@@@@@@@#@@@@@@@##S###%%S%++*****************************
# @@@@@@@@@@@@@###S#@@@@@########SSSS##@@@##SSS%%SSS%SS%?%%%SS#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@#@####@@@@@@@@@@@@@@@@@@@@@@######@@@@@@@@@@@@@@@#####%%%%++++***************************
# @@@@@@@@@@@@S%%%%%%S##########@@@@@#@@@@@@##SSSSSSSSSS%%%%%%%SS#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@#########@@@@@@@@@@@@@@@@@@@@@@@#########@##@@@@@@@@#####%?%%*******************************
# @@@@@@@@@@@#S%SS%%%??%S#####S###@@@@@@@@@@@@###SSSSSSSSS%S%%%%%%%S##@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@########@@@@@@@@@@@@@@@@@@@@#@@@########@@#@@@@@@@@@@###%???*********************++++++++++
# @@@@@@@@@@#SS%SS%S%%%%%S###S%S#@@@@@##@@@@@@@@@###S##SSSSSSSSSS%%%%%SS#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@##@@@@@@@@@@@@@@@@@@@@@@@##########@@#@@@@@@@@@@#S#%??**********++++++++++++++++++++++
# @@@@@@@@@#SS%%SS%%%%%%?%%S#S%S#@@@@#S##@@@@@@@@@@@@#######SS####S%%%%%%SS##@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@####@@@@@@@@@@@@@@@@@@@@@@@@@######@###@##@@@@@@@@@#SS#%*++++++++++++++++++++++++++++++;++
