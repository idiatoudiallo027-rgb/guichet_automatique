solde=1200
print("\033[94m♦=======BIENVENUE AU GUICHET AUTOMATIQUE=========♦")
print("1◘ Consulter le solde                            ♦")
print("2◘ Déposer de l'argent                           ♦")
print("3◘ Retirer de l'argent                           ♦")
print("4◘ Quitter                                       ♦")
print("♦================================================♦")
choix=int(input("Veuillez entrer votre choix :"))
if choix==1:
   code=int(input("entrer votre code secret:"))
   if code==1234:
       print(f"votre solde est de {solde} dollars")
   else:
       print("code incorect, veuillez entrer le bon code")

elif choix==2:
    depot=float(input("entrer le montant dont vous voulez deposer:"))
    if depot>0:
        solde+=depot
        print(f"♣♣votre solde est ${solde} apres le depot de ${depot}♣♣")
    elif depot<=0:
        print("veuillez entrer un montant positif")
    else:
        print("veuillez entrer des chiffres ")
elif choix==3:
    retrait=float(input("entrer le montant a retirer:"))
    if retrait <0:
        print(f"veuillez entrer un montant positif")
    elif retrait>solde:
        print("☻☻desole,votre retrait est superieur au montant de votre solde")
    else:
        solde-=retrait
        print(f"votre solde est {solde}  apres le retrait de {retrait}")

elif choix==4:
    print("╔════♠═══════════════════════════════♠═══════════╗")
    print("║  Merci d'avoir choisi le Guichet_Automatique   ║")
    print("╚════♠═══════════════════════════════♠═══════════╝")
else:
    print("votre choix est invalide, veuillez choisir des chiffre entre 1 et 4")




