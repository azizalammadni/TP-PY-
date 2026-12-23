temperature= [36.8, 37.1, 37.5, 38.2, 37.9, 37.4] 
print(" la liste des tempèratures",temperature)
print(" la première temperature ",temperature[0] )
print( "et la dernière température." ,temperature[-1])
print(" la température enregistrée à la troisième heure ",temperature [2])
temperature.append(37.0)
print("une nouvelle température : 37.2 " ,temperature)
temperature[1]=37.0
print("Modifier la deuxième température par 37.0. ",temperature)
temperature.remove(38.2)
print("Supprimer la température 38.2:",temperature)
print("Afficher le nombre de températures enregistrées:",len(temperature))
print("la temperature moyenne :",sum(temperature)/len(temperature))
print(" la température maximale et minimale: ",max(temperature),"et",min(temperature))
sup_37_5=[t for t in temperature if t>37.5]
print(" les températures supérieures à 37.5 °C sont:",sup_37_5)