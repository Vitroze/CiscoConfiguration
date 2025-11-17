import os
import pyperclip

os.system('cls' if os.name == 'nt' else 'clear') # Clear Console

print("Bienvenue dans la configuration d'un réseau.")
print("Vous avez plusieurs modes : \n1: rooter,\n2: switch (principal),\n3: switch (secondaire).")

iInput = int(input("Veuillez entrer le mode souhaité (1, 2 ou 3) : "))

sText = "enable\nconf t" # Mode SuperAdmin

def configure_rooter():
    global sText
    print("Configuration du rooter...")
    sPort = input("Entrez le port du rooter à configurer : ")
    sText = sText + f"\ninterface {sPort}\nno shutdown\nexit" # Activation du port rooter

    sInput = input("Combien de VLANs souhaitez-vous configurer sur le rooter ? ")
    for i in range(int(sInput)):
        sVlanId = input(f"Entrez l'ID du VLAN {i + 1} : ")

        sText = sText + f"\n!Configuration du VLAN {sVlanId} sur le rooter\ninterface {sPort}.{sVlanId}\nencapsulation dot1Q {sVlanId}\n"
        iCountAddress = int(input(f"Combien d'adresses IP souhaitez-vous assigner au VLAN {sVlanId} ? "))
        for j in range(iCountAddress):
            sIpAddress = input(f"Entrez l'adresse IP {j + 1} pour le VLAN {sVlanId} (format: x.x.x.x y.y.y.y) : ")
            sMask = input(f"Entrez le masque de sous-réseau pour l'adresse IP {sIpAddress} (format: y.y.y.y) : ")
            sText = sText + f"ip address {sIpAddress} {sMask}\n"
            print(f"Assignation de l'adresse IP {sIpAddress} au VLAN {sVlanId}...")

        sText = sText + "exit"
    sText = sText + "\ndo w\n!Fin de la configuration du rooter"
    print("Configuration du rooter terminée. Le texte de configuration est copié dans le presse-papiers.")
    pyperclip.copy(sText)

def configure_switch_principal():
    global sText
    print("Configuration du switch principal...")
    iVLan = int(input("Combien souhaitez-vous créer de VLANs ? "))
    for i in range(iVLan):
        sVlanName = input(f"Entrez le nom du VLAN {i + 1} : ")
        sVlanId = input(f"Entrez l'ID du VLAN {i + 1} : ")
        sGateWay = input(f"Entrez la passerelle pour le VLAN {sVlanName} : ")
        sText = sText + f"\n!VLAN {sVlanName} ({sVlanId})\n\nvlan {sVlanId}\nname {sVlanName}\nip default-gateway {sGateWay}\n"
        print(f"Création du VLAN {sVlanName} avec l'ID {sVlanId}...")

    sInput = input("Combien il a de switch secondaire ? ")
    for j in range(int(sInput)):
        sSwitchPort = input(f"Entrez le port {j + 1} du switch secondaire pour le mettre en mode trunk : ")
        sText = sText + f"\ninterface {sSwitchPort}\nswitchport mode trunk\nexit"
        print(f"Mise en mode trunk du port {sSwitchPort}...")

    sText = sText + "\ndo w\n!Fin de la configuration du switch principal"
    print("Configuration du switch principal terminée. Le texte de configuration est copié dans le presse-papiers.")
    pyperclip.copy(sText)

def configure_switch_secondaire():
    global sText
    print("Configuration du switch secondaire...")
    iVLan = int(input("Combien souhaitez-vous créer de VLANs ? "))

    for i in range(iVLan):
        sVlanName = input(f"Entrez le nom du VLAN {i + 1} : ")
        sVlanId = input(f"Entrez l'ID du VLAN {i + 1} : ")
        sGateWay = input(f"Entrez la passerelle pour le VLAN {sVlanName} : ")
        sText = sText + f"\n!VLAN {sVlanName} ({sVlanId})\n\nvlan {sVlanId}\nname {sVlanName}\nip default-gateway {sGateWay}\n"
        print(f"Création du VLAN {sVlanName} avec l'ID {sVlanId}...")

        sInput = input("Combien de ports souhaitez-vous assigner à ce VLAN ? ")
        for j in range(int(sInput)):
            sPort = input(f"Entrez le port {j + 1} à assigner au VLAN {sVlanName} : ")
            sText = sText + f"\ninterface {sPort}\nswitchport mode access\nswitchport access vlan {sVlanId}\nexit"
            print(f"Assignation du port {sPort} au VLAN {sVlanName}...")
        # Ajoutez ici les étapes spécifiques pour configurer le VLAN
    # Ajoutez ici les étapes spécifiques pour configurer un switch secondaire
    sInput = input("Entrer le port de trunk entre le switch principal et secondaire : ")
    sText = sText + f"\n!Configuration du port trunk entre le switch principal et secondaire\ninterface {sInput}\nswitchport mode trunk\nexit\ndo w"

    print("Configuration du switch secondaire terminée. Le texte de configuration est copié dans le presse-papiers.")

    sText = sText + "\n!Fin de la configuration du switch secondaire"

    pyperclip.copy(sText)

if iInput == 1:
    configure_rooter()
elif iInput == 2:
    configure_switch_principal()
elif iInput == 3:
    configure_switch_secondaire()