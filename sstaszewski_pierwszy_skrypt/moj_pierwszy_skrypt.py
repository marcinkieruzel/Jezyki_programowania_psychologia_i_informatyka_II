godność = input ("Jak się nazywasz?")
wiek = int(input("Ile masz lat?"))
if wiek == 1:
    forma = "rok"
elif wiek % 10 in [2, 3, 4] and wiek % 100 not in [12,13,14]:
    forma = "lata"
else:
    forma = "lat"
print (f"Cześć, nazywam się {godność} i mam {wiek} {forma}!")