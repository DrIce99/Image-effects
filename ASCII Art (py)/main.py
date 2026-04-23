import requests
from PIL import Image
from io import BytesIO

def convert_to_ascii(source, width=50):
    # 1. Caricamento immagine (Locale o URL)
    try:
        if source.startswith('http'):
            response = requests.get(source)
            img = Image.open(BytesIO(response.content))
        else:
            img = Image.open(source)
    except Exception as e:
        return f"Errore nel caricamento: {e}"

    # 2. Conversione in scala di grigi (Bianco e Nero)
    img = img.convert('L')

    # 3. Ridimensionamento (mantenendo le proporzioni)
    # Nota: i caratteri sono più alti che larghi, usiamo un fattore di correzione (0.5)
    aspect_ratio = img.height / img.width
    new_height = int(aspect_ratio * width * 0.5)
    img = img.resize((width, new_height))

    # 4. Il "Dizionario" dei segni (dal più scuro al più chiaro)
    # Puoi personalizzarlo per cambiare lo stile
    ASCII_CHARS = "@#S%?*+;:,.. " 
    
    pixels = img.get_flattened_data()
    
    # 5. Mappatura: ogni pixel (0-255) viene associato a un segno
    ascii_str = ""
    for pixel in pixels:
        # Dividiamo i 256 livelli di grigio per la lunghezza del dizionario
        ascii_str += ASCII_CHARS[pixel * (len(ASCII_CHARS) - 1) // 255]

    # 6. Ricostruzione della griglia
    result = ""
    for i in range(0, len(ascii_str), width):
        result += ascii_str[i:i+width] + "/n"
    
    return result

# --- ESEMPIO DI UTILIZZO ---
# Puoi usare un path locale "foto.jpg" o un URL
url_esempio = "C:/Users/diego.grazioli/Downloads/thumb-1920-1037695.jpg"
risultato = convert_to_ascii(url_esempio, width=200)

print(risultato)

# Opzionale: salva su file di testo
with open("output_art.txt", "w") as f:
    f.write(risultato)


# ##################S##########SSSSSSS############SSSSS%%##SSSSS#####SSSSSSSSSSSSS
# ##############SSSSS###########SSSSSSSSSS########SS%SSS%%S%%????%%###SSSSSSSSS%%%
# ##############SSSSSS#############SSSSS%%%S%%%%SS#SSSSS##S%%???S?++SSSSSSSSSSSS%S
# ###SSSSSSS#####################SSSSSSSSSS%%%%??SS##SSSS####SS%?S%;*SSSSSSSSSSSS%
# S############################SSSSS######SS%SS??#######S%%SS##@S%%??SSSSSSSSSSS%%
# SSSS#####################SSS#####SSS%SSS###S###@@@@####S%%%%%S##S??SSSSSSSSSSS%%
# #######################SSSS####@%?%%?%%SS@###@@@@@@#SSS#SSS#S%%%SS%SSSSSSSSSS%%%
# #####################SSS##S%%#@#?%S%%%%%S@@###@@@@@@S%%##S%SS##S%?%SSSSSSSSSS%%%
# ###################SSSSSSS%%%@#%%%%%%%%S#@##@@@@@@@#SS%%%#S%%%%SSSSSSSSSSSSSSS%%
# ####SSSSSSSSSSSSSSSSSSSS%??%#SS%SSS%%%S#@######@@@#SS#S%?%###S?SSSSSSSSSSSSSSS%%
# SSSSSSSSSSSSSSSSSSSSS%S%??%SS?SSSSS#SS#@@@@@@#####SSS###S%S##SSSSSSSSSSSSSSSSS%%
# SSSSSSSSSSSS%%%%%%%SSSSSS##@#S##@@####@@##@@@@@##SSSS##??%SS#SSSSSSSSSSSSSSSSS%%
# SSSSSSS%%%??????%?SSS%SS##@@@######@@##@@##@@@@@#S%SS%*SS**??%SSSSSSSSSSSSS%%%%%
# %%%%%%%%????%%%%%?S%%%S#S#@@@####@@##SS@#@@###@@@#S??+,?#SSS*;;*%%%S%%%%%%%%%%%%
# SS%%%%%%%%%%%%%%#S#SSS#S#@@@@@@@@######@@#@@#####@#S%???%%?%??+*++++*???????????
# SSSS%%%%%%%%SSS%%%%###S#@@@@@@@@###@@##@@@@@@@@@@@@@@@@@@@@#@@####%?;+?????*****
# SSSSSSSSSS#@SSS%%%%%%%S@@@@@@@@@@@@@@@@@@#@@@@@@@@@@@@@@@@@#@@@#@@@#?+++***+++++
# %%%%%%S#@@@SS#SSSSSSS##@@@@@@@@@@@@@@@@@@@##@#@@@@@@#@@@@@@@@@@@@####*:+++++++++
# %%%SS#@@#SS%?S#S%%SS#@@@@@@@@@@@@@@@@@@@##@@###@@@@@@@@@@@@@@@@@@#%?*++*********
# S#@@@@#SSS%???#S%%%%%S#@@@@@@@@@@@@@@@@@@#@@@@@@@@@@@@@@#@@@@@@@##%*************
# @@@@@SSS######@@@#SSS%%%S#@@@@@@@@@@@@@@@@@####@@@@@@@@@###@@@@@##%?************
# @@@@S%%%%S#S#@#@@@@###SSSSSS#@@@@@@@@@@@@@@@##@@@@@@@@@@####@@@@##?*****++++++++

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

# MMMMMMMMMMMM###########################**ooaaaaaaaaaoo*##MMM##**##**#**oooaaaahhhaahhhhhhhhhhkhhhhaaaaaaaaahhhhhhhhhhhoooabpbhbkkbwZZ0OYooooooooooooooooooaaaaahhhhaaoaaahhhhhhhhhhhhhkkkkkkbbbbbbbbbbbb
# MMMMMMMM#####*****################****oooaaahhaaaaaao****####***###**oahhhhhhhhhhhhhhhaaaaaaaaoooooooooooooooaaaoaaaaaahooohhkk*#oaadwOvdooooo**ooaaaaaahhhhhhhhhaaaaaaaaahhhhhhhhhhhhkkkbbbbbbbbbddpppp
# MM################MM####M########*oooaaaaaaaaaaooooooo*########MMM###*oahhhkkkbbbbbkkhhaaoo*****************ooo*oooooooookhbdqdkhhhkkkpLXbhkkdppdpqqqpdbkhaoooaaaaoooaaaaaaaaaaaahhhhhhkkbbbbbbbdpqqwwww
# #######MMMMMMMMMMMMMM#########*oooaaaaahhhhhhaaaooooaaaaoooo***########*ooahbbbdbbbbbddddddpdkhao******oo****oooooooooooopqppwwZZqdpwpdq0JZpdqwmOCCCUYYXXXYC0wko*ooaaoaaaaaaaaaaaaaahhhkkkbbbbddpqwwwmww
# ooo*######*****###MMM###*****oahhaaahhkbbbbkkhhhhaaooooooaaaaaoo**#######*oahkkkkbbbbkkhkkdqZOOmwqdkhhaaahhhaaoo*oooooooooabpqpddkhbhoakdZLCwmhdqmZZ0UXC0JcvvvuuYwaoaaaaaaaaaahhaaahhhhhhkkkbbdpqwwwwwqq
# oooo*#####***##***####ooo***oooahhahkbdddbbbkkkkhaaao*###**ooo**#########*ooaaaaahbbbkhhhkbbdqmZOZZZwqpppqqqqqqqbooooooooo*akdqph*oaoahaahha*8bQQbpmmmOLLOhqCCXj\)fQaaaaahhhhhhhhhhhhhhhhkkkbbdpqqqwwqqp
# *o*******#####*ooooo**oo*######**oooahkkkkkbbbkhaaaao*#MMMM####MMMMM######**ooooaahhhhhhhkdpdbkddqqqqwwqpqqwwwZqOQdaaaaooooahapwpbbao*oaoMW&odZmaOYYCOmYUYQ&MowYn(]_nkahhhhhhhhhhhhhhhhkkkkbbbbdddppqqpq
# **ooooooaaooahhkhaooooooooo**######*oaaaaaahhhaoo*****####MMMMMMMMMM########**ooooaaahhkkkbdppddbdpdddqqppwZOZOwmCYObkbbaaaaahabqwOqdbah*MW88omLZdawJLwUQQUwoQ*W0j)?_rhhhhhhhhhhhhhhkkkkkkkkbbbbdddpppqq
# ****ooooaaahhkbbbkkhkkhhhaao*######**ooooo********#######################**ooooo*****ooooaahkbdppdpwwwmmwqwwZO0mqZzuLdbwmoo*MW#akdqqwpdkao#MoM&*ohbdppmJzYcncJOhMOf|]}Oahhhhhhhhhhkkkkkkkkbbbbbdddpppqqq
# ooooooaaaahhhhhhhaaaaaahao*##MM########***##############MMMMMMMM#####****oaaaahkwdhkkkhhhhhkkkkbbbkkkbpZQOmqqwOOZZCnvOkkkao*#####M*oo**ok*Mh*#a8&88W%&8&WWb0ZZpbMoz||(Xhhhhkkkkkkkkkkkkkkbbbbbddddppqqqw
# hhaaooaaooo***oo*##########MMMMMMMM####################MMMMMMMMMM####***oahkkkkkdbbbdppdkhaaaaahhhkkkaahmCCZqpqwwOYrJMW*hdbkhkhhaaahbkobkkw*kdMaMMMW#&#M8&#ZqLOobohz|/ubhkkkkkkkkkkkkkkkbbbbbddddppqqqww
# bbkhao**###MM##**######################################MMMMMMMMMM###*ooahhbdddppdddbhhao******###*oaaho*aZCOqbdwmmJxx0#8%8&WM***oakbddbqOZ0QLmqbdooo&aMW#%W*hwCZpCq#Ujuqhkkkkkkkkkkkkkbbbbbbddddppqqqwwm
# aaaooo***#####*ooooo***############################***#***##**###***oaahhhhahahhha*###MM####*****##aaah*MaZOpaakpwOC0p*&%88%BB88B%%%88&Mohdqw0QLLOmkq##o8*M%#&wYZOzz#hCmhkkkkkkkkkkkkbbbbbbbdddpppqqwwmm
# *ooooahaaooooooooo**################################******ooaahhhhhhhhaaoo***#MMWW&&WWM*aaa*#WWWW#hdao*o*Whwqa*oahkh#W&8&&88888M*W&WMMW&&M#M#M#bqLXUJwqobM8k8M#&*wrxccYkkkkkkkkkkkkbbbbbbbbddddppqqqwwmm
# bbbkkbbbkhhhhao***###################################******oooaaahhhaaooooo**#*o*odpdqwOLCUCQqqwZwMop#M#oM&#ha#MMW&8888&&888888Wdd*&M##*ahdwmZOqhahm0wLJQkq*Ww8oWWZQ/CJdkkkkkkkkkbbbbbbbbbbddddppqqqwwmm
# bbkhhhaaaooo**################MMMMMMMMM############****oooooaahhhhhaaaaoo**##***bwUCZQ0wmCLQLQwmOLbWba8WMMW%&#M&8%%%%8&&888888&WMwpa##MModwQCJYUUCZa#amYXuCpCp&q8o8MLrcOkkkkkkkbbbbbbbbbbdddddpppqqwwmmZ
# **#####M###########################MMM#############**oooaaahhhhhhhhaaooo****aMBBopCQmwpdwZZQOZq00OZ#bw&%8&WW888&&88%888&&&&888&&&oOqowQb&8WM#oahhhao####o0XXcwZm&w&aWqUXdkkkbbbbbbbbbbbbdddddpppqqwwmZOO
# MMMMMM#########*###*#*############################**ooaaaahhhhhhhaoo*aho#**o&BB8a0JQ0OmbdJUCCJmpppqokq8B%8W##MW&88%%%%8888%8&&&&8%bOZkOObMW&W&M*oooaakbh#8&aZLcUwLomhbadbbbbbbbbbbbbbbbdddddppqqwwwmZOOQ
# M############**************######################**oaaaaaaaahhaaoooodOmpaa*8BB8*wUYLZqoqZOQOwqdQJOQopp8%&WWWM#*o*M&8%%%%%%8&&&8%B%%dYpbmdk###okpwqqppppdkoW88&aqmLCXQQppbbbbbbbbbbbbbbbddddpppqqwwwmZZO0
# ########*************************##############**oahhhaaaaaaao*o*okmQQOZk*%BB%*pCJZqqdowCL00L0bkkwZhwh%&WW&88&WWWMWW&888&&8&8%%BB%&MZ0ddmZbMMMobwwwwqqpddbhhhhk*MamJzuULZbkbbbbbbbbbbbbbddddpppqqqwwwmZZ
# ####************oo*oo********************##*****oahkddkhhhaaohakb*qOZO0Lq8BB8MbJLO00qdbwwqdkaqL0m0bkdM888%88&W&&8&&&888888%%BBBB%&#ohZQpwOOd#*#*bqwwwqqwqpkaoooddkhhkpmOZdkkkkkkkkkkbbbbbdddddpppqqqwmmZ
# *********oooooooooooooooooooooo*oo********ooooaaahkbbbdbhaoahdMaadOOmZQCp%B8#bOLZwmwdOmQZZwwkadbZq#ko&&&88MWWW&W888&&8%%BBBBBBB8MohbbbwOkwLCOh#M*hdqqwwmZmwdbqOdbbbbkhhhhkkkkkhhkkkkkbbbbbbddddpppqqwwmZ
# ***ooooooooooooaaaaaaaaooooooooooooooooooaaahhhhhkkkkbkkhhdbhob#pJqwZOQw&%%MqQ0QC0OOwdOOOmwOCLwQCp*hM&WW&&M#MWWW&88&W&&8%BBBBB&*hbdddkhqOqwLXCb*#*hbpqwmOOZ0CUOkbkkkkkhhhhhhhkkkkkkkkkbbbbbbddddppqqwwwm
# oooooooooooaaaaaaaaaaaaaaaaaaaooooaaaaaaaaaahkhhhhhkkkbkkqpohmZQUJ0QOmZ*8WopwqZQqwmZwwbbbpbQzQmCmoa*8&&&MWMM##M&&&&MWWW8%%%B%Woabdpdbho*pL0ZJULwoW#ohkbdqmZU|uhkkkkkhhhhhhhhhkhhkkkkkkkkbbbbddddppqqwwww
# ooaooaaaaaaahhhhhhhhhhhhhhhaaaaahhahhhhhhhhhkkhhhkkkkkbdqkhZLJUUL0QOwwb&Mdqmbkwq#MWW#aqqOQQqwwwpooa&%8&&M*###*#MW&WW&&W&888&Moahbddbkao*#aZJZw000#8&&WMMM#obzJhkkhhhhhhhhhhhhhhkhkkkkkbbbbbddddpppqqqwww
# aaaaaaaaaahhhhhkhkkkkkkkkkkkkhhhhhhhhhhkkkkkbbbbbbbbbdbqOwmQCCCUUQZZZp#MwQqdaa*bpwkhbpd*kdqddqh*#*&8%8&&8WMMWWMMMMW&&&WM88&Mohkbddbbhao##WWkO0wqLw&88888&M*abkkhhhhhhhhhhhhhhhhkkkkkkbbbbbbddddpppqqqwww
# aaaaaahhhhhhkkkkkkbbbbbddbbbkkkkkkkkkkbbbbdddpppddbmQZOwkohZQUYUJCZwZh&wXLZwhMmJpdpwwbwpMamZqba#M8%888&&88888&&&&MMW&WMMMMM*akbbbbbkhao#MW&8WbOOwqh#MWMM#bkkhhhhhhhhhhhhhhhhhkkkkkbkbbbbbddddddpppqqqqww
# hhhhhhhhkkkkkkbbbbdddddddbbbbbbbbbbbbddpqqwwwwqqpdddZwddqpdpwwLCUJwpboW0CQwk*MpqMaahkMhk#*oha*#aW888W&8&&8%%88%%%8&WWW####*oahkkbkkhho*#MW&&M*kqZmqh*##Mbmhkkhhhhhhhhhhhhhhkkkkkkbbbbbbbddddddppppqqqqww
# kkkkkbbbbbbbdddddddddddddbbbbbbbddpqqwwmmmmwwwqqpwwkobbhhabqwd**oaa#MMWbpbkh*W&WW&88W*oMWWM##oo8%8&M*W&&&W&88888&&&&&W#*oaaaahkkkkhaao*#MModqkhhkbdkhao**wkhhhhhhhhhhhhkkkkkkkbbbbbbbbddddddpppppqqqqqww
# bbbdddddddddppqqpppdddddddddppqwmZZZZZZZZZmmmwwqwqbaabwqha#M#kpaW88888W#ooaaoM&88&&&WW&8&&&##*%%%88&WWWW&WW8888&&8%8&WM##oahhhkkkhhaao*#owzfrcLdhhhkkhaa*kphkkhkhkkkkkkkkkbbbbbbbbbbdddddddpppppqqqqqqww
# ddddddddpppppppppddddddppqwmZO0QQLLQQQQ0OZZZZZdqp&*kkq0ZOmhW88W#o#8%%%&W*aa*oo#W&88888&&8WWW8BB888&&8&&WWWW&8%%8%%%%8&&WM#abbkhkhhhao**h0cUccr[]zphhhkkkhkqkbkkkkbbbbbbbbbbbbbbbbdddddddddpppppqqqqqqqqw
# pdpppqqqppppppdddddpqqwmZOQQLCCCCCCCCLQ0OOOO0mqdM#hbpqZkbbpk#&88&WW&8B8W*oo***###MWMW&&M#W8BB8W&&W&88&&&WMMW&8%8%%88888&&&#bwwpkhhhaahqUt0oOoaY|~[jUOmwbkbdbbbbbbbbbbbbbbbbbbddddddddddppppqqqqqqqqqqqww
# qqqqqqqqppppppppqwwZO0QLCCCJJJCCLLLLQQQ0OO0YYbakbbkbpdqbaoahhoo#&88888%&&#***o*#MMWMMM*M8%B%&Mo*&W&&&&W8&&WWWW&%%8&W&88888WowqOQdkkbdZzt{p%&&M#hZznft||tCpkbbbbbbbbbbbbbbbdddddddddppppqqqqqqwwwwwwwwwww
# qqqqqqqpppqqwwmZO0QQLLLCCCCCCLLQQQ00OOZZmmOCXZbmwmdbZdpqmhaha##MW&8%%%%%&&####WM#W#MoW&BB%8&hhhdqM&WW&&&&&WWWWMM88&&8%%8&&&&#*d0LwdpZXt1_j8&888&MM*apmQf||cQpbbbdddddddddddddpppppqqqqqwwwwwwwwwwwwwwwww
# qqqqqqqqwwmZZZOO0QQQQQLLLQQQQ000OOZZZmmZOmLUUOadwZwwZmmOwo*MWMW&&WW&%%%B%#WMMM#*#W&8BBBB%&M&Mw0Zd#%&WW&&&&&W#MM#M&&&W&&&&&WWWoOzuQOOYr1]-iQ%8888&&M###wnxj1[{(JZdddpppqqqqqwwwwwwwmmmmmmmmmmmmmmmmmmmmww
# qqqwwwwwmmZZZZOOOOOO00000OOOOOZZZZZZZmOJQdZmak*awQLLmpdbh*#hmOd#&&W&8%%BB#MW&&88B%BBB%%Wab#8Mha#b#W88WM&&&&&WMM###M&WW#M&&W&&MqCnj(tr\]++~>nYUYuzYJdhkLujj)[!:>|XU0ZmmmmmZZZZZZZZZOOOOOZZZZZZZZZZZZZZZZZ
# ppqqqwwwwwwwmmmZZZZZZZOOOZZZZZZZZZZZZOQOkWadaoo*dmpdkaah*owZdoW8&&&88%%BBBBBBBBB%%B%8W*kbpwh&&88W8&%BB8WMW&888&#MWM#&&&&&&888%8&*dOLCurxuvxnCLCv(1}jzxf\//{}|][?~>?{\{|jcCOO0QQQ00000000000QQ00QQQQQQQQQ
# ddppppppqqqqwwwmmmmmZZZZZZZZZZOOOOOOmp0pa&#hhkb#hhooao*##wqk#%8&&&&8%%%BBB%%BB%%BB%*kha888#h8&&8WW&8%B&8&W&&88%8&&&&W&8&WM&W8888888&&##MW&WW8W&Mo*ahhbkahhkZwdapQcx)_[{}-[tnLLLLLLLLLLLLLLLLCCCCCCCCJJJC
# bbddddddppqqqwwwwwmmmZZZZZZZOOO0O00qa#mpaW*kbdpoM#MM#*##daMaM%8&&&8%%%BB%%%%BBB%8#qmbbo8&WM&8&M#8%88%%W&8%8&&&88%%%%8&WW&&8&88&W88888&W&88&&&&&W88&WW&&&8WWMoWWMM*hpOLJCnj1_fULCCCCCCCCCCJJJUUUUUUUUUUUU
# bbbbddddppqqqwwwwwmmmmZZmmmZZOZd#hZpo*OOmwwOLqbk#MMMW##mw#MW888888%%BBB%%%BB%%8W#**&%&#oM&%8#oo*#M&%B8&&88%%%&&&888%%%%&&&88%8&8&W888%8%%%8&&88W8MMMW&&&&8M#oo#WM&8%WhdbwOXj-rYUCCJJJJUUUYYXXXXXXXXXXXYY
# bbbddppppppqqqqqqqwwwwwwwwwqbaM8B&ZZpq00OLCUCZmmq*W&&*pOqk#88888%%%BBB%%BB%%&W&&8B%%%%&8%B%8&MM#*#M&&8&&888%%%%88&&888%%B%8888&8&&W8%%%8%88&&8&M&WMMM*MMMM#MWo##M&&WW#*Mapnt}](fjzYYYYYXXzccvuuuuuuuuvvv
# dddddppppppppqppppppppqqpbo&B8wOhaqbhdmddZmOQOZZZZqww0Zhqb8888%%%BBBB%%B%%8&&8%%%8%%8&88%88%%%%%888ah8WM&&8888%%%%%88&&&8%%%%%%%%88%%%88&&&&&888888&#M&&&&88&&&8888&&W&M#0cvf|cJj|vcvvvvvuunnnnxxxxxxxxn
# ddddpppppppppppdddddpdkoW%BBB&mmbhddwwwmkkwwmZqqOLLLOQOhd#%%%%BBBBBBB%%%%%%%%%%88%8&88%%%%%8888%B%BBB%&o*W8888888BBBB%%%%%%%%%%888%8&M##M88&88%%%%%88W888%%%8&&88&W8%88&8dOLu|Ju\{fnxnnnnnxxxxxxxrjjrxxn
# ppppppppppppppppppqdaW%BBBBBB#bhhobqpqmZdbpwmdbqmmqbppdda8%%%BBBBBBBB%%%%%%8%88%%8&88%%%%%%8%%%%%%%B%%%&**W88888&&%%%%%%%%%%%%%%%%&#MM&8%%&W&888%88%%8%%%88WMMM&&&WMW%%888#WZCYf{(rxxxxxxrrjjjjjjfttfjjr
# qqwwwwqwwwwwwwwwqbo8BBBBBB%#pLZbo#*akhhdkhkppdbbhbaohoM#&BBBBBBBBBBBB%%%%88%&888&&88%%%88%%%%%%%%%%%%%%%&#*M&8888MW8%%%8%%8%%%%%8#*MW8888&&&8%%%888%%%8888&&W&&&88&#khMWW8%B&qt?}fnnnxrjjjjfffffjjjfffff
# mmmmmmmmmmmmZmqkW%BBBBB&#aomOOwwkMM#WMohbhhdba#**##*#MMM8BBBBBBBBBB%%%%%%8%&888&888%%%%8%%%%%%%%%%%%%%88%8W#*#W&&M*W8%%%%%%%%%%&WMW&8%%888%88%88888888&&88&8&&8&88&#p0Okb&&opY{~+fuvvvuuuuuuuuvvvvuuunuu
# ZZmmmmmmZZZwkM8BBB%BB8p0Ok*hpZ0L0boMWokbbqZdkho#MoooMWMW%BBBBBBBBB%%%%%%%%88888888%%%%%%%%%%%%%%%%%%BWkh&%88&M###MMW&88888888&WW&&8%%BB%%%%%%8&88888888&8&&&&&&8&88WhZ0Q0Xr\{((}/vvcccccczczzzzzzzzzzzzz
# ZZZZZOZZqh#&BBBBBBB%Wh0qoobdmZQ0O0da*bpwmOCLdppbh#M#&&&%BBBBBBBBBB%%%%%%%88888888%%%%%%%%%%%%%%%%%%%8&8888%B%%8&WMMMM&&88&&&WW&88%%%%%%B%%B%&&&88888&&&&&&&&8888&W&&#pLJncxuuvvccccccccccccccccccccccczz
# OO0Opaa#8BBB%B%%&#adwpdbdbqw0O0ULLQahbdw0ZZOOQ0O0ZpqbM%BBBBBBBBBB%%%%%%%%%888888%%%%%%%%%%%%%%%%%%%%%#qmOh&%%%B%%%88WMMWWWW&88%BB%%%%%%%%B%&&&&&&&&&&&&&&&&88&88&WMW*ZLJurczzccvvvvvvvvvcvvvvvvvvvvvvccc
# Zwb#8BBBB%%%%%%%bqwwqwqmZmOOQYcYYJZ#MhdOOwmmpOOwmQm0ZZdM8BBBBBBBB%%%%%%%B%888888%%8%%%%%%%%%%%%%%%%%%8&88%%%888%%%%%B%%%%%%%%BBBBB%8%%%%B%&&&&&&&&&&&&&&&&&8888&M##ModZmCjuvuuuuuuuuuuuvvvvvcccccccccccc
# M8%%%%%%%%%%BBBB8M*ahhbwpwwOOJYCYJq*&&*hhkbpOmwwwmwZOOQmd*8BBBBBB%%%%%%%%%%8888%%8%%%%%%%%%%%%%%%%%%%88%%%%88888%%%%8%%%%%%%%%BB%%B%%%%%B8&&&W&&&&&&8&&&&&888&&&oao*aOZp0xnuuuuuuuuunnuuuuuuuuuuuuuuuvvv
# %%%%%%%%%%%%8*oaho&BBB8W&####ookpda*W%%8W#akdwqdpdwdpqC0Owpk*&BBB%%%%%%%%%%%88%%%%%%%%%%%%%%%%%%%%%%&8%%%%88&&&&&WMMM&888%%%%B%B%%%%%%%%%&&&&WWW&&&&88&&&&&&&88&o#oaoO0qmnrnnnnuuuunnnuuuuuuuuunnnnnnuuu
# 88888%%%%8%&bOqqZ0Zd#Woo###MMW%%%8&W&%%B%%MokpbhbddbbdZZZmmZwbh#&%BBB%%%%%%%88%%8%%%%%%%%%%%%%%%%%%8&%%%%88&WMMMM##*M&88%%%%%%%%%%%%%%%%8&&&&WMMWWWW&&WW&&8&888&WMoo#qLO0nvccccccccccccccccccvvvvuuuuuuu
# 888%%%888%%WbwdpZwmCCOhoooaahoW&8%%%%%%%%BB8&MoabdhkhkbpwqwmOmZZwhoM8BBB%%%%%%%%%%%%%%%%%%%%%%%%%%%&8%%%%%%8&WMM#MMMW8%%%%%%%%%%%%%%%%%%&&8&&WMMMMWMW&&&&&8888888&o*MOUCUczzzzzzzccccccvvuuuunnnnnnnnnnn
# 888%%%%88%WadwbhmpwZ00mqa#okqp*&88%%&*8%B%BBB%8W#*aaoahkdbpkkdpqwmwmph*&%BBB%%%%%%%%%%%%%%%%%%%%%%88%8%%%%%8&8&88&WW8%%%%%%%%%%%%%%%%%%%&&&&&WM*#WM*W&&&&8%8888%8&ok#OJYvuvuuuunnnnnnxxrrjrrrjjjjjjjjfjj
# 888888888WhqmObpwqmmwZL0qbopOhM&8%Bod*WBBBBBBBBB%8&M#*ooaoha#*#*aqqwqwwpbaM8%%%B%%%%%%%%%%%%%%%%%%8%%88%%%%%&&&&WM&%%%%%%%%%%%%%%%%%%%%8&&&&W&WMW&MMW&WW8888%%%%8WbbowXxjrjrrrjjrrrrrrjfjjjjjjjjjjjft//t